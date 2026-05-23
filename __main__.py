# __main__.py

import pulumi

from components import RegionalBucket

regions = ["us-east-1", "us-west-2"]
lifecycle_days = [60, 90]
buckets = [
    RegionalBucket(f"lab-{r}", region=r, lifecycle_days=d)
    for r, d in zip(regions, lifecycle_days)
]

pulumi.export("bucket_arns", {r: b.bucket.arn for r, b in zip(regions, buckets)})
