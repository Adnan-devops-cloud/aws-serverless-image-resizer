import boto3
import io
import os
from urllib.parse import unquote_plus
from PIL import Image, ImageOps

s3 = boto3.client("s3")

SIZES = {
    "small": (200, 200),
    "medium": (500, 500),
    "large": (1000, 1000),
}

OUTPUT_BUCKET = "adnan-output-bucket"


def lambda_handler(event, context):
    processed = []

    for record in event.get("Records", []):
        if record.get("eventSource") != "aws:s3":
            continue

        input_bucket = record["s3"]["bucket"]["name"]
        object_key = unquote_plus(record["s3"]["object"]["key"])

        # Ignore folders and non-image files
        if object_key.endswith("/") or not object_key.lower().endswith(
            (".jpg", ".jpeg", ".png", ".webp")
        ):
            continue

        response = s3.get_object(
            Bucket=input_bucket,
            Key=object_key
        )

        image_bytes = response["Body"].read()

        with Image.open(io.BytesIO(image_bytes)) as source:
            source = ImageOps.exif_transpose(source)
            source.load()

            # JPEG does not support transparency
            if source.mode in ("RGBA", "LA") or "transparency" in source.info:
                rgba = source.convert("RGBA")

                background = Image.new("RGB", rgba.size, "white")
                background.paste(
                    rgba,
                    mask=rgba.getchannel("A")
                )

                image = background
            else:
                image = source.convert("RGB")

            original_name = os.path.splitext(
                os.path.basename(object_key)
            )[0]

            for size_name, dimensions in SIZES.items():
                resized = image.copy()

                resized.thumbnail(
                    dimensions,
                    Image.Resampling.LANCZOS
                )

                buffer = io.BytesIO()

                resized.save(
                    buffer,
                    format="JPEG",
                    quality=85,
                    optimize=True
                )

                buffer.seek(0)

                output_key = (
                    f"{size_name}/{original_name}_{size_name}.jpg"
                )

                s3.put_object(
                    Bucket=OUTPUT_BUCKET,
                    Key=output_key,
                    Body=buffer.getvalue(),
                    ContentType="image/jpeg"
                )

                processed.append(output_key)

    return {
        "statusCode": 200,
        "processed_images": processed
    }