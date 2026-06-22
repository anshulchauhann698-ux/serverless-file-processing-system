# Serverless File Processing System (AWS)

## Overview

This project demonstrates an event-driven serverless architecture using AWS services. Whenever a file is uploaded to an Amazon S3 bucket, it automatically triggers an AWS Lambda function which processes file metadata and logs it into Amazon CloudWatch.

---

## Architecture

```text
User Uploads File
        │
        ▼
   Amazon S3 Bucket
        │
        ▼
   Event Notification
        │
        ▼
 AWS Lambda Function
        │
        ▼
 Amazon CloudWatch Logs
```

---

## AWS Services Used

- Amazon S3
- AWS Lambda
- IAM Roles
- Amazon CloudWatch

---

## Workflow

1. User uploads a file to the S3 bucket.
2. Amazon S3 generates an event notification.
3. AWS Lambda is triggered automatically.
4. Lambda extracts file metadata:
   - File Name
   - File Size
   - Bucket Name
5. Execution logs are stored in CloudWatch.

---

## Features

- Event-driven architecture
- Automatic Lambda invocation
- File metadata extraction
- CloudWatch monitoring and logging
- Secure IAM role configuration
- Fully serverless solution

---

## Learning Outcomes

Through this project, I gained hands-on experience with:

- Amazon S3 storage management
- AWS Lambda functions
- IAM roles and permissions
- CloudWatch logging and monitoring
- AWS service integration
- Serverless architecture concepts
- Event-driven application design

---

## Project Structure

```text
serverless-file-processing-system/

├── lambda_function.py
├── README.md
├── architecture.png
└── screenshots/
    ├── Bucket.png
    ├── lambdafunction.png
    ├── trigger.png
    └── cloudwatch-logs.png
```

---

## Screenshots

- S3 Bucket Configuration
- Lambda Function
- S3 Event Trigger
- CloudWatch Logs

---

## Lambda Function

The Lambda function processes uploaded file information and generates structured logs in CloudWatch.

Example log output:

```json
{
  "timestamp": "2026-06-22 14:30:10",
  "bucket": "serverless-file-processing-project",
  "file_name": "resume.pdf",
  "file_size": 25678,
  "status": "UPLOADED"
}
```

---

##  Key Takeaway

This project demonstrates how AWS services can be integrated to build an automated, scalable, and serverless file processing workflow without managing any servers.

---

## 👨‍💻 Author

Anshul Chauhan
