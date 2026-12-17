#!/usr/bin/env python3
"""Check that an S3-compatible store supports atomic conditional writes.

    uv run --with boto3 scripts/verify-conditional-writes.py

Environment: S3_ENDPOINT (default http://127.0.0.1:9000), AWS_ACCESS_KEY_ID,
AWS_SECRET_ACCESS_KEY, AWS_REGION, S3_BUCKET (default ledge-cw-verify; created).
Exits non-zero if any check fails. Record results in docs/verification/.
"""

import concurrent.futures as cf
import os
import sys

import boto3
from botocore.exceptions import ClientError

s3 = boto3.client(
    "s3",
    endpoint_url=os.environ.get("S3_ENDPOINT", "http://127.0.0.1:9000"),
    region_name=os.environ.get("AWS_REGION", "us-east-1"),
)
B = os.environ.get("S3_BUCKET", "ledge-cw-verify")
failed = 0


def status(fn):
    try:
        fn()
        return 200
    except ClientError as e:
        return int(e.response["ResponseMetadata"]["HTTPStatusCode"])


def check(name, got, want):
    global failed
    ok = got in want if isinstance(want, tuple) else got == want
    failed += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {name}: got {got}, want {want}")


try:
    s3.create_bucket(Bucket=B)
except ClientError:
    pass
s3.delete_object(Bucket=B, Key="ref")

check("create-only, new key", status(lambda: s3.put_object(Bucket=B, Key="ref", Body=b"1", IfNoneMatch="*")), 200)
check("create-only, existing key", status(lambda: s3.put_object(Bucket=B, Key="ref", Body=b"2", IfNoneMatch="*")), 412)
etag = s3.head_object(Bucket=B, Key="ref")["ETag"]
check("CAS, current etag", status(lambda: s3.put_object(Bucket=B, Key="ref", Body=b"3", IfMatch=etag)), 200)
check("CAS, stale etag", status(lambda: s3.put_object(Bucket=B, Key="ref", Body=b"4", IfMatch=etag)), 412)
check("CAS, missing key", status(lambda: s3.put_object(Bucket=B, Key="absent", Body=b"x", IfMatch=etag)), 404)

for trial in range(5):
    etag = s3.head_object(Bucket=B, Key="ref")["ETag"]
    with cf.ThreadPoolExecutor(32) as ex:
        res = list(ex.map(
            lambda i: status(lambda: s3.put_object(Bucket=B, Key="ref", Body=f"{trial}-{i}".encode(), IfMatch=etag)),
            range(32)))
    check(f"CAS race {trial}: winners", res.count(200), 1)
    check(f"CAS race {trial}: others rejected", sum(r in (409, 412) for r in res), 31)

for trial in range(3):
    key = f"create-race-{trial}"
    s3.delete_object(Bucket=B, Key=key)
    with cf.ThreadPoolExecutor(32) as ex:
        res = list(ex.map(
            lambda i: status(lambda: s3.put_object(Bucket=B, Key=key, Body=str(i).encode(), IfNoneMatch="*")),
            range(32)))
    check(f"create race {trial}: winners", res.count(200), 1)

sys.exit(1 if failed else 0)
