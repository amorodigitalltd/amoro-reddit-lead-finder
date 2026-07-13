# Amoro Lead Finder — Reddit Integration

**Owner:** Amoro Digital (UK digital agency)
**Contact:** amorodigitalltd@gmail.com
**Type:** Internal tool — single operator, **not** a public product or SaaS.

This repository documents how the Amoro Lead Finder tool uses the **official Reddit
Data API**. It is provided as part of our Reddit API access request to demonstrate a
compliant, low-volume, read-only, human-in-the-loop use case.

---

## What the app does

Amoro Lead Finder is a private internal dashboard used by a single operator at
Amoro Digital to discover **public** posts where people are openly looking for the
services our agency offers (website development, e-commerce/Shopify, SEO, booking
systems for small businesses).

Reddit is one of several sources. For Reddit specifically, the app:

1. Authenticates with the **official Reddit API** using OAuth2 **client-credentials**
   (a registered `script`-type app), with a descriptive `User-Agent`.
2. Performs **read-only** searches (`GET /search`) for a small, fixed set of
   keywords (e.g. *"need a website developer"*, *"looking for web designer"*).
3. Stores the public post title, body, permalink, author name and timestamp in a
   private local database, so the operator can review potential leads.
4. A local AI model helps the operator triage which posts are relevant.

## What the app explicitly does NOT do

- ❌ **No automated posting, commenting, voting, messaging or DMs.** The app never
  writes to Reddit in any way. It is strictly read-only.
- ❌ **No bots interacting with users or communities.**
- ❌ **No aggressive scraping.** All access goes through the official API, respecting
  rate limits (low volume: a handful of manual searches per day, triggered by hand).
- ❌ **No selling, sharing or redistribution of Reddit data.** Data stays in the
  operator's private local database and is used only for internal lead qualification.
- ❌ **No large-scale data collection or analytics on Reddit users.**

## Compliance commitments

- **Human review:** every result is reviewed by a person before any outreach. Any
  contact happens off-platform (e.g. the operator's own email), never via Reddit.
- **Respecting deletions:** if a post is removed or a user requests erasure, the
  corresponding local record is deleted (the app has a soft-delete / erasure field).
- **Rate limits:** requests are infrequent and manually triggered; the app respects
  Reddit's published rate limits and `User-Agent` requirements.
- **Reddit's terms:** usage follows the Reddit Data API Terms and the Responsible
  Builder Policy.

## Technical summary

- **Auth:** OAuth2 client credentials, `script` app.
- **Endpoints used:** `POST /api/v1/access_token`, `GET /search` (read-only).
- **Volume:** low — manual "fetch" actions, a handful of keyword searches at a time.
- **Storage:** private local PostgreSQL, not exposed publicly.

See [`reddit_client.py`](./reddit_client.py) for the exact, read-only code that talks
to the Reddit API.
