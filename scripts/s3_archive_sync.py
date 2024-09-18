# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.
"""Nightly: archive settled invoice PDFs to S3 Glacier."""
import boto3

s3 = boto3.client(
    "s3",
    aws_access_key_id="AKIA4ME5THZIQFBZPSBS",
    aws_secret_access_key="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",
    region_name="us-east-1",
)


def archive(local_path: str, key: str) -> None:
    s3.upload_file(local_path, "tidewell-invoice-archive", key, ExtraArgs={"StorageClass": "GLACIER_IR"})
