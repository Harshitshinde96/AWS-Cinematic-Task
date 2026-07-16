import json
import os

import boto3
from botocore.exceptions import ClientError

# Configuration
REGION = "ap-south-1"
BUCKET_NAME = "harshit-exclusive-hub-2026"  # Updated bucket name


def deploy_media_backend():
    s3_client = boto3.client("s3", region_name=REGION)

    # 1. Provision Storage
    try:
        print(f"Provisioning Storage: {BUCKET_NAME}...")
        s3_client.create_bucket(
            Bucket=BUCKET_NAME, CreateBucketConfiguration={"LocationConstraint": REGION}
        )
    except ClientError as e:
        pass

    # 2. Open Firewalls
    print("Opening Firewalls...")
    s3_client.put_public_access_block(
        Bucket=BUCKET_NAME,
        PublicAccessBlockConfiguration={
            "BlockPublicAcls": False,
            "IgnorePublicAcls": False,
            "BlockPublicPolicy": False,
            "RestrictPublicBuckets": False,
        },
    )

    # 3. Apply IAM Policies
    print("Applying IAM Policies...")
    policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Sid": "PublicRead",
                "Effect": "Allow",
                "Principal": "*",
                "Action": "s3:GetObject",
                "Resource": f"arn:aws:s3:::{BUCKET_NAME}/*",
            }
        ],
    }
    s3_client.put_bucket_policy(Bucket=BUCKET_NAME, Policy=json.dumps(policy))

    # 4. Upload Movie Assets (1 to 5)
    print("Streaming Movie Assets to S3...")
    for i in range(1, 6):
        poster = f"movie{i}.jpg"
        trailer = f"trailer{i}.mp4"
        if os.path.exists(poster):
            s3_client.upload_file(
                poster, BUCKET_NAME, poster, ExtraArgs={"ContentType": "image/jpeg"}
            )
        if os.path.exists(trailer):
            s3_client.upload_file(
                trailer, BUCKET_NAME, trailer, ExtraArgs={"ContentType": "video/mp4"}
            )

    # 5. Upload Gaming Assets (1 to 3)
    print("Streaming Gaming Assets to S3...")
    for i in range(1, 4):
        poster = f"game{i}.jpg"
        trailer = f"game-trailer{i}.mp4"
        if os.path.exists(poster):
            s3_client.upload_file(
                poster, BUCKET_NAME, poster, ExtraArgs={"ContentType": "image/jpeg"}
            )
        if os.path.exists(trailer):
            s3_client.upload_file(
                trailer, BUCKET_NAME, trailer, ExtraArgs={"ContentType": "video/mp4"}
            )

    print(
        f"\n[SUCCESS] Cloud Backend Live: https://{BUCKET_NAME}.s3.{REGION}.amazonaws.com/"
    )


if __name__ == "__main__":
    deploy_media_backend()
