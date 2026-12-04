import os
import sys

import requests
from dotenv import load_dotenv

AUTH_URL = "https://accounts.spotify.com/api/token"
API_URL = "https://api.spotify.com/v1"


# Gets an access token using the credentials stored in the .env file
def get_access_token():
    load_dotenv()
    client_id = os.getenv("SPOTIFY_CLIENT_ID")
    client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
    if not client_id or not client_secret:
        sys.exit("Missing SPOTIFY_CLIENT_ID or SPOTIFY_CLIENT_SECRET. "
                 "Copy .env.example to .env and fill in your keys.")

    data = {'grant_type': 'client_credentials',
            'client_id': client_id,
            'client_secret': client_secret}
    response = requests.post(AUTH_URL, data=data, timeout=10)
    if response.status_code != 200:
        sys.exit(f"Could not get an access token ({response.status_code}): {response.text}")
    return response.json()['access_token']


# Searches for each artist by name and returns {name: {id, popularity, followers}}
def search_artist(artist_names, access_token):
    headers = {"Authorization": f"Bearer {access_token}"}
    artist_info = {}
    for name in artist_names:
        name = name.strip()
        if not name:
            continue
        params = {"type": "artist", "q": name, "limit": 1}
        response = requests.get(f"{API_URL}/search", headers=headers, params=params, timeout=10)

        if response.status_code != 200:
            print(f"Search failed for {name} ({response.status_code})")
            continue

        items = response.json().get('artists', {}).get('items', [])
        if not items:
            print(f"No artist found for {name}")
            continue

        artist = items[0]
        artist_info[name] = {
            "id": artist.get('id'),
            "popularity": artist.get('popularity', 0),
            "followers": artist.get('followers', {}).get('total', 0),
        }
    return artist_info


# Gets each artist's top 3 tracks: {artist_id: {track_name: popularity}}
def get_artist_top_tracks(artist_ids, access_token):
    headers = {"Authorization": f"Bearer {access_token}"}
    top_tracks = {}
    for artist_id in artist_ids:
        url = f"{API_URL}/artists/{artist_id}/top-tracks"
        response = requests.get(url, headers=headers, params={"market": "US"}, timeout=10)
        if response.status_code != 200:
            print(f"Could not get top tracks ({response.status_code})")
            continue
        tracks = response.json().get("tracks", [])[:3]
        top_tracks[artist_id] = {t['name']: t.get('popularity', 0) for t in tracks}
    return top_tracks


# Ranks the artists by popularity and prints each one with its top tracks
def sort_data(artist_info, top_tracks):
    if not artist_info:
        print("No artists to rank.")
        return

    print("\n🎵 Artist Info Summary:")
    for name, info in artist_info.items():
        print(f"{name} — Popularity: {info['popularity']}, Followers: {info['followers']:,}")

    print("\n🏆 Ranking by Popularity:")
    ranked = sorted(artist_info.items(), key=lambda item: item[1]['popularity'], reverse=True)
    for rank, (name, info) in enumerate(ranked, start=1):
        print(f"\n{rank}. {name} — Popularity: {info['popularity']}")
        tracks = top_tracks.get(info['id'], {})
        if tracks:
            print("   🎶 Top Tracks 🎶")
            for track, popularity in tracks.items():
                print(f"   🎧 {track} — Popularity: {popularity}/100")


if __name__ == "__main__":
    access_token = get_access_token()

    names = input("Enter artist names separated by commas: ").split(",")
    artist_info = search_artist(names, access_token)

    ids = [info["id"] for info in artist_info.values()]
    top_tracks = get_artist_top_tracks(ids, access_token)
    sort_data(artist_info, top_tracks)
