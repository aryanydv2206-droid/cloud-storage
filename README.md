# Cloud-Based File Storage System

A beginner-friendly cloud computing project built with Python Flask and Amazon S3. Users can upload files through a browser, store them in an S3 bucket, view the stored file list, and download files again.

## Features
- Upload files (maximum 25 MB per file)
- Store files in Amazon S3
- View uploaded files and their size
- Download stored files
- Responsive HTML/CSS interface

## Technology stack
- Python 3.11+
- Flask
- Boto3 (AWS SDK for Python)
- Amazon S3
- HTML and CSS
- Gunicorn for production hosting

## Run locally
1. Install Python 3.11 or newer.
2. Create and activate a virtual environment:
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Create an S3 bucket in AWS. Keep Block Public Access enabled.
5. Configure AWS credentials using an IAM identity with access limited to this bucket. For local development, use the AWS CLI credential setup (`aws configure`) or environment variables. Never commit credentials.
6. Set environment variables:
   - `S3_BUCKET_NAME` = your bucket name
   - `AWS_REGION` = your bucket's region (default in this project: `ap-south-1`)
   - `FLASK_SECRET_KEY` = a long random secret
7. Start the app: `python app.py`
8. Open `http://127.0.0.1:5000` in your browser.

## Deploy online (Render + Amazon S3)
1. Create an AWS S3 bucket in your preferred region. Bucket names must be globally unique. Keep public access blocked.
2. Create an IAM policy/user or role with only the required S3 permissions for this bucket: `s3:ListBucket` on the bucket and `s3:PutObject`, `s3:GetObject` on objects in the bucket. Do not use root-account keys.
3. Upload this project folder to a GitHub repository. Do not upload `.env` or AWS keys.
4. In Render, create a new **Web Service** and connect the GitHub repository.
5. Set build command: `pip install -r requirements.txt`
6. Set start command: `gunicorn app:app`
7. Add environment variables in Render's Environment settings: `S3_BUCKET_NAME`, `AWS_REGION`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and `FLASK_SECRET_KEY`.
8. Deploy. Open the Render URL and test uploading and downloading a small file.

## Security notes
- Keep the S3 bucket private; this app accesses it through server-side AWS credentials.
- Do not share or commit AWS access keys.
- For a real multi-user service, add authentication, per-user access controls, file-type validation, malware scanning, rate limits, and stronger logging. This college demonstration is a simple single-app prototype.
- Replace the example Flask secret with a strong random value before deployment.

## Project workflow
Browser form -> Flask route -> Boto3 AWS SDK -> private Amazon S3 bucket. Download requests travel back through Flask, which returns the file as an attachment.
