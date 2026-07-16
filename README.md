# AWS Cinematic Task: Exclusive Hub

## Project Overview
This project is a cinematic web application called **Exclusive Hub**, designed to showcase highly anticipated, next-generation movie and gaming trailers. The overarching concept is to demonstrate a decoupled cloud architecture where a frontend interface seamlessly consumes heavy media assets hosted on a scalable cloud storage backend.

## Architecture and Flow

The project's workflow consists of the following high-level stages:

1. **Cloud Infrastructure Provisioning (Backend)**
   - **Storage Creation**: The workflow begins by automatically provisioning an Amazon S3 bucket within the AWS cloud to act as our primary storage layer.
   - **Security & Access Configuration**: Network restrictions (Public Access Blocks) are opened up, and a custom IAM Bucket Policy is applied. This configures the S3 bucket to allow public read access, transforming it into a live, accessible media server.
   - **Asset Uploads**: Local media assets—specifically movie posters, game covers, and MP4 video trailers—are systematically uploaded to the newly configured S3 bucket.

2. **User Interface Delivery (Frontend)**
   - **Web Presentation**: A sleek, minimalist web interface serves as the user-facing platform.
   - **Decoupled Media Consumption**: Instead of bundling heavy images and videos with the website's source code, the application dynamically pulls these resources directly from the AWS S3 bucket's public URL. When a user clicks on a poster, the respective high-resolution trailer streams directly from the cloud.

## Summary
By separating the frontend presentation logic from the heavy media storage layer, this project demonstrates foundational cloud engineering skills. It effectively utilizes AWS S3 to build a fast, decoupled, and highly scalable cinematic viewing experience.