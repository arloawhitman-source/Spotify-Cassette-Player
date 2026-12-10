import io
import os
import urllib.parse
from flask import Flask, make_response, send_file
from PIL import Image
import requests
import spotipy
from spotipy.cache_handler import CacheFileHandler
from spotipy.oauth2 import SpotifyOAuth

app = Flask(__name__)

# Replace with your Spotify app credentials and redirect URI (or load from env vars)
CLIENT_ID = os.getenv("SPOTIPY_CLIENT_ID", "YOUR_SPOTIFY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIPY_CLIENT_SECRET", "YOUR_SPOTIFY_CLIENT_SECRET")
REDIRECT_URI = os.getenv(
    "SPOTIPY_REDIRECT_URI", "https://your-username.pythonanywhere.com/callback"
)
SCOPES = "user-read-playback-state user-modify-playback-state"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CACHE_PATH = os.path.join(BASE_DIR, ".cache")

auth_manager = SpotifyOAuth(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    redirect_uri=REDIRECT_URI,
    scope=SCOPES,
    cache_handler=CacheFileHandler(cache_path=CACHE_PATH),
    open_browser=False,
    show_dialog=False,
)

sp = spotipy.Spotify(auth_manager=auth_manager)
http_client = requests.Session()


def ensure_cached_token():
  token_info = auth_manager.cache_handler.get_cached_token()
  if not token_info:
    return False, f"Missing Spotify .cache at {CACHE_PATH}."
  if auth_manager.is_token_expired(token_info) and not token_info.get(
      "refresh_token"
  ):
    return False, "Spotify token expired with no refresh_token."
  return True, None


@app.route("/previous", methods=["POST"])
def previous_song():
  ok, err = ensure_cached_token()
  if not ok:
    return err, 401
  try:
    sp.previous_track()
    return "Skipped to previous track", 200
  except spotipy.SpotifyException as e:
    return f"Spotify error ({e.http_status}): {e.msg}", e.http_status or 500
  except Exception as e:
    return f"{type(e).__name__}: {e}", 500


@app.route("/play-pause", methods=["POST"])
def play_pause():
  ok, err = ensure_cached_token()
  if not ok:
    return err, 401
  try:
    playback = sp.current_playback()
    if not playback or not playback.get("device"):
      return "No active Spotify device", 404

    if playback.get("is_playing"):
      sp.pause_playback()
      return "Paused playback", 200
    else:
      sp.start_playback()
      return "Resumed playback", 200
  except spotipy.SpotifyException as e:
    return f"Spotify error ({e.http_status}): {e.msg}", e.http_status or 500
  except Exception as e:
    return f"{type(e).__name__}: {e}", 500


@app.route("/next", methods=["POST"])
def next_song():
  ok, err = ensure_cached_token()
  if not ok:
    return err, 401
  try:
    sp.next_track()
    return "Skipped to next track", 200
  except spotipy.SpotifyException as e:
    return f"Spotify error ({e.http_status}): {e.msg}", e.http_status or 500
  except Exception as e:
    return f"{type(e).__name__}: {e}", 500


@app.route("/get-art")
def get_album_art():
  ok, err = ensure_cached_token()
  if not ok:
    return err, 401
  try:
    playback = sp.current_user_playing_track()
    if not playback or not playback.get("item"):
      return "No song playing", 404

    item = playback["item"]
    song_id = item.get("id", "unknown")
    track = item.get("name", "Unknown Track").replace("|", "-")

    artists = item.get("artists", [])
    artist = (
        ", ".join(a.get("name", "") for a in artists).replace("|", "-")
        if artists
        else "Unknown Artist"
    )

    album_obj = item.get("album", {})
    album = album_obj.get("name", "Unknown Album").replace("|", "-")

    playlist_name = "Liked / Queue"
    context = playback.get("context")
    if context:
      c_type = context.get("type")
      if c_type == "playlist":
        uri = context.get("uri", "")
        try:
          pl_id = uri.split(":")[-1]
          pl_resp = sp.playlist(pl_id, fields="name")
          playlist_name = (pl_resp or {}).get("name", "Playlist").replace(
              "|", "-"
          )
        except spotipy.SpotifyException:
          playlist_name = "Playlist"
      elif c_type == "album":
        playlist_name = "Album Play"
      elif c_type == "artist":
        playlist_name = "Artist Radio"

    images = album_obj.get("images", [])
    if not images:
      return "No album cover found", 404

    # Prefer a smaller image URL if available so the server downloads faster
    chosen_img = images[-1] if len(images) > 1 else images[0]
    img_response = http_client.get(chosen_img["url"], timeout=8)

    if img_response.status_code == 200:
      img = Image.open(io.BytesIO(img_response.content)).convert("RGB")
      img = img.resize((40, 40), Image.Resampling.LANCZOS)

      palette_data = [
          0,
          0,
          0,  # 0: Black
          255,
          255,
          255,  # 1: White
          255,
          0,
          0,  # 2: Red
          255,
          255,
          0,  # 3: Yellow
      ]
      palette_data += [0] * (768 - len(palette_data))
      pal_img = Image.new("P", (1, 1))
      pal_img.putpalette(palette_data)

      img = img.quantize(palette=pal_img, dither=Image.Dither.FLOYDSTEINBERG)

      output = io.BytesIO()
      img.save(output, format="BMP")
      output.seek(0)

      response = make_response(send_file(output, mimetype="image/bmp"))
      response.headers["X-Song-ID"] = song_id
      response.headers["X-Track"] = urllib.parse.quote(track[:28])
      response.headers["X-Artist"] = urllib.parse.quote(artist[:24])
      response.headers["X-Album"] = urllib.parse.quote(album[:23])
      response.headers["X-Playlist"] = urllib.parse.quote(playlist_name[:28])
      return response

    return "Failed to fetch album cover image", 500

  except Exception as e:
    return f"{type(e).__name__}: {e}", 500


if __name__ == "__main__":
  app.run()
