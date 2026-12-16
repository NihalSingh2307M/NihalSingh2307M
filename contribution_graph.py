import json
import os
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

API_URL = "https://api.github.com/graphql"
QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
  }
}
"""

WIDTH, HEIGHT = 900, 300
LEFT, RIGHT, TOP, BOTTOM = 50, 20, 60, 40
GRID_STEPS = 4


def fetch_days(login, token, days):
    end = datetime.now(timezone.utc)
    start = end - timedelta(days=days - 1)
    variables = {"login": login, "from": start.isoformat(), "to": end.isoformat()}
    request = urllib.request.Request(
        API_URL,
        data=json.dumps({"query": QUERY, "variables": variables}).encode(),
        headers={"Authorization": f"Bearer {token}"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)

    # GraphQL reports failures inside a 200 response, so fail here
    # rather than overwriting a good graph with an empty one.
    if payload.get("errors") or not payload.get("data", {}).get("user"):
        raise RuntimeError(f"GitHub API error: {payload.get('errors', 'user not found')}")

    weeks = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [(d["date"], d["contributionCount"]) for w in weeks for d in w["contributionDays"]][-days:]


def render_svg(series):
    if len(series) < 2:
        raise ValueError("At least two days of data are required")

    plot_w, plot_h = WIDTH - LEFT - RIGHT, HEIGHT - TOP - BOTTOM
    # Rounded up to a multiple of the grid steps so axis labels stay whole numbers.
    peak = max(count for _, count in series)
    ceiling = max(GRID_STEPS, -(-peak // GRID_STEPS) * GRID_STEPS)
    base = TOP + plot_h

    points = [
        (LEFT + i * plot_w / (len(series) - 1), base - count * plot_h / ceiling)
        for i, (_, count) in enumerate(series)
    ]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    total = sum(count for _, count in series)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" '
        f'role="img" aria-label="{total} contributions in the last {len(series)} days" '
        'font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="12">',
        f'<rect width="{WIDTH}" height="{HEIGHT}" rx="6" fill="#1a1b27"/>',
        f'<text x="{LEFT}" y="34" font-size="18" font-weight="600" fill="#70a5fd">Contribution Trend</text>',
        f'<text x="{WIDTH - RIGHT}" y="34" text-anchor="end" fill="#a9b1d6">'
        f"{total} in the last {len(series)} days</text>",
    ]

    for step in range(GRID_STEPS + 1):
        y = base - step * plot_h / GRID_STEPS
        parts.append(f'<line x1="{LEFT}" y1="{y:.1f}" x2="{WIDTH - RIGHT}" y2="{y:.1f}" stroke="#2f3349"/>')
        parts.append(
            f'<text x="{LEFT - 10}" y="{y + 4:.1f}" text-anchor="end" fill="#a9b1d6">'
            f"{ceiling * step // GRID_STEPS}</text>"
        )

    parts.append(
        f'<polygon points="{LEFT},{base} {line} {WIDTH - RIGHT},{base}" fill="#bf91f3" opacity="0.2"/>'
    )
    parts.append(f'<polyline points="{line}" fill="none" stroke="#bf91f3" stroke-width="2.5"/>')

    label_every = max(1, len(series) // 6)
    for i, ((date, _), (x, y)) in enumerate(zip(series, points)):
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="#38bdae"/>')
        if i % label_every == 0:
            label = datetime.strptime(date, "%Y-%m-%d").strftime("%d %b")
            parts.append(f'<text x="{x:.1f}" y="{HEIGHT - 16}" text-anchor="middle" fill="#a9b1d6">{label}</text>')

    parts.append("</svg>")
    return "\n".join(parts)


def main():
    try:
        login = os.environ["GITHUB_USER"]
        token = os.environ["GITHUB_TOKEN"]
    except KeyError as missing:
        sys.exit(f"Missing environment variable: {missing}")

    days = int(os.getenv("GRAPH_DAYS", "30"))
    output = Path(os.getenv("OUTPUT_PATH", "assets/contribution-trend.svg"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render_svg(fetch_days(login, token, days)), encoding="utf-8")


if __name__ == "__main__":
    main()
