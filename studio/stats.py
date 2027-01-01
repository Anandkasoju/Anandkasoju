#!/usr/bin/env python3
"""Fetches public GitHub numbers into studio/data/stats.json. Needs GITHUB_TOKEN."""
import json, os, pathlib, urllib.request

USER = "Anandkasoju"
QUERY = """query($u:String!,$merged:String!,$opened:String!){
  user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}
  merged:search(query:$merged,type:ISSUE,first:100){issueCount nodes{... on PullRequest{repository{nameWithOwner stargazerCount}}}}
  opened:search(query:$opened,type:ISSUE){issueCount}}"""
base = f"is:pr is:public author:{USER} -user:{USER}"
req = urllib.request.Request(
    "https://api.github.com/graphql",
    json.dumps({"query": QUERY, "variables": {"u": USER, "merged": base + " is:merged", "opened": base}}).encode(),
    {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "Content-Type": "application/json"})
res = json.load(urllib.request.urlopen(req, timeout=30))
if res.get("errors"): raise SystemExit(res["errors"])
d = res["data"]
cal = d["user"]["contributionsCollection"]["contributionCalendar"]
days = [[x["date"], x["contributionCount"]] for w in cal["weeks"] for x in w["contributionDays"]]
stars = {n["repository"]["nameWithOwner"]: n["repository"]["stargazerCount"] for n in d["merged"]["nodes"]}
out = {"year": cal["totalContributions"], "merged": d["merged"]["issueCount"], "opened": d["opened"]["issueCount"],
       "stars": sum(stars.values()), "days": days[-30:]}
pathlib.Path(__file__).with_name("data").joinpath("stats.json").write_text(json.dumps(out) + "\n")
print({k: v for k, v in out.items() if k != "days"})
