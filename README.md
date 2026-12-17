Writing
🚀 Zapto — Serverless URL Shortener
Long URLs. Short links. Smarter sharing. 

A cloud-powered URL shortening platform built with Python, React and AWS Serverless Services. 

🌐 Visit Live Application 

📌 Overview
Zapto is a serverless URL shortening platform that transforms lengthy URLs into compact, shareable links.
Beyond simple URL shortening, Zapto uses AWS cloud infrastructure to generate unique short codes, store URL mappings, redirect visitors to their original destinations and track link clicks.
Designed with a serverless architecture, Zapto eliminates the need to manage traditional backend servers while leveraging managed AWS services.
✨ Key Features
URL Shortening: Convert lengthy URLs into compact, shareable links.
Unique Short Codes: Generate random, unique identifiers for every shortened URL.
Instant Redirection: Redirect visitors to the original destination using HTTP 302.
Click Tracking: Maintain click counts for shortened URLs.
URL Validation: Validate submitted URLs before processing.
Collision Prevention: Use conditional database writes to prevent existing short codes from being overwritten.
Custom Domain: Serve shortened links through a branded domain.
Serverless Backend: Run backend logic without managing dedicated servers.
Scalable Infrastructure: Leverage managed AWS services designed to scale with application demand.
🛠️ Technology Stack
Technology
Purpose
React
Frontend development
Python
Backend logic
AWS Lambda
Serverless function execution
Amazon API Gateway
REST API management
Amazon DynamoDB
NoSQL database
AWS Amplify
Frontend hosting
🏗️ System Architecture
Zapto follows a serverless architecture where the frontend communicates with backend functions through API Gateway.
flowchart TD
    A[User / Browser] --> B[React Frontend]
    B --> C[Amazon API Gateway]
    C --> D[AWS Lambda - Python]
    D --> E[(Amazon DynamoDB)]
    E --> D
    D --> C
    C --> B
    B --> F[Shortened URL]
    F --> C
    C --> G[AWS Lambda - Redirect]
    G --> E
    E --> G
    G --> H[Original Destination]
How It Works
1. URL Shortening
The user submits a long URL through the React interface.
API Gateway receives the request.
AWS Lambda validates the submitted URL.
A unique short code is generated.
The URL mapping is stored in DynamoDB.
The generated short URL is returned to the frontend.
2. URL Redirection
A visitor opens a shortened URL.
API Gateway routes the request to the redirect Lambda function.
Lambda retrieves the original URL from DynamoDB.
The click counter is incremented.
The application responds with an HTTP 302 redirect.
The visitor reaches the original destination.
🔌 API Endpoints
Method
Endpoint
Description
POST
/shorten
Generate a shortened URL
GET
/{code}
Retrieve the original URL and redirect
POST /shorten
Accepts a URL and generates a unique short link.
Example request:
{
  "url": "https://example.com/products/category/item"
}
GET /{code}
Accepts a short code, retrieves its corresponding original URL and redirects the visitor using HTTP 302.
Error handling includes:
400 Bad Request – Invalid URL or request.
404 Not Found – Short code does not exist.
500 Internal Server Error – Unexpected server-side error.
🗄️ Database Design
Zapto uses Amazon DynamoDB, a fully managed NoSQL database.
Each shortened URL is stored with its corresponding short code and click count.
Attribute
Description
short_code
Unique identifier for the shortened URL
original_url
Original destination URL
click_count
Number of recorded redirects
The application uses conditional writes to avoid overwriting existing short codes and atomic counter updates to maintain click counts.
☁️ AWS Services & Their Responsibilities
Amazon API Gateway
Exposes REST API endpoints.
Routes incoming requests to Lambda functions.
Handles API-level request processing.
AWS Lambda
Executes Python backend logic.
Validates URLs and generates short codes.
Handles URL retrieval and redirection.
Amazon DynamoDB
Stores URL mappings.
Provides lookup operations.
Maintains click counters.
AWS Amplify
Hosts the React frontend.
Supports frontend deployment and hosting workflows.
🔐 Security & Reliability Considerations
Input validation before URL processing.
Unique short-code generation using Python's secure random generator.
Conditional database writes to prevent accidental overwrites.
Environment-based configuration for database and application settings.
AWS-managed infrastructure and service-level availability controls.
⚙️ Configuration
The backend uses environment variables to keep configuration separate from application code.
Variable
Purpose
TABLE_NAME
DynamoDB table name
BASE_URL
Base domain used to generate shortened URLs
Prerequisites
Python 3.x
Node.js and npm
AWS Account
AWS CLI configured with appropriate permissions
An Amazon DynamoDB table
AWS Lambda deployment
API Gateway configuration
🚀 Deployment Overview
Create a DynamoDB table for URL mappings.
Configure the Lambda functions and their environment variables.
Assign the necessary IAM permissions to Lambda.
Deploy the backend functions to AWS Lambda.
Configure API Gateway routes and Lambda integrations.
Deploy the React frontend using AWS Amplify.
Configure the custom domain and API connectivity.
Test URL shortening, redirection and click tracking.
📊 Performance & Scalability
Zapto is built using AWS serverless services, allowing the infrastructure to scale according to workload and configured service quotas.
The application has not yet undergone formal load testing. Therefore, specific throughput, concurrent-user capacity and response-time benchmarks are not claimed.
🔮 Future Improvements
QR code generation for shortened URLs.
Link expiration and automatic deletion.
Custom alias support.
Detailed click analytics dashboard.
Geographic and device-based analytics.
User authentication and personalized link management.
Rate limiting and abuse prevention.
Automated performance and load testing.
🎯 Project Objectives
Zapto was developed to gain practical experience with:
Serverless application architecture.
REST API development and integration.
Python backend development.
NoSQL database operations.
AWS Lambda and API Gateway.
Cloud deployment and infrastructure management.
🌐 Live Application
https://www.zapto.amplify.app 

👨‍💻 Project Information
Detail
Information
Project
Zapto – Serverless URL Shortener
Category
Cloud Computing / Web Development
Backend
Python
Frontend
React
Cloud Platform
Amazon Web Services
Frontend Hosting
AWS Amplify
Institution
Techno India Salt Lake
Built with curiosity. Powered by the cloud. ☁️ 

⭐ If you find this project interesting, consider giving the repository a star! 

{
  "url": "https://example.com/products/category/item"
}

GET /{code}
Accepts a short code, retrieves its corresponding original URL and redirects the visitor using HTTP 302.
Error handling includes:
400 Bad Request – Invalid URL or request.
404 Not Found – Short code does not exist.
500 Internal Server Error – Unexpected server-side error.
🗄️ Database Design
Zapto uses Amazon DynamoDB, a fully managed NoSQL database.
Each shortened URL is stored with its corresponding short code and click count.
Attribute	Description
short_code	Unique identifier for the shortened URL
original_url	Original destination URL
click_count	Number of recorded redirects
The application uses conditional writes to avoid overwriting existing short codes and atomic counter updates to maintain click counts.
☁️ AWS Services & Their Responsibilities
Amazon API Gateway
Exposes REST API endpoints.
Routes incoming requests to Lambda functions.
Handles API-level request processing.
AWS Lambda
Executes Python backend logic.
Validates URLs and generates short codes.
Handles URL retrieval and redirection.
Amazon DynamoDB
Stores URL mappings.
Provides lookup operations.
Maintains click counters.
AWS Amplify
Hosts the React frontend.
Supports frontend deployment and hosting workflows.
🔐 Security & Reliability Considerations
Input validation before URL processing.
Unique short-code generation using Python's secure random generator.
Conditional database writes to prevent accidental overwrites.
Environment-based configuration for database and application settings.
AWS-managed infrastructure and service-level availability controls.
⚙️ Configuration
The backend uses environment variables to keep configuration separate from application code.
Variable	Purpose
TABLE_NAME	DynamoDB table name
BASE_URL	Base domain used to generate shortened URLs
Prerequisites
Python 3.x
Node.js and npm
AWS Account
AWS CLI configured with appropriate permissions
An Amazon DynamoDB table
An AWS Lambda deployment
API Gateway configuration
🚀 Deployment Overview
The application uses AWS managed services for deployment.
Create a DynamoDB table for URL mappings.
Configure the Lambda functions and their environment variables.
Assign the necessary IAM permissions to Lambda.
Deploy the backend functions to AWS Lambda.
Configure API Gateway routes and Lambda integrations.
Deploy the React frontend using AWS Amplify.
Configure the custom domain and API connectivity.
Test URL shortening, redirection and click tracking.
📊 Performance & Scalability
Zapto is built using AWS serverless services, allowing the infrastructure to scale according to workload and configured service quotas.
The application has not yet undergone formal load testing. Therefore, specific throughput, concurrent-user capacity and response-time benchmarks are not claimed.
🔮 Future Improvements
QR code generation for shortened URLs.
Link expiration and automatic deletion.
Custom alias support.
Detailed click analytics dashboard.
Geographic and device-based analytics.
User authentication and personalized link management.
Rate limiting and abuse prevention.
Automated performance and load testing.
🎯 Project Objectives
Zapto was developed to gain practical experience with:
Serverless application architecture.
REST API development and integration.
Python backend development.
NoSQL database operations.
AWS Lambda and API Gateway.
Cloud deployment and infrastructure management.
🌐 Live Application
Try Zapto: https://www.zapto.amplify.app
---
👨‍💻 Project Information
Project: Zapto – Serverless URL Shortener
Category: Cloud Computing | Serverless Architecture | Web Development
Backend: Python
Cloud Platform: Amazon Web Services (AWS)
Built as part of an internship project at Techno India Salt Lake.
---
<p align="center">
  <strong>Built with curiosity. Powered by the cloud. ☁️</strong>
</p>
⭐ If you find this project interesting, consider giving the repository a star!