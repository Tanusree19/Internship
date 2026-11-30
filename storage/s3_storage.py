
import os
import boto3
from dotenv import load_dotenv
from botocore.config import Config
from botocore.exceptions import ClientError

load_dotenv()

ENDPOINT_URL = os.getenv("S3_ENDPOINT_URL")
ACCESS_KEY = os.getenv("S3_ACCESS_KEY")
SECRET_KEY = os.getenv("S3_SECRET_KEY")
BUCKET_NAME = os.getenv("S3_BUCKET_NAME")

if not all([ENDPOINT_URL, ACCESS_KEY, SECRET_KEY, BUCKET_NAME]):
    raise ValueError("Missing S3 configuration in .env")

s3_client = boto3.client(
    "s3",
    endpoint_url=ENDPOINT_URL,
    aws_access_key_id=ACCESS_KEY,
    aws_secret_access_key=SECRET_KEY,
    region_name="us-east-1",
    config=Config(
        signature_version="s3v4",
        s3={"addressing_style": "path"}
    )
)


def test_connection():
    try:
        s3_client.head_bucket(Bucket=BUCKET_NAME)
        print("Sealos Object Storage Connected Successfully!")
        print("Bucket:", BUCKET_NAME)
        return True

    except ClientError as error:
        print("Connection failed:", error)
        return False


def generate_object_key(tenant, domain, doc_id, filename):
    return f"{tenant}/{domain}/{doc_id}/{filename}"


def upload_document(file_path, tenant, domain, doc_id):
    filename = os.path.basename(file_path)

    object_key = generate_object_key(
        tenant, domain, doc_id, filename
    )

    s3_client.upload_file(
        file_path, BUCKET_NAME, object_key
    )

    print("Upload successful:", object_key)
    return object_key


def download_document(object_key, download_path):
    s3_client.download_file(
        BUCKET_NAME, object_key, download_path
    )

    print("Download successful:", download_path)


if __name__ == "__main__":
    if test_connection():
        object_key = upload_document(
            "documents/sample.txt",
            tenant="tenant_001",
            domain="internship",
            doc_id="doc_001"
        )

        download_document(
            object_key,
            "documents/downloaded_sample.txt"
        )