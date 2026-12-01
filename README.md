
AWS Serverless Image Resizer

A hands-on AWS serverless project that automatically resizes uploaded images into multiple sizes using Amazon S3, AWS Lambda, Python, Pillow, and Amazon CloudWatch.

Project Overview

This project uses an event-driven architecture.

When a JPG image is uploaded to the input S3 bucket, an S3 event automatically triggers an AWS Lambda function. The Lambda function uses the Pillow library to process the image and creates three resized versions.

The processed images are then stored in a separate output S3 bucket.

Architecture

User uploads JPG
       |
       v
Amazon S3
my-adnan-bucket
       |
       | S3 Object Created Event
       v
AWS Lambda
image-resizer-Function-01
       |
       | Pillow
       v
+-------------+-------------+-------------+
|             |             |             |
v             v             v
Small        Medium        Large
200x200      500x500       1000x1000
|             |             |
+-------------+-------------+
              |
              v
Amazon S3
adnan-output-bucket
              |
              v
Amazon CloudWatch

AWS Services Used

- Amazon S3 — Stores input and processed images.
- AWS Lambda — Runs the image-processing code automatically.
- AWS Lambda Layers — Provides the Pillow library.
- Amazon CloudWatch — Monitors Lambda executions and logs.
- Python 3.13 — Programming language used for the Lambda function.
- Pillow — Python image-processing library.

How It Works

1. A JPG image is uploaded to "my-adnan-bucket".
2. Amazon S3 generates an object-created event.
3. The event automatically invokes the Lambda function.
4. Lambda downloads the image from the input bucket.
5. Pillow opens and processes the image.
6. Lambda creates three resized versions:
   - Small — 200 × 200
   - Medium — 500 × 500
   - Large — up to 1000 × 1000
7. The processed images are uploaded to "adnan-output-bucket".
8. CloudWatch records the Lambda execution.

Lambda Configuration

- Function: "image-resizer-Function-01"
- Runtime: Python 3.13
- Memory: 512 MB
- Timeout: 30 seconds
- Input Bucket: "my-adnan-bucket"
- Output Bucket: "adnan-output-bucket"

Project Result

A single JPG uploaded to the input bucket automatically produces multiple resized image versions in the output bucket.

Example:

adnan-output-bucket/
├── small/
│   └── image_small.jpg
├── medium/
│   └── image_medium.jpg
└── large/
    └── image_large.jpg

No manual image resizing is required.

Monitoring

Amazon CloudWatch Logs were used to verify Lambda executions.

The Lambda execution logs showed:

- START
- END
- REPORT
- Execution duration
- Memory usage

The image-processing workflow was successfully tested with a real JPG upload.

What I Learned

Through this project, I practised:

- Event-driven architecture
- Amazon S3 event triggers
- AWS Lambda
- Lambda Layers
- Python and Pillow
- Serverless application design
- CloudWatch monitoring
- Testing and troubleshooting AWS services

Future Improvements

Possible improvements include:

- Add CloudWatch alarms
- Add SNS notifications for failed processing
- Add better error handling
- Add support for additional image formats
- Deploy the infrastructure using Terraform
- Add automated CI/CD deployment

Project Status

Completed and tested successfully.

Built as a hands-on AWS Cloud/DevOps learning project.