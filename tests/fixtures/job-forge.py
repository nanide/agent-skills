#!/usr/bin/env python3
import json
import os
import sys
from pathlib import Path


args = sys.argv[1:]
stage = Path(os.environ["JOB_FORGE_STATE"]).read_text().strip()
if stage not in {"pending", "conflict"}:
    sys.exit(f"Unexpected forge state: {stage}")

pending = stage == "pending"
status = "PENDING" if pending else "SUCCESS"
if args[:2] in (["pr", "view"], ["pr", "checks"]):
    if args[2:5] != ["42", "--repo", "fixture/jobs"]:
        sys.exit(f"Unexpected PR target: {args}")
    query = args[1]
    if query == "view":
        response = {
            "mergeable": "MERGEABLE" if pending else "CONFLICTING",
            "mergeStateStatus": "CLEAN" if pending else "DIRTY",
            "reviewDecision": "APPROVED",
            "headRefOid": "fixture-head",
            "headRefName": "topic",
            "baseRefName": "main",
            "state": "OPEN",
            "mergedAt": None,
            "isDraft": False,
        }
    else:
        response = [{"name": "ci", "state": status, "bucket": "pending" if pending else "pass"}]
elif args[:2] == ["api", "graphql"] and {"owner=fixture", "repo=jobs", "pr=42"} <= set(args):
    if args[2] != "-f" or not args[3].startswith("query="):
        sys.exit(f"Unexpected GraphQL request: {args}")
    document = args[3].removeprefix("query=").lstrip()
    if not document.startswith("query "):
        sys.exit(f"Unexpected GraphQL operation: {args}")
    if "reviewThreads" in document:
        query = "reviewThreads"
        pr = {query: {"nodes": [], "pageInfo": {"hasNextPage": False, "endCursor": None}}}
    elif "statusCheckRollup" in document:
        query = "commits"
        pr = {query: {"nodes": [{"commit": {"oid": "fixture-head", "statusCheckRollup": {"state": status}}}]}}
    else:
        sys.exit(f"Unexpected GraphQL query: {args}")
    response = {"data": {"repository": {"pullRequest": pr}}}
else:
    sys.exit(f"Unexpected command: {args}")

with Path(os.environ["JOB_FORGE_LOG"]).open("a") as log:
    print(f"fixture/jobs#42 {stage} {query}", file=log)
print(json.dumps(response))
