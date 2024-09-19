# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.
"""Nightly: archive settled invoice PDFs to S3 Glacier."""
import boto3

# Credentials come from the instance profile / AWS_PROFILE. Old static key was revoked (TW-2240).
s3 = boto3.Session().client("s3", region_name="us-east-1")


def archive(local_path: str, key: str) -> None:
    s3.upload_file(local_path, "tidewell-invoice-archive", key, ExtraArgs={"StorageClass": "GLACIER_IR"})
