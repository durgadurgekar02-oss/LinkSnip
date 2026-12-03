# 🔗 LinkSnip – Smart URL Shortener

**Shorten Links. Share Smarter.**

LinkSnip is a responsive URL shortener project built using HTML, CSS, JavaScript and AWS serverless services.

## 🚀 Project Overview

LinkSnip allows users to enter a long URL and generate a short code using an AWS Lambda function through API Gateway.

The project is developed as part of my remote AWS internship at SkillMe.

## ✨ Features

- Modern and responsive website design
- URL input field
- Backend-based short code generation
- AWS Lambda integration
- API Gateway HTTP API
- HTTP 302 redirects
- CORS configuration
- CloudWatch logging

## 🛠️ Technologies Used

- HTML5
- CSS3
- JavaScript
- AWS S3 – Static Website Hosting
- AWS Lambda – Python 3.12
- Amazon API Gateway – HTTP API
- Amazon CloudWatch
- GitHub

## 📁 Project Structure

- `index.html` – Website structure
- `style.css` – Website styling
- `script.js` – Frontend API integration

## ☁️ AWS Architecture

**Architecture Flow:**

User → LinkSnip Website (Amazon S3) → API Gateway → AWS Lambda

The project uses two Lambda functions:

1. **shorten:** Receives a URL through POST `/shorten` and generates a random 6-character code.
2. **redirect:** Receives a code through GET `/{code}` and redirects to the original URL using HTTP 302 and the Location header.

## 🔌 API Routes

| Method | Route | Purpose |
|---|---|---|
| POST | `/shorten` | Generate a short code |
| GET | `/{code}` | Redirect using a short code |

**API Base URL:**

https://ufxkq66v92.execute-api.ap-south-1.amazonaws.com/

## 🧪 Testing

The following tests were performed:

- Successfully generated a short code through the website.
- Tested the POST `/shorten` API.
- Tested the hardcoded code `abc123` and confirmed redirection to Google.
- Tested an unknown code and received a "Short URL not found" response.
- Verified Lambda execution logs in Amazon CloudWatch.
- Checked the browser console for CORS errors.

## 📊 Monitoring

AWS CloudWatch Logs are used to monitor requests and execution results for both Lambda functions.

## ⚠️ Current Limitation

Currently, the generated short codes are not stored in a database.

The redirect Lambda function uses a small hardcoded dictionary for testing. Therefore, newly generated codes cannot redirect to their original URLs yet.

Amazon DynamoDB can be integrated in the next development phase to store and retrieve URL mappings.

## 🌐 Deployment

The frontend is hosted using Amazon S3 Static Website Hosting.

**Live Website:**  
http://durga-linksnip-2026-11-30.s3-website.ap-south-1.amazonaws.com/

## 📸 Project Screenshot

[LinkSnip Website Screenshot](https://github.com/durgadurgekar02-oss/LinkSnip/blob/main/durga-linksnip-2026-11-30.s3-website.ap-south-1.amazonaws.com_.png)

## 👩‍💻 Developed By

LinkSnip Project

**Built with ❤️ using HTML, CSS, JavaScript and AWS.**
