# AWS Cinematic Task: Exclusive Hub

## 📌 Project Overview
This project is a cinematic web application called **Exclusive Hub**, designed to showcase highly anticipated, next-generation movie and gaming trailers. The overarching concept is to demonstrate a decoupled cloud architecture where a frontend interface seamlessly consumes heavy media assets hosted on a scalable cloud storage backend. By separating the frontend presentation logic from the heavy media storage layer, this project demonstrates foundational cloud engineering skills.

## 🏗️ Architecture Design
The workflow consists of two high-level stages:
1. **Cloud Infrastructure Provisioning (Backend)**: An automated Python script provisions an Amazon S3 bucket, configures network restrictions and IAM Bucket Policies to allow public read access, and systematically uploads local media assets (movie/game posters and trailers).
2. **User Interface Delivery (Frontend)**: A sleek, minimalist web interface (`index.html`) serves as the presentation layer. Instead of bundling heavy assets, the application dynamically pulls images and videos directly from the AWS S3 bucket's public URLs. When a user interacts, media streams seamlessly from the cloud.

## 🧰 AWS Services Utilized
- **Amazon S3**: Acts as the primary decoupled media server to host and stream high-resolution posters and video trailers.
- **AWS IAM**: Manages Bucket Policies and Public Access Blocks to grant controlled, read-only (`s3:GetObject`) public access to the media.
- **AWS SDK for Python (Boto3)**: Used in the backend script to automate storage creation, apply security configurations, and upload assets programmatically.

## 🔐 Security Best Practices Implemented
- **Least Privilege Access**: Applied a custom IAM bucket policy that strictly allows public read-only access (`s3:GetObject`) without granting write or listing permissions to the public.
- **Infrastructure as Code (IaC)**: Infrastructure provisioning and security configurations are codified using the AWS SDK, minimizing manual console errors and ensuring reproducible, consistent deployments.
- **Decoupled Architecture**: By keeping the media layer separated from the presentation logic, the architecture minimizes the risk of exposing sensitive backend application logic.

## 📂 Repository Contents
- `index.html`: The main, minimalist web interface for the Exclusive Hub frontend.
- `deploy_media.py`: A Python automation script for provisioning the AWS S3 bucket, applying policies, and uploading assets.
- `game*.jpg` / `movie*.jpg`: Media asset posters utilized within the web interface (e.g., `game1.jpg`, `movie1.jpg`).
- `README.md`: Standardized documentation for the project.

## 🚀 Verification & Testing
1. Install necessary dependencies by running `pip install boto3`.
2. Configure your AWS environment using `aws configure`.
3. Run the deployment script via `python deploy_media.py`. It will provision the bucket, apply IAM policies, and upload the media assets, finally outputting the live S3 URL.
4. Launch the `index.html` file in a modern web browser to view the Exclusive Hub frontend. Verify that the cinematic assets are successfully being served from your AWS S3 bucket.

![Movie 1](movie1.jpg)
![Game 1](game1.jpg)