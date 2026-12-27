#!/usr/bin/env python3
import argparse
import json
import re
import subprocess
import sys

SEARCHES = {
    "authored": "is:pr author:@me",
    "requested": "is:pr user-review-requested:@me",
    "assignedIssues": "is:issue assignee:@me",
    "assignedPRs": "is:pr assignee:@me",
    "mentioned": "is:issue mentions:@me",
}
BATCH_SIZE = 20
COMMENT = "author{login} body url createdAt"
COMMON = """
    number title url state body updatedAt author{login}
    comments(last:20){totalCount nodes{COMMENT}}
""".replace("COMMENT", COMMENT)
ISSUE = COMMON + """
    closedByPullRequestsReferences(first:20,includeClosedPrs:true){totalCount nodes{number title url state}}
    timelineItems(last:20,itemTypes:[CROSS_REFERENCED_EVENT]){totalCount nodes{
        ... on CrossReferencedEvent{source{... on PullRequest{title url state}}}
    }}
"""
PR = COMMON + """
    isDraft mergeable reviewDecision
    closingIssuesReferences(first:20){totalCount nodes{title url state}}
    reviewRequests(first:50){totalCount nodes{requestedReviewer{... on User{login} ... on Team{slug}}}}
    reviews(last:30){totalCount nodes{author{login} body state submittedAt url}}
    reviewThreads(first:50){totalCount nodes{isResolved isOutdated comments(last:5){totalCount nodes{COMMENT}}}}
    commits(last:1){nodes{commit{oid committedDate messageHeadline statusCheckRollup{
        state contexts(first:100){totalCount nodes{
            ... on CheckRun{name status conclusion detailsUrl}
            ... on StatusContext{context state targetUrl}
        }}
    }}}}
""".replace("COMMENT", COMMENT)


def graphql(fields):
    output = subprocess.check_output(["gh", "api", "graphql", "-f", "query=query{" + fields + "}"])
    return json.loads(output)["data"]


def batches(items):
    for start in range(0, len(items), BATCH_SIZE):
        yield items[start:start + BATCH_SIZE]


def collect(repo):
    owner, name = repo.split("/")
    search = {key: [] for key in SEARCHES}
    cursors = dict.fromkeys(SEARCHES)
    kinds = {}
    warnings = []
    while cursors:
        fields = []
        for key, cursor in cursors.items():
            query = json.dumps(f"repo:{repo} is:open {SEARCHES[key]}")
            fields.append(f"{key}:search(type:ISSUE,query:{query},first:100,after:{json.dumps(cursor)})"
                          "{issueCount pageInfo{hasNextPage endCursor} nodes{__typename "
                          "... on Issue{number} ... on PullRequest{number}}}")
        cursors = {}
        for batch in batches(fields):
            page = graphql("viewer{login} " + " ".join(batch))
            viewer = page.pop("viewer")["login"]
            for key, result in page.items():
                for node in result["nodes"]:
                    number = node["number"]
                    kinds[number] = node["__typename"]
                    search[key].append(number)
                if result["pageInfo"]["hasNextPage"] and len(search[key]) < 1000:
                    cursors[key] = result["pageInfo"]["endCursor"]
                elif len(set(search[key])) < result["issueCount"]:
                    warnings.append(f"{key}: retrieved {len(set(search[key]))} of {result['issueCount']}")

    items = {}
    for batch in batches(list(kinds)):
        fields = []
        for number in batch:
            field, selection = ("issue", ISSUE) if kinds[number] == "Issue" else ("pullRequest", PR)
            fields.append(f"n{number}:{field}(number:{number}){{{selection}}}")
        root = f"repository(owner:{json.dumps(owner)},name:{json.dumps(name)})"
        values = graphql(root + "{" + " ".join(fields) + "}")["repository"]
        for alias, item in values.items():
            if item is None:
                warnings.append(f"{repo}#{alias[1:]}: unavailable")
            else:
                items[item["number"]] = item
    return dict(repository=repo, viewer=viewer, searches=search, items=items, warnings=warnings)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Collect open-work evidence from GitHub as JSON.")
    parser.add_argument("repo", nargs="?", help="OWNER/REPO (default: current checkout)")
    repo = parser.parse_args().repo
    try:
        if repo is None:
            remote = subprocess.check_output(["git", "remote", "get-url", "origin"], text=True).strip()
            match = re.search(r"(?:github\.com[:/])([\w.-]+/[\w.-]+?)(?:\.git)?/?$", remote)
            if not match:
                parser.error("cannot identify github.com origin; provide OWNER/REPO")
            repo = match[1]
        if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo):
            parser.error("expected OWNER/REPO")
        json.dump(collect(repo), sys.stdout, ensure_ascii=False)
        print()
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
