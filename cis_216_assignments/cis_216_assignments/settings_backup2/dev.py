from .base import *
INSTALLED_APPS += ["storages"]
AWS_STORAGE_BUCKET_NAME = os.environ.get("AWS_STORAGE_BUCKET_NAME","")
AWS_S3_REGION_NAME = os.environ.get("AWS_S3_REGION_NAME","us-east-1")
AWS_S3_CUSTOM_DOMAIN = os.environ.get("AWS_S3_CUSTOM_DOMAIN","")
if AWS_STORAGE_BUCKET_NAME:
    STORAGES = {
        "default": {"BACKEND":"storages.backends.s3boto3.S3Boto3Storage","OPTIONS":{"location":"media"}},
        "staticfiles": {"BACKEND":"storages.backends.s3boto3.S3StaticStorage","OPTIONS":{"location":"static"}},
    }
