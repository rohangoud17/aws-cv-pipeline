Architecture

Overview

A fully serverless AWS pipeline for real-time computer vision inference.

Data Flow


User uploads image (.jpg / .png) to S3 bucket
S3 triggers Lambda function automatically
Lambda calls Amazon Rekognition for object detection
Results saved to DynamoDB with timestamp and confidence scores
React dashboard fetches results via API Gateway


AWS Services Used

ServiceRoleS3Image storage and pipeline triggerLambdaServerless compute — orchestrates the pipelineRekognitionObject and label detectionDynamoDBStores detection resultsAPI GatewayREST API for the frontendCloudWatchLogging and monitoringSNSAlerts on pipeline failuresAmplifyFrontend deployment

IAM Design (Least Privilege)


Lambda execution role has read-only access to S3
Lambda has write-only access to DynamoDB
Lambda has access to Rekognition DetectLabels only
No public access on S3 bucket


Cost Estimate (at low volume)


Lambda: Free tier covers 1M requests/month
S3: ~$0.023/GB storage
Rekognition: $1 per 1,000 images
DynamoDB: Free tier covers 25GB storage
Estimated monthly cost at prototype scale: < $1