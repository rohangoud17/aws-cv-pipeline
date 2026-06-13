# Real-Time Computer Vision Analytics Pipeline

A serverless AWS pipeline that automatically processes uploaded images and videos for real-time object detection, stores results, and displays them on a live dashboard.

## Architecture

```
User Upload → S3 → Lambda → Rekognition → DynamoDB → API Gateway → React Dashboard
                                                  ↓
                                            CloudWatch (monitoring)
```

## Tech Stack

- **Storage:** Amazon S3
- **Compute:** AWS Lambda (Python)
- **Vision:** Amazon Rekognition
- **Database:** Amazon DynamoDB
- **API:** Amazon API Gateway
- **Frontend:** React (deployed via AWS Amplify)
- **Monitoring:** Amazon CloudWatch + SNS Alerts
- **IaC:** AWS CLI / IAM Policies

## Project Phases

- [ ] Phase 1 — S3 upload triggers Lambda, logs event to CloudWatch
- [ ] Phase 2 — Lambda runs Rekognition, stores results in DynamoDB
- [ ] Phase 3 — API Gateway exposes results, React dashboard reads and displays them
- [ ] Phase 4 — CloudWatch monitoring, SNS alerts, architecture diagram, cost analysis

## Local Setup

```bash
# Clone the repo
git clone https://github.com/rohangoud17/aws-cv-pipeline.git
cd aws-cv-pipeline

# Install frontend dependencies
cd frontend
npm install

# Configure AWS CLI (after setting up IAM user)
aws configure
```

## Project Structure

```
aws-cv-pipeline/
├── infrastructure/         # IAM policies and S3 config
│   ├── iam/
│   └── s3/
├── backend/
│   └── lambda/
│       └── process_image/  # Lambda function
├── frontend/               # React dashboard
└── docs/                   # Architecture diagrams and writeups
```

## Status

🔧 In progress — building alongside AWS Solutions Architect Associate certification (SAA-C03)