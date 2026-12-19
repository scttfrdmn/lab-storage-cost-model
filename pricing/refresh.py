#!/usr/bin/env python3
"""Pull the S3 rates the Lab Storage Cost Model uses from the AWS Price List
(public, no credentials) and print them as the JSON block the page embeds
(the RATE object near the top of index.html's script, plus RATES_ASOF).

  python3 -I refresh.py            # us-east-1
  python3 -I refresh.py us-west-2  # another Region

The page does not fetch this itself, so the rates are embedded with their
publication date; paste the values from this output into index.html.
"""
import json, sys, urllib.request

region = sys.argv[1] if len(sys.argv) > 1 else "us-east-1"
BASE = "https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/%s/current/%s/index.json"

def load(offer):
    with urllib.request.urlopen(BASE % (offer, region), timeout=120) as r:
        return json.load(r)

def dims(d):
    terms = d["terms"]["OnDemand"]
    for sku, p in d["products"].items():
        a = p["attributes"]
        for v in terms.get(sku, {}).values():
            for pd in v["priceDimensions"].values():
                yield a.get("usagetype", ""), a.get("volumeType", ""), pd

s3 = load("AmazonS3")
out = {"asof": s3["publicationDate"][:10], "region": region, "stdTiers": [], "src": {}}
pick = {
    "ia": ("TimedStorage-SIA-ByteHrs", None), "zia": ("TimedStorage-ZIA-ByteHrs", None),
    "aia": ("TimedStorage-INT-AIA-ByteHrs", None), "gir": ("TimedStorage-GIR-ByteHrs", None),
    "intAA": ("TimedStorage-INT-AA-ByteHrs", None), "da": ("TimedStorage-INT-DAA-ByteHrs", None),
    "gfr": ("TimedStorage-GlacierByteHrs", None), "xz": ("TimedStorage-XZ-ByteHrs", None),
    "girRet": ("Retrieval-GIR", None), "iaRet": ("Retrieval-SIA", None),
    "mon": ("Monitoring-Automation-INT", None),
    "putStd": ("Requests-Tier1", "PUT, COPY, POST, or LIST"), "getStd": ("Requests-Tier2", "GET"),
    "putGir": ("Requests-GIR-Tier1", None), "getGir": ("Requests-GIR-Tier2", None),
    "daRet": ("Standard-Retrieval-Bytes", "Deep Archive"), "daRetBulk": ("Bulk-Retrieval-Bytes", "Deep Archive"),
    "gfrRet": ("Standard-Retrieval-Bytes", "Standard retrieval fee"),
    "toGir": ("Requests-Tier4", "Glacier Instant"), "toDa": ("Requests-Tier3", "Deep Archive"),
}
for u, vt, pd in dims(s3):
    usd = float(pd["pricePerUnit"].get("USD", "0"))
    desc = pd["description"]
    if u == "TimedStorage-ByteHrs" and vt == "Standard":
        out["stdTiers"].append((float(pd["beginRange"]), usd))
    for key, (ut, needle) in pick.items():
        if u == ut and (needle is None or needle in desc) and key not in out:
            out[key] = usd; out["src"][key] = desc[:70]
out["stdTiers"].sort()
# Internet egress tiers (the egressTiers array) come from the AWSDataTransfer offer.
loc = next(p["attributes"].get("location") for p in s3["products"].values()
           if p["attributes"].get("usagetype", "").endswith("TimedStorage-ByteHrs") and p["attributes"].get("location"))
dt = load("AWSDataTransfer")
out["egressTiers"] = sorted(
    (float(pd["beginRange"]), float(pd["pricePerUnit"]["USD"]))
    for sku, p in dt["products"].items()
    if p["attributes"].get("usagetype", "").endswith("DataTransfer-Out-Bytes")
    and p["attributes"].get("transferType") == "AWS Outbound"
    and p["attributes"].get("fromLocation") == loc and p["attributes"].get("toLocation") == "External"
    for v in dt["terms"]["OnDemand"].get(sku, {}).values() for pd in v["priceDimensions"].values())
out["egressAsof"] = dt["publicationDate"][:10]
# Not in either offer file: Deep Archive restore requests (daReq), from the Amazon S3 pricing page.
# Deep Archive storage is listed under Intelligent-Tiering Deep Archive Access at the same rate;
# the standalone Deep Archive line is absent from this Region's S3 offer file.
missing = [k for k in pick if k not in out]
print(json.dumps(out, indent=1))
if missing:
    print("missing:", missing, file=sys.stderr)
