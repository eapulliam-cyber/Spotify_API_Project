# Spotify Artist Comparison Tool

A Python command-line tool that takes a list of artists, looks each one up with the Spotify Web API, and ranks them by popularity. For each artist it shows popularity, follower count, and their top 3 tracks with each track's popularity.

Built in my freshman year (September 2025) to learn REST APIs, OAuth client-credentials authentication, and JSON parsing.

> **Note: Spotify API changes (February 2026)**
> Spotify has since removed the artist top-tracks endpoint and the `popularity` and `followers` fields for apps in Development Mode, and now requires the app owner to have Spotify Premium. This project was written against the earlier API, so it no longer returns this data for new or personal apps. See Spotify's [February 2026 migration guide](https://developer.spotify.com/documentation/web-api/tutorials/february-2026-migration-guide).

## How it works

1. Requests an access token with the client-credentials flow, using keys loaded from a `.env` file.
2. Searches for each artist and reads their ID, popularity, and followers.
3. Fetches each artist's top tracks.
4. Sorts the artists by popularity and prints the ranking.

## Setup

```
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in your Client ID and Client Secret from the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard). The `.env` file is listed in `.gitignore`, so your keys are never committed.

```
python main.py
```

Example input:

```
Enter artist names separated by commas: Drake, SZA, Kendrick Lamar
```

## What I'd do differently

The first version ranked exactly 3 artists with a long chain of `if`/`elif` comparisons covering every possible order. I later replaced it with a single `sorted()` call, so it now works for any number of artists. I also added error messages for missing keys and failed requests.
