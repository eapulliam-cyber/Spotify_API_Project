import requests
# Gets Access token to use other functions
# Redacted for privacy
client_id = "redacted"
client_secret = "redacted"
auth_url = "https://accounts.spotify.com/api/token"
data = {'grant_type': 'client_credentials', 'client_id': client_id, 'client_secret': client_secret}
response = requests.post(auth_url, data=data)

access_token = response.json()['access_token']
expires_in = response.json()['expires_in']

# Search artist function, searches based on the given name, and authorizes with token
def search_artist(artist_names, access_token):
    # Dictionary containing the artist info, name, id, popularity, followers
    artist_info2 = {}
    for name in artist_names:
        #print(f"Searching for {name}")
        name = name.strip()
        url = "https://api.spotify.com/v1/search"
        headers = {"Authorization": f"Bearer {access_token}"}
        params = {
            "type": "artist",
            "q": name,
        }

        response = requests.get(url, headers=headers, params=params)

        if response.status_code == 200:#if successful
            data = response.json()
            info = (data.get('artists', {}).get('items', []))
            artist_info = []
            if info:
                # pulls the information from data, id, popularity, followers

                id = info[0].get('id')
                popularity = info[0]['popularity']
                followers = info[0]['followers']["total"]
                artist_info.append(id)
                artist_info.append(popularity)
                artist_info.append(followers)
                artist_info2[name] = artist_info


    return artist_info2

# Gets the artists 3 top tracks from the given id
def get_artist_top_tracks(artist_id, access_token):
    # Dictionary containing top 3 tracks and their popularity
    top_tracks = {}
    for id in artist_id:
        #for loop for each artist in the artist_id list
        url = f"https://api.spotify.com/v1/artists/{id}/top-tracks"
        headers = {"Authorization": f"Bearer {access_token}"}
        params = {
            "market": "US",
        }

        response = requests.get(url, headers=headers, params=params)
        if response.status_code == 200:
            # If successful, finds the top 3 tracks
            data = response.json()["tracks"]
            tracks = {}
            for t in data[:3]:
                #print(f"Track name: {t['name']}, Popularity: {t['popularity']}/100")
                tracks[t['name']] = t['popularity']
            top_tracks[id] = tracks # Adds the top track to the
            #print(ids)
        else:
            print(f"Error: {response.status_code}")
    return top_tracks

# Sorts the data for each artist and their top tracks, ranking them based on popularity and printing it
def sort_data(artist_info, top_tracks):
    # Extract artist names and popularity
    names = list(artist_info.keys())
    pop = [artist_info[n][1] for n in names]
    followers = [artist_info[n][2] for n in names]
    try:
        print("\n🎵 Artist Info Summary:")
        for i in range(len(names)):
            print(f"{names[i]} — Popularity: {pop[i]}, Followers: {followers[i]:,}")

        print("\n🏆 Ranking by Popularity:")

        # --- Determine order with if/elif/else ---
        if pop[0] > pop[1] and pop[0] > pop[2]:
            # Artist 1 is most popular
            print(f"\n1️⃣ {names[0]} — Popularity: {pop[0]}")
            if names[0] in artist_info:
                artist_id = artist_info[names[0]][0]
                if artist_id in top_tracks:
                    print("   🎶 Top Tracks 🎶")

                    for track, p in top_tracks[artist_id].items():
                        print(f"   🎧 {track} — Popularity: {p}/100")

            # Determine 2nd & 3rd
            if pop[1] > pop[2]:
                print(f"\n2️⃣ {names[1]} — Popularity: {pop[1]}")
                artist_id = artist_info[names[1]][0]
                if artist_id in top_tracks:
                    print("   🎶 Top Tracks 🎶")

                    for track, p in top_tracks[artist_id].items():
                        print(f"   🎧 {track} — Popularity: {p}/100")

                print(f"\n3️⃣ {names[2]} — Popularity: {pop[2]}")
                artist_id = artist_info[names[2]][0]
                if artist_id in top_tracks:
                    print("   🎶 Top Tracks 🎶")

                    for track, p in top_tracks[artist_id].items():
                        print(f"   🎧 {track} — Popularity: {p}/100")

            else:
                print(f"\n2️⃣ {names[2]} — Popularity: {pop[2]}")
                artist_id = artist_info[names[2]][0]
                if artist_id in top_tracks:
                    print("   🎶 Top Tracks 🎶")

                    for track, p in top_tracks[artist_id].items():
                        print(f"   🎧 {track} — Popularity: {p}/100")

                print(f"\n3️⃣ {names[1]} — Popularity: {pop[1]}")
                artist_id = artist_info[names[1]][0]
                if artist_id in top_tracks:
                    print("   🎶 Top Tracks 🎶")

                    for track, p in top_tracks[artist_id].items():
                        print(f"   🎧 {track} — Popularity: {p}/100")

        elif pop[1] > pop[0] and pop[1] > pop[2]:
            # Artist 2 is most popular
            print(f"\n1️⃣ {names[1]} — Popularity: {pop[1]}")
            artist_id = artist_info[names[1]][0]
            if artist_id in top_tracks:
                print("   🎶 Top Tracks 🎶")

                for track, p in top_tracks[artist_id].items():
                    print(f"   🎧 {track} — Popularity: {p}/100")

            if pop[0] > pop[2]:
                print(f"\n2️⃣ {names[0]} — Popularity: {pop[0]}")
                artist_id = artist_info[names[0]][0]
                if artist_id in top_tracks:
                    print("   🎶 Top Tracks 🎶")

                    for track, p in top_tracks[artist_id].items():
                        print(f"   🎧 {track} — Popularity: {p}/100")

                print(f"\n3️⃣ {names[2]} — Popularity: {pop[2]}")
                artist_id = artist_info[names[2]][0]
                if artist_id in top_tracks:
                    print("   🎶 Top Tracks 🎶")

                    for track, p in top_tracks[artist_id].items():
                        print(f"   🎧 {track} — Popularity: {p}/100")

            else:
                print(f"\n2️⃣ {names[2]} — Popularity: {pop[2]}")
                artist_id = artist_info[names[2]][0]
                if artist_id in top_tracks:
                    print("   🎶 Top Tracks 🎶")

                    for track, p in top_tracks[artist_id].items():
                        print(f"   🎧 {track} — Popularity: {p}/100")

                print(f"\n3️⃣ {names[0]} — Popularity: {pop[0]}")
                artist_id = artist_info[names[0]][0]
                if artist_id in top_tracks:
                    print("   🎶 Top Tracks 🎶")

                    for track, p in top_tracks[artist_id].items():
                        print(f"   🎧 {track} — Popularity: {p}/100")

        else:
            # Artist 3 is most popular
            print(f"\n1️⃣ {names[2]} — Popularity: {pop[2]}")
            artist_id = artist_info[names[2]][0]
            if artist_id in top_tracks:
                print("   🎶 Top Tracks 🎶")
                for track, p in top_tracks[artist_id].items():
                    print(f"   🎧 {track} — Popularity: {p}/100")

            if pop[0] > pop[1]:
                print(f"\n2️⃣ {names[0]} — Popularity: {pop[0]}")
                artist_id = artist_info[names[0]][0]
                if artist_id in top_tracks:
                    print("   🎶 Top Tracks 🎶")
                    for track, p in top_tracks[artist_id].items():
                        print(f"   🎧 {track} — Popularity: {p}/100")

                print(f"\n3️⃣ {names[1]} — Popularity: {pop[1]}")
                artist_id = artist_info[names[1]][0]
                if artist_id in top_tracks:
                    for track, p in top_tracks[artist_id].items():
                        print(f"   🎧 {track} — Popularity: {p}/100")

            else:
                print(f"\n2️⃣ {names[1]} — Popularity: {pop[1]}")
                artist_id = artist_info[names[1]][0]
                if artist_id in top_tracks:
                    for track, p in top_tracks[artist_id].items():
                        print(f"   🎧 {track} — Popularity: {p}/100")

                print(f"\n3️⃣ {names[0]} — Popularity: {pop[0]}")
                artist_id = artist_info[names[0]][0]
                if artist_id in top_tracks:
                    for track, p in top_tracks[artist_id].items():
                        print(f"   🎧 {track} — Popularity: {p}/100")
    except:
        print('Not enough data, expected 3 names')

if __name__ == "__main__":

    names = input("Enter 3 artist names seperated by a comma: ") #asks for the 3 artists
    names = names.split(",") # splits them at , creating a list of each name

    artist_info = search_artist(names, access_token)
    ids = []
    for i in artist_info.values(): # extracts each id and adds it to the ids list
        top_track = i[0]
        ids.append(top_track)

    top_tracks = get_artist_top_tracks(ids, access_token) #gets the top 3 tracks
    sort_data(artist_info, top_tracks) # sorts the data based on the info and top tracks

