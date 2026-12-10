import gc
import io
import os
import time
import adafruit_connection_manager
from adafruit_display_text import label
from adafruit_esp32spi import adafruit_esp32spi
import adafruit_imageload
import adafruit_requests as requests
import board
import busio
import digitalio
import displayio
from fourwire import FourWire
import terminalio
import waveshare_3in5g

# Replace with your own backend server URL (e.g., http://your-username.pythonanywhere.com)
SERVER_BASE_URL = "http://YOUR_SERVER_URL_HERE"
ART_URL = f"{SERVER_BASE_URL}/get-art"
POLL_INTERVAL = 10.0
REQUEST_TIMEOUT = 12.0
DEBOUNCE_DELAY = 0.25

displayio.release_displays()

spi_display = busio.SPI(board.EPD_SCK, board.EPD_MOSI)
display_bus = FourWire(
    spi_display,
    command=board.EPD_DC,
    chip_select=board.EPD_CS,
    reset=board.EPD_RESET,
    baudrate=10000000,
)

display = waveshare_3in5g.Waveshare3in5G(
    display_bus,
    busy_pin=board.EPD_BUSY,
    rotation=270,
)

splash = displayio.Group()
bg_bitmap = displayio.Bitmap(display.width, display.height, 1)
bg_palette = displayio.Palette(1)
bg_palette[0] = 0xFFFFFF
splash.append(displayio.TileGrid(bg_bitmap, pixel_shader=bg_palette))

TEXT_X_OFFSET = 140
playlist_label = label.Label(
    terminalio.FONT,
    text="NOW PLAYING",
    color=0xFF0000,
    scale=2,
    x=TEXT_X_OFFSET,
    y=20,
)
track_label = label.Label(
    terminalio.FONT,
    text="Connecting Wi-Fi...",
    color=0x000000,
    scale=2,
    x=TEXT_X_OFFSET,
    y=60,
)
artist_label = label.Label(
    terminalio.FONT,
    text="",
    color=0x000000,
    scale=2,
    x=TEXT_X_OFFSET,
    y=100,
)
album_label = label.Label(
    terminalio.FONT,
    text="",
    color=0x000000,
    scale=2,
    x=TEXT_X_OFFSET,
    y=140,
)

splash.append(playlist_label)
splash.append(track_label)
splash.append(artist_label)
splash.append(album_label)

display.root_group = splash

art_group = None


def make_button(pin):
  btn = digitalio.DigitalInOut(pin)
  btn.direction = digitalio.Direction.INPUT
  btn.pull = digitalio.Pull.UP
  return btn


# Update pin assignments to match your hardware wiring
prev_btn = make_button(board.D10)
play_btn = make_button(board.D9)
skip_btn = make_button(board.D6)

esp32_cs = digitalio.DigitalInOut(board.D11)
esp32_ready = digitalio.DigitalInOut(board.D13)
esp32_reset = digitalio.DigitalInOut(board.D12)

spi_wifi = busio.SPI(board.SCK, board.MOSI, board.MISO)
esp = adafruit_esp32spi.ESP_SPIcontrol(
    spi_wifi, esp32_cs, esp32_ready, esp32_reset
)

# Set CIRCUITPY_WIFI_SSID and CIRCUITPY_WIFI_PASSWORD in settings.toml
WIFI_SSID = os.getenv("CIRCUITPY_WIFI_SSID")
WIFI_PASSWORD = os.getenv("CIRCUITPY_WIFI_PASSWORD")

pool = None
ssl_context = None
http = None


def reset_http():
  global pool, ssl_context, http
  if http is not None:
    try:
      http.close()
    except Exception:
      pass
    http = None
  gc.collect()
  pool = adafruit_connection_manager.get_radio_socketpool(esp)
  ssl_context = adafruit_connection_manager.get_radio_ssl_context(esp)
  http = requests.Session(pool, ssl_context)


def connect_wifi():
  gc.collect()
  if not esp.is_connected:
    print("Connecting to Wi-Fi...")
    track_label.text = "Connecting Wi-Fi..."
    esp.connect_AP(WIFI_SSID, WIFI_PASSWORD)
    print("Connected to Wi-Fi.")
  if http is None:
    reset_http()


def url_decode(val):
  if not val:
    return ""
  return (
      val.replace("%20", " ")
      .replace("%28", "(")
      .replace("%29", ")")
      .replace("%2C", ",")
      .replace("%26", "&")
      .replace("%27", "'")
      .replace("%21", "!")
  )


def send_post_command(endpoint):
  resp = None
  start = time.monotonic()
  try:
    gc.collect()
    connect_wifi()
    print(f"Sending command: {endpoint}")
    resp = http.post(
        f"{SERVER_BASE_URL}{endpoint}", timeout=REQUEST_TIMEOUT
    )
    elapsed = time.monotonic() - start
    print(f"Response ({resp.status_code}) in {elapsed:.1f}s: {resp.text}")
    return resp.status_code
  except Exception as e:
    elapsed = time.monotonic() - start
    print(f"Command error after {elapsed:.1f}s: {e}")
    reset_http()
    return None
  finally:
    if resp is not None:
      try:
        resp.close()
      except Exception:
        pass
    gc.collect()


current_song_id = None


def refresh_now_playing(force=False):
  global current_song_id, art_group
  response = None
  image_stream = None
  bitmap = None
  palette = None

  gc.collect()
  start = time.monotonic()

  try:
    connect_wifi()
    print("Fetching /get-art...")
    response = http.get(ART_URL, timeout=REQUEST_TIMEOUT)
    elapsed = time.monotonic() - start

    if response.status_code == 200:
      song_id = (
          response.headers.get("X-Song-ID")
          or response.headers.get("x-song-id")
          or "unknown"
      )

      if force or song_id != current_song_id:
        current_song_id = song_id

        content_size_kb = len(response.content) / 1024
        print(
            f"Download complete in {elapsed:.1f}s:"
            f" {content_size_kb:.2f} KB received"
        )

        raw_playlist = (
            response.headers.get("x-playlist")
            or response.headers.get("X-Playlist")
            or "Now Playing"
        )
        raw_track = (
            response.headers.get("x-track")
            or response.headers.get("X-Track")
            or "Unknown Track"
        )
        raw_artist = (
            response.headers.get("x-artist")
            or response.headers.get("X-Artist")
            or "Unknown Artist"
        )
        raw_album = (
            response.headers.get("x-album")
            or response.headers.get("X-Album")
            or "Unknown Album"
        )

        playlist_name = url_decode(raw_playlist)
        track = url_decode(raw_track)
        artist = url_decode(raw_artist)
        album = url_decode(raw_album)

        print(f"Updating screen: {track} - {artist}")

        image_stream = io.BytesIO(response.content)
        response.close()
        response = None
        gc.collect()

        bitmap, palette = adafruit_imageload.load(image_stream)
        image_stream = None
        gc.collect()

        if art_group is not None and art_group in splash:
          splash.remove(art_group)
          art_group = None
          gc.collect()

        try:
          SCALE_FACTOR = 3
          scaled_height = bitmap.height * SCALE_FACTOR
          y_offset = max(0, (display.height - scaled_height) // 2)
          x_offset = 5

          art_group = displayio.Group(
              scale=SCALE_FACTOR, x=x_offset, y=y_offset
          )
          art_tile_grid = displayio.TileGrid(bitmap, pixel_shader=palette)
          art_group.append(art_tile_grid)
          splash.append(art_group)
        except Exception as img_err:
          print("Error rendering album graphic:", img_err)

        playlist_label.text = playlist_name[:20]
        track_label.text = track[:20]
        artist_label.text = f"By: {artist[:16]}"
        album_label.text = f"{album[:20]}"

        display.refresh()
        while display.busy:
          time.sleep(0.05)
        print("Screen updated successfully!")
      else:
        response.close()
        response = None
        print(f"Song unchanged ({elapsed:.1f}s). Skipping refresh.")
    elif response.status_code == 404:
      print("No music currently playing.")
      response.close()
      response = None
    else:
      print(f"Server returned status code: {response.status_code}")
      response.close()
      response = None

  except Exception as e:
    elapsed = time.monotonic() - start
    print(f"Polling error after {elapsed:.1f}s: {e}")
    reset_http()
  finally:
    if response is not None:
      try:
        response.close()
      except Exception:
        pass
    image_stream = None
    bitmap = None
    palette = None
    gc.collect()


connect_wifi()
track_label.text = "Waiting for Music..."
refresh_now_playing(force=True)

last_poll_time = time.monotonic()
last_press_time = 0.0

while True:
  now = time.monotonic()

  if now - last_press_time >= DEBOUNCE_DELAY:
    triggered_endpoint = None
    if not prev_btn.value:
      triggered_endpoint = "/previous"
    elif not play_btn.value:
      triggered_endpoint = "/play-pause"
    elif not skip_btn.value:
      triggered_endpoint = "/next"

    if triggered_endpoint:
      last_press_time = now
      status = send_post_command(triggered_endpoint)

      if triggered_endpoint in ("/previous", "/next"):
        if status == 200:
          time.sleep(0.6)
        current_song_id = None
        refresh_now_playing(force=True)
        last_poll_time = time.monotonic()

  if time.monotonic() - last_poll_time >= POLL_INTERVAL:
    refresh_now_playing(force=False)
    last_poll_time = time.monotonic()

  time.sleep(0.05)
