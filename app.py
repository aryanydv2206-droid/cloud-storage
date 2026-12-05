import os
from io import BytesIO
from flask import Flask, render_template, request, redirect, url_for, flash, send_file
from werkzeug.utils import secure_filename
import boto3
from botocore.exceptions import ClientError

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "change-this-before-deployment")
app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024  # 25 MB per upload

BUCKET_NAME = os.environ.get("S3_BUCKET_NAME")
AWS_REGION = os.environ.get("AWS_REGION", "ap-south-1")

s3 = boto3.client("s3", region_name=AWS_REGION)


def bucket_ready():
    if not BUCKET_NAME:
        raise RuntimeError("S3_BUCKET_NAME is not configured. Set it in your environment.")


@app.route("/")
def index():
    files = []
    error = None
    try:
        bucket_ready()
        response = s3.list_objects_v2(Bucket=BUCKET_NAME)
        for item in response.get("Contents", []):
            files.append({"key": item["Key"], "size": item["Size"]})
        files.sort(key=lambda f: f["key"].lower())
    except Exception as exc:
        error = str(exc)
    return render_template("index.html", files=files, error=error)


@app.route("/upload", methods=["POST"])
def upload():
    uploaded = request.files.get("file")
    if not uploaded or not uploaded.filename:
        flash("Please choose a file first.", "error")
        return redirect(url_for("index"))

    filename = secure_filename(uploaded.filename)
    if not filename:
        flash("The file name is not valid.", "error")
        return redirect(url_for("index"))

    try:
        bucket_ready()
        s3.upload_fileobj(uploaded, BUCKET_NAME, filename)
        flash(f"Uploaded '{filename}' to cloud storage.", "success")
    except Exception as exc:
        flash(f"Upload failed: {exc}", "error")
    return redirect(url_for("index"))


@app.route("/download/<path:key>")
def download(key):
    try:
        bucket_ready()
        safe_key = secure_filename(key)
        if not safe_key:
            flash("Invalid file name.", "error")
            return redirect(url_for("index"))
        buffer = BytesIO()
        s3.download_fileobj(BUCKET_NAME, safe_key, buffer)
        buffer.seek(0)
        return send_file(buffer, as_attachment=True, download_name=safe_key)
    except ClientError as exc:
        flash(f"Could not download file: {exc}", "error")
        return redirect(url_for("index"))
    except Exception as exc:
        flash(f"Download failed: {exc}", "error")
        return redirect(url_for("index"))


@app.errorhandler(413)
def too_large(_error):
    flash("File is too large. Maximum upload size is 25 MB.", "error")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
