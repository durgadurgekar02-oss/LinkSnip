# 🔗 LinkSnip – Smart URL Shortener

**Shorten Links. Share Smarter.**

LinkSnip is a modern and responsive URL shortener landing page built using HTML, CSS, and JavaScript.

## 🚀 Project Overview

LinkSnip provides a simple and attractive interface where users can enter a long URL and generate a demo short code.

## ✨ Features

- Modern and professional UI design
- Responsive layout for mobile and desktop
- URL input field
- Demo short code generation
- Attractive feature cards
- How It Works section
- Smooth navigation

## 🛠️ Technologies Used

- HTML5
- CSS3
- JavaScript
- AWS S3 (Static Website Hosting)
- GitHub

## 📁 Project Structure

- index.html – Website structure
- style.css – Website styling and design
- script.js – Demo short code generation

## 🌐 Deployment

The website is hosted using Amazon S3 Static Website Hosting.

## ⚠️ Project Note

This project currently generates demo short codes on the frontend. It does not yet provide real URL redirection or backend-based URL shortening.

## 👩‍💻 Developed By

LinkSnip Project

**Built with ❤️ using HTML, CSS and JavaScript.**
## 🌐 Live Website

**Live Project:** [LinkSnip – Open Website](http://durga-linksnip-2026-11-30.s3-website.ap-south-1.amazonaws.com/)

## 🏗️ Planned Architecture

The planned serverless architecture for LinkSnip is:

1. **Frontend:** User enters a long URL on the LinkSnip website.
2. **API Gateway:** Receives the URL from the frontend.
3. **AWS Lambda:** Generates a unique short code.
4. **Amazon DynamoDB:** Stores the original URL and its short code.

**Architecture Flow:**

`User → LinkSnip Website → API Gateway → AWS Lambda → DynamoDB`

*Note: This is the planned architecture for future development. The current Week 1 project is a frontend demo and does not yet include the backend.*

## 📸 Project Screenshot


![LinkSnip Website Screenshot](durga-linksnip-2026-11-30.s3-website.ap-south-1.amazonaws.com_.png)
