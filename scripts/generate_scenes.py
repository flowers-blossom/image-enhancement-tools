#!/usr/bin/env python3
"""Generate scene images 2–6 via APIMODELS nano-banana-3."""

from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API_KEY = os.environ.get("API_MODELS_API_KEY")
ENDPOINT = "https://api.apimodels.app/v1/images/generations"
OUT_DIR = Path(__file__).resolve().parents[1] / "data"

SCENES = [
    {
        "id": 2,
        "slug": "screenshots",
        "aspect_ratio": "16:9",
        "prompt": (
            "Create a realistic photo of a laptop screen showing a modern SaaS analytics "
            "dashboard with charts, a left sidebar, and UI cards. The image should look like "
            "it was captured with a phone camera from a slight angle: soft text edges, mild "
            "screen glare, slightly washed colors, and a digital capture feel rather than a "
            "perfect native screenshot. Purpose: a typical screen capture that will benefit "
            "from clarity enhancement."
        ),
    },
    {
        "id": 3,
        "slug": "digital-graphics",
        "aspect_ratio": "1:1",
        "prompt": (
            "Create a colorful digital marketing graphic with bold geometric shapes, neon "
            "gradients, and abstract layout suitable for a creative campaign asset. Flat "
            "design with vibrant colors that feel a bit muddy and soft at the edges, as if "
            "the file was resized and lightly compressed. Purpose: a digital graphic asset "
            "whose details and color pop can be improved by enhancement."
        ),
    },
    {
        "id": 4,
        "slug": "illustrations",
        "aspect_ratio": "4:3",
        "prompt": (
            "Create a digital illustration of a cozy hillside landscape with green hills, a "
            "small cottage, a bright sun, and soft clouds in a framed artwork style. "
            "Painterly brush texture, storybook illustration look, slightly soft and "
            "low-resolution feel with muted colors and gentle blur on fine details. Purpose: "
            "an illustration whose visual quality can be upgraded by an enhancement tool."
        ),
    },
    {
        "id": 5,
        "slug": "social-media",
        "aspect_ratio": "4:5",
        "prompt": (
            "Create a casual Instagram-style lifestyle photo of an iced coffee and a pastry "
            "on a wooden cafe table near a bright window. Natural daylight, phone-camera "
            "aesthetic, slight softness, warm but flat tones, mild noise in the shadows. "
            "Vertical social feed composition. Purpose: a social media image prepared for "
            "before-and-after enhancement comparison."
        ),
    },
    {
        "id": 6,
        "slug": "portraits-photos",
        "aspect_ratio": "3:4",
        "prompt": (
            "Create an everyday outdoor portrait of a young adult smiling in soft afternoon "
            "light, photographed with a phone camera and shallow depth of field. Natural skin "
            "texture, ordinary snapshot quality with slight softness on facial details and "
            "mild noise in the shadows. Not studio retouched. Purpose: a realistic everyday "
            "portrait that can show clear improvement after enhancement."
        ),
    },
]


def api_request(method: str, url: str, payload: dict | None = None) -> dict:
    data = None
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "User-Agent": "image-enhancement-tools/1.0",
    }
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code}: {body}") from e


def create_task(scene: dict) -> str:
    body = api_request(
        "POST",
        ENDPOINT,
        {
            "model": "nano-banana-3",
            "prompt": scene["prompt"],
            "aspect_ratio": scene["aspect_ratio"],
            "resolution": "1K",
            "output_format": "png",
            "thinking_level": "medium",
        },
    )
    if body.get("code") != 200:
        raise RuntimeError(f"create failed for {scene['slug']}: {body}")
    task_id = body["data"]["taskId"]
    print(f"[{scene['id']}] {scene['slug']} task={task_id}", flush=True)
    return task_id


def poll_task(task_id: str, slug: str, timeout_s: int = 360) -> str:
    deadline = time.time() + timeout_s
    query = urllib.parse.urlencode({"task_id": task_id})
    url = f"{ENDPOINT}?{query}"
    while time.time() < deadline:
        body = api_request("GET", url)
        data = body["data"]
        state = data.get("state")
        if state == "completed":
            urls = data.get("resultUrls") or []
            if not urls:
                raise RuntimeError(f"completed but no resultUrls for {slug}: {data}")
            return urls[0]
        if state == "failed":
            raise RuntimeError(
                f"generation failed for {slug}: {data.get('failMsg') or data}"
            )
        print(f"  {slug}: {state}...", flush=True)
        time.sleep(3)
    raise TimeoutError(f"timeout waiting for {slug} ({task_id})")


def download(url: str, dest: Path) -> None:
    req = urllib.request.Request(
        url, headers={"User-Agent": "image-enhancement-tools/1.0"}
    )
    with urllib.request.urlopen(req, timeout=120) as resp, dest.open("wb") as f:
        f.write(resp.read())


def main() -> int:
    if not API_KEY:
        print("Missing API_MODELS_API_KEY", file=sys.stderr)
        return 1

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    results: list[tuple[str, Path]] = []

    tasks: list[tuple[dict, str]] = []
    for scene in SCENES:
        task_id = create_task(scene)
        tasks.append((scene, task_id))

    for scene, task_id in tasks:
        url = poll_task(task_id, scene["slug"])
        dest = OUT_DIR / f"{scene['id']:02d}-{scene['slug']}.png"
        download(url, dest)
        print(f"  saved {dest} ({dest.stat().st_size} bytes)", flush=True)
        results.append((scene["slug"], dest))

    print("\nDone:")
    for slug, path in results:
        print(f"  - {slug}: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
