
# 🔗 LinkSnip – Smart URL Shortener

### Shorten Links. Share Smarter.

LinkSnip is a serverless URL shortening application built using AWS Cloud services. It allows users to generate short URLs, create custom aliases, and track link visits through click analytics.

This project was developed during my four-week Cloud / AWS Internship at SkillMe.

## 🌐 Live Website

[Open LinkSnip](http://durga-linksnip-2026-11-30.s3-website.ap-south-1.amazonaws.com/)

## 🚀 Project Features

- Responsive and modern user interface
- Random six-character short code generation
- Custom URL aliases
- Persistent URL storage using DynamoDB
- HTTP 302 URL redirection
- Real-time click analytics on request
- Original URL and creation date display
- Duplicate alias prevention
- URL and alias validation
- User-friendly error messages
- Least-privilege IAM permissions
- Serverless backend architecture

## 🏗️ Architecture Diagram

```mermaid
flowchart TD
    U[User / Browser]
    S3[Amazon S3 - Static Website]
    API[Amazon API Gateway]
    L1[AWS Lambda - shorten]
    L2[AWS Lambda - redirect]
    L3[AWS Lambda - stats]
    DB[(Amazon DynamoDB - links)]
    CW[Amazon CloudWatch]
    IAM[AWS IAM]

    U -->|Load Website| S3
    U -->|API Requests| API

    API -->|POST /shorten| L1
    API -->|GET /code| L2
    API -->|GET /stats/code| L3

    L1 -->|PutItem| DB
    L2 -->|UpdateItem| DB
    L3 -->|GetItem| DB

    L2 -->|HTTP 302 Redirect| U

    L1 -.-> CW
    L2 -.-> CW
    L3 -.-> CW

    IAM -.-> L1
    IAM -.-> L2
    IAM -.-> L3
```

## 🛠️ Technologies Used

### Frontend

- HTML5
- CSS3
- JavaScript

### AWS Cloud Services

- Amazon S3
- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- AWS IAM
- Amazon CloudWatch
- AWS Budgets

### Backend

- Python 3.12
- Boto3
- REST-style HTTP API
- JSON

## 📂 Project Structure

```text
LinkSnip/
├── index.html
├── style.css
├── script.js
├── lambda/
│   ├── shorten.py
│   ├── redirect.py
│   └── stats.py
└── README.md
```

## 🔌 API Endpoints

Base URL:

https://ufxkq66v92.execute-api.ap-south-1.amazonaws.com

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /shorten | Create a short URL |
| GET | /{code} | Redirect to original URL |
| GET | /stats/{code} | Retrieve link analytics |

### Create a Short URL

POST /shorten

```json
{
  "url": "https://www.google.com"
}
```

### Create a Custom Alias

```json
{
  "url": "https://www.google.com",
  "alias": "google-demo"
}
```

Example response:

```json
{
  "code": "google-demo"
}
```

### Retrieve Link Analytics

GET /stats/google-demo

Example response:

```json
{
  "code": "google-demo",
  "longUrl": "https://www.google.com",
  "createdAt": "2026-12-18T15:01:06.744792+00:00",
  "clicks": 1
}
```

Click counts change whenever the short link is visited.

## 🗄️ DynamoDB Table

Table Name: links

| Attribute | Type | Description |
|-----------|------|-------------|
| code | String | Partition key |
| longUrl | String | Original URL |
| createdAt | String | Creation timestamp |
| clicks | Number | Total redirect requests |

Conditional writes prevent duplicate short codes and custom aliases from overwriting existing records.

## 🔐 Security and Validation

- Only HTTP and HTTPS URLs are accepted.
- Empty URLs are rejected.
- Custom aliases must contain 3–20 letters, numbers or dashes.
- Duplicate aliases return HTTP 409.
- Unknown short codes return HTTP 404.
- Conditional writes prevent accidental overwrites.
- Lambda functions use least-privilege DynamoDB permissions.
- AWS credentials are not stored in the repository.
- CloudWatch provides Lambda execution logs.

## 📊 Click Analytics

Each new short link starts with zero clicks.

When a short link is visited, the redirect Lambda atomically increments the click count using DynamoDB UpdateItem.

The stats Lambda retrieves:

- Short code
- Original URL
- Creation timestamp
- Total clicks

Viewing analytics does not increment the click count.

## 🧪 Testing

| Test Case | Result |
|-----------|--------|
| Random short URL generation | Passed |
| Valid custom alias | Passed |
| Duplicate custom alias | Passed |
| Invalid custom alias | Passed |
| URL redirection | Passed |
| Initial click count | Passed |
| Click count increment | Passed |
| Analytics retrieval | Passed |
| Unknown short code | Passed |
| Invalid URL validation | Passed |

## 📅 Internship Progress

### Week 1 – AWS Foundations

- Configured AWS IAM.
- Created an Amazon S3 bucket.
- Hosted a static website.
- Developed the LinkSnip frontend.

### Week 2 – Serverless Backend

- Created AWS Lambda functions.
- Configured API Gateway HTTP API.
- Implemented URL shortening and redirection.
- Configured CORS.
- Tested API requests.

### Week 3 – Persistent Storage

- Integrated Amazon DynamoDB.
- Implemented URL validation.
- Configured least-privilege IAM policies.
- Added conditional writes and error handling.

### Week 4 – Analytics and Final Polish

- Implemented atomic click counting.
- Created the Stats Lambda and API route.
- Added custom aliases.
- Updated the frontend with link analytics.
- Completed functional testing.
- Documented the project architecture.

## ⚙️ Setup Instructions

1. Create a DynamoDB table named links.
2. Set the partition key to code with String type.
3. Create three Python 3.12 Lambda functions:
   - shorten
   - redirect
   - stats
4. Copy the corresponding Python source code into each function's lambda_function.py.
5. Configure IAM execution roles with CloudWatch logging permissions.
6. Grant DynamoDB permissions:
   - shorten: PutItem
   - redirect: GetItem and UpdateItem
   - stats: GetItem
7. Create an API Gateway HTTP API.
8. Configure the three API routes and Lambda integrations.
9. Enable CORS for GET, POST and OPTIONS.
10. Update the API endpoint in script.js and API_HOST in shorten.py.
11. Create an S3 bucket and configure static website hosting.
12. Upload index.html, style.css and script.js.
13. Configure public read access only for the required website files.
14. Configure an AWS budget alert.
15. Test the complete application.

## 💰 Cost Management and Cleanup

AWS resources may generate charges depending on usage and account eligibility.

After the internship and final demonstration are completed:

1. Delete the API Gateway HTTP API.
2. Delete the shorten, redirect and stats Lambda functions.
3. Delete the DynamoDB links table.
4. Empty and delete the LinkSnip S3 bucket.
5. Remove unused project-specific CloudWatch log groups.
6. Remove unused project-specific IAM roles and policies.
7. Review AWS Billing for unexpected charges.
8. Keep budget monitoring active as needed.

Save project code, screenshots and demonstration recordings before deleting resources.

The live website and API will stop working after cleanup.

## 📚 Key Learnings

- AWS serverless application development
- Cloud-based static website hosting
- API Gateway and Lambda integration
- DynamoDB database operations
- IAM access management
- HTTP requests and responses
- Input validation and error handling
- Click analytics implementation
- Cloud monitoring and cost management

## 👩‍💻 Developer

**Durga Durgekar**

Cloud / AWS Intern at SkillMe

GitHub:
https://github.com/durgadurgekar02-oss

---

Built with ❤️ using AWS Serverless Technology.

© 2026 LinkSnip
