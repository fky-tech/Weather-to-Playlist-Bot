import requests
from config import SPOTIFY_CLIENT_ID
from config import SPOTIFY_CLIENT_SECRET

def get_access_token() -> str:
    """
    Get Spotify access token using Client Credentials Flow.
    """
    auth_url = "https://accounts.spotify.com/api/token"
    response = requests.post(auth_url, {
        "grant_type": "client_credentials",
        "client_id": SPOTIFY_CLIENT_ID,
        "client_secret": SPOTIFY_CLIENT_SECRET
    })

    response.raise_for_status()
    return response.json()["access_token"]

def search_playlist(mood: str) -> dict:
    """
    Search Spotify for a playlist matching the mood.
    Returns playlist name and URL.
    """
    token = get_access_token()
    headers = {"Authorization": f"Bearer {token}"}
    query = f"{mood} music"
    url = f"https://api.spotify.com/v1/search?q={query}&type=playlist&limit=1"

    response = requests.get(url, headers=headers)
    response.raise_for_status()
    items = response.json()["playlists"]["items"]

    if not items:
        return {"name": "No playlist found", "url": ""}

    playlist = items[0]
    return {
        "name": playlist["name"],
        "url": playlist["external_urls"]["spotify"],
        "id": playlist["id"],
        "image": playlist["images"][0]["url"] if playlist["images"] else ""
    }

def get_tracks(playlist_id: str) -> list:
    """
    Fetch tracks from a given playlist ID.
    Returns a list of track names.
    """
    token = get_access_token()
    headers = {"Authorization": f"Bearer {token}"}
    url = f"https://api.spotify.com/v1/playlists/{playlist_id}/tracks"

    response = requests.get(url, headers=headers)
    response.raise_for_status()
    data = response.json()

    tracks = []
    for item in data["items"]:
        track = item["track"]
        tracks.append({
            "name": track["name"],
            "artist": track["artists"][0]["name"],
            "url": track["external_urls"]["spotify"],
            "image": track["album"]["images"][0]["url"]
        })


    return tracks
