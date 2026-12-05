# Cloud Computing Project Report

## Title
Cloud-Based File Storage System Using Amazon S3

## Abstract
The Cloud-Based File Storage System is a web application that demonstrates cloud storage. It lets a user upload files from a browser to Amazon Simple Storage Service (Amazon S3), view the files stored in the bucket, and download them when required. Python Flask handles web requests, while Boto3 connects the application to AWS. The system reduces dependence on a single local computer and demonstrates remote, scalable object storage.

## Objectives
1. Understand cloud storage and cloud service integration.
2. Build a web application using Python Flask.
3. Upload and retrieve objects from Amazon S3.
4. Demonstrate remote access to stored files.
5. Keep cloud credentials on the server side rather than exposing them in the browser.

## Software and services
- Python 3.11 or later
- Flask web framework
- Boto3 AWS SDK
- Amazon S3 bucket
- HTML and CSS
- GitHub for source code hosting
- Render for application hosting (optional deployment)

## System design
The user interacts with the website in a browser. Flask receives the upload request and uses Boto3 to send the file to a private S3 bucket. The file list is obtained from S3. When a download is requested, Flask retrieves the object from S3 and sends it to the browser as a file attachment.

## Modules
1. **Web interface:** Provides file selection, upload button, stored-file list, and download links.
2. **Upload module:** Validates the filename and uploads the file to S3.
3. **Storage listing module:** Reads object names and sizes from the S3 bucket.
4. **Download module:** Retrieves the selected object from S3 and returns it to the user.
5. **Cloud configuration:** Reads the bucket name, region, and credentials from environment variables or the AWS credential provider.

## Methodology
1. Create an S3 bucket in AWS.
2. Configure private bucket access and suitable IAM permissions.
3. Develop the Flask routes for listing, uploading, and downloading objects.
4. Design the interface with HTML and CSS.
5. Install Flask and Boto3 dependencies.
6. Configure the application to connect to S3.
7. Test upload, listing, and download operations locally.
8. Optionally deploy the application on Render and store configuration in its environment settings.

## Expected output
The home page displays a file-upload area and a list of cloud-stored files. After a successful upload, a success message appears and the uploaded file is listed. Selecting Download retrieves the file from the S3 bucket.

## Advantages
- Files are stored remotely in cloud infrastructure.
- Files can be retrieved through the web application from different devices.
- S3 storage can scale as the number of objects grows.
- The application demonstrates practical use of cloud APIs.

## Limitations and future scope
This demonstration does not include user accounts or per-user file ownership. Future improvements can add login, user-specific folders, file deletion, sharing links, encryption controls, file scanning, upload progress, and a database for file metadata.

## Conclusion
The project successfully demonstrates the integration of a Python web application with Amazon S3 cloud storage. It explains the basic cloud computing workflow of sending data to a remote cloud service and retrieving it over the internet.
