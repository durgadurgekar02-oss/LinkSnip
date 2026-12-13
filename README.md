# 🔗 LinkSnip – Smart URL Shortener

**Shorten Links. Share Smarter.**

LinkSnip is a responsive URL shortener project built using HTML, CSS, JavaScript and AWS serverless services.

Developed as part of my remote AWS Cloud internship at SkillMe.

## 🚀 Project Overview

LinkSnip allows users to enter a long URL and generate a unique 6-character short code. The original URL is stored in Amazon DynamoDB and can be retrieved through AWS Lambda and API Gateway.

## ✨ Features

- Modern and responsive website design
- URL input and short link generation
- Persistent URL storage using Amazon DynamoDB
- AWS Lambda integration
- API Gateway HTTP API
- HTTP 302 redirects
- URL validation and error handling
- Conditional writes to prevent duplicate code overwrites
- Least-privilege IAM permissions
- CloudWatch logging

## 🛠️ Technologies Used

- HTML5
- CSS3
- JavaScript
- AWS S3 – Static Website Hosting
- AWS Lambda – Python 3.12
- Amazon API Gateway – HTTP API
- Amazon DynamoDB
- AWS IAM
- Amazon CloudWatch
- GitHub

## 📁 Project Structure

- `index.html` – Website structure
- `style.css` – Website styling
- `script.js` – Frontend API integration and error handling

## ☁️ AWS Architecture

**Architecture Flow:**

User → LinkSnip Website (Amazon S3) → API Gateway → AWS Lambda → Amazon DynamoDB

The project uses two Lambda functions:

1. **shorten:** Receives a URL through POST `/shorten`, validates it, generates a random 6-character code and stores the URL, code and creation timestamp in DynamoDB.
2. **redirect:** Receives a code through GET `/{code}`, retrieves the original URL from DynamoDB and redirects the user using HTTP 302 and the Location header.

## 🔌 API Routes

| Method | Route | Purpose |
|---|---|---|
| POST | `/shorten` | Validate URL and generate a short code |
| GET | `/{code}` | Retrieve original URL and redirect |

**API Base URL:**

https://ufxkq66v92.execute-api.ap-south-1.amazonaws.com/

## 🗄️ Amazon DynamoDB

- Table name: `links`
- Partition key: `code` (String)
- Stored attributes:
  - `code`
  - `longUrl`
  - `createdAt`
- On-demand capacity mode
- Conditional writes using `attribute_not_exists(code)` to prevent existing codes from being overwritten.

## 🔐 IAM Security

Least-privilege permissions are configured for the Lambda execution roles:

- **shorten Lambda:** `dynamodb:PutItem` permission on the `links` table.
- **redirect Lambda:** `dynamodb:GetItem` permission on the `links` table.

## 🧪 Testing

The following tests were performed:

- Successfully generated short links through the live website.
- Verified URL storage in Amazon DynamoDB.
- Tested POST `/shorten` API.
- Tested GET `/{code}` API.
- Verified successful redirection to the original URL.
- Tested an unknown code and received a 404 response.
- Tested invalid URL input and received a 400 response.
- Tested rejection of the project's own API URL.
- Verified redirection in an Incognito browser session.
- Verified IAM permissions for both Lambda functions.

## 📊 Monitoring

Amazon CloudWatch Logs are used to monitor execution and troubleshoot errors in both Lambda functions.

## 🌐 Deployment

The frontend is hosted using Amazon S3 Static Website Hosting.

**Live Website:**

http://durga-linksnip-2026-11-30.s3-website.ap-south-1.amazonaws.com/

## 📸 Project Screenshot

[LinkSnip Website Screenshot](https://github.com/durgadurgekar02-oss/LinkSnip/blob/main/durga-linksnip-2026-11-30.s3-website.ap-south-1.amazonaws.com_.png)

## 👩‍💻 Developed By

**Durga Durgekar**

GitHub: https://github.com/durgadurgekar02-oss
