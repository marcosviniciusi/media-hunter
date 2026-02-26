# Media Hunter

Automated missing/upgrade searcher for **Sonarr** and **Radarr**. A lightweight, stateful replacement for [Huntarr](https://github.com/plexguide/Huntarr) written in Python.

Designed to work alongside TraSH Guides custom format scoring — prioritizes searches based on `customFormatScore` vs `cutoffFormatScore` rather than quality tiers alone.

---

## Features

- **Batch processing** — configurable number of missing and upgrade searches per run
- **Smart prioritization** — items with fewer total searches come first, using `search_count_total` to prevent starvation across types
- **Cooldown awareness** — skips recently added items and recently finished seasons (Sonarr/Radarr already handle these automatically)
- **Season pack logic** — for Sonarr, only searches seasons where all monitored episodes have aired and the cooldown has passed
- **Queue limit** — skips run if download queue exceeds a configurable threshold
- **Multiple instances** — run separate instances for different Sonarr/Radarr setups via environment variable
- **SQLite state** — persists search history across runs with separate counters for missing and upgrade searches
- **TraSH Guides compatible** — uses `cutoffFormatScore` from quality profiles for upgrade decisions

---

## Requirements

- Python 3.10+
- `requests` library

```bash
pip install requests
```

---

## File Structure

```
/usr/local/bin/
├── sonarr-hunter.py              # Sonarr search logic
├── radarr-hunter.py              # Radarr search logic
├── sonarr-series-hunter          # Wrapper — Sonarr series instance
├── sonarr-animes-hunter          # Wrapper — Sonarr animes instance
├── radarr-movies-hunter          # Wrapper — Radarr movies instance
└── radarr-animes-hunter          # Wrapper — Radarr animes instance

/etc/sonarr-series-hunter/
└── config.py

/etc/sonarr-animes-hunter/
└── config.py

/etc/radarr-movies-hunter/
└── config.py

/etc/radarr-animes-hunter/
└── config.py

/var/lib/sonarr-series-hunter/
└── database.db

/var/lib/sonarr-animes-hunter/
└── database.db

/var/lib/radarr-movies-hunter/
└── database.db

/var/lib/radarr-animes-hunter/
└── database.db
```

---

## Installation

```bash
# Copy scripts
cp sonarr-hunter.py /usr/local/bin/sonarr-hunter.py
cp radarr-hunter.py /usr/local/bin/radarr-hunter.py

# Copy wrappers
cp sonarr-series-hunter /usr/local/bin/sonarr-series-hunter
cp sonarr-animes-hunter /usr/local/bin/sonarr-animes-hunter
cp radarr-movies-hunter /usr/local/bin/radarr-movies-hunter
cp radarr-animes-hunter /usr/local/bin/radarr-animes-hunter
chmod +x /usr/local/bin/sonarr-series-hunter
chmod +x /usr/local/bin/sonarr-animes-hunter
chmod +x /usr/local/bin/radarr-movies-hunter
chmod +x /usr/local/bin/radarr-animes-hunter

# Create config directories
mkdir -p /etc/sonarr-series-hunter
mkdir -p /etc/sonarr-animes-hunter
mkdir -p /etc/radarr-movies-hunter
mkdir -p /etc/radarr-animes-hunter

# Create DB directories
mkdir -p /var/lib/sonarr-series-hunter
mkdir -p /var/lib/sonarr-animes-hunter
mkdir -p /var/lib/radarr-movies-hunter
mkdir -p /var/lib/radarr-animes-hunter

# Copy configs
cp config-sonarr-series.py  /etc/sonarr-series-hunter/config.py
cp config-sonarr-animes.py  /etc/sonarr-animes-hunter/config.py
cp config-radarr-movies.py  /etc/radarr-movies-hunter/config.py
cp config-radarr-animes.py  /etc/radarr-animes-hunter/config.py
```

Edit each `config.py` with your instance URL and API key before running.

---

## Wrappers

Each wrapper is a small bash script that sets the config path and calls the main Python script.

### sonarr-series-hunter
```bash
#!/usr/bin/env bash
SONARR_HUNTER_CONFIG=/etc/sonarr-series-hunter exec /usr/local/bin/sonarr-hunter.py "$@"
```

### sonarr-animes-hunter
```bash
#!/usr/bin/env bash
SONARR_HUNTER_CONFIG=/etc/sonarr-animes-hunter exec /usr/local/bin/sonarr-hunter.py "$@"
```

### radarr-movies-hunter
```bash
#!/usr/bin/env bash
RADARR_HUNTER_CONFIG=/etc/radarr-movies-hunter exec /usr/local/bin/radarr-hunter.py "$@"
```

### radarr-animes-hunter
```bash
#!/usr/bin/env bash
RADARR_HUNTER_CONFIG=/etc/radarr-animes-hunter exec /usr/local/bin/radarr-hunter.py "$@"
```

---

## Configuration

### `/etc/sonarr-series-hunter/config.py`

```python
# ─── Sonarr Connection ────────────────────────────────────────────────────────
SONARR_URL        = "https://sonarr.example.com"
SONARR_API_KEY    = "your_api_key_here"
SONARR_VERIFY_SSL = True

# ─── Behaviour ────────────────────────────────────────────────────────────────
SEARCH_INTERVAL_MINUTES  = 60    # Minimum minutes between runs
MAX_QUEUE_SIZE           = 20    # Skip run if queue >= this (0 = disabled)
SEARCH_BATCH_MISSING     = 5     # Series with missing episodes per run
SEARCH_BATCH_UPGRADE     = 2     # Series needing score upgrade per run
NEW_SERIES_COOLDOWN_DAYS = 14    # Skip recently added series / finished seasons

# ─── Database ─────────────────────────────────────────────────────────────────
DB_PATH = "/var/lib/sonarr-series-hunter/database.db"

# ─── Logging ──────────────────────────────────────────────────────────────────
LOG_LEVEL = "INFO"
```

### `/etc/sonarr-animes-hunter/config.py`

```python
# ─── Sonarr Connection ────────────────────────────────────────────────────────
SONARR_URL        = "https://sonarr-animes.example.com"
SONARR_API_KEY    = "your_api_key_here"
SONARR_VERIFY_SSL = True

# ─── Behaviour ────────────────────────────────────────────────────────────────
SEARCH_INTERVAL_MINUTES  = 60    # Minimum minutes between runs
MAX_QUEUE_SIZE           = 20    # Skip run if queue >= this (0 = disabled)
SEARCH_BATCH_MISSING     = 5     # Series with missing episodes per run
SEARCH_BATCH_UPGRADE     = 2     # Series needing score upgrade per run
NEW_SERIES_COOLDOWN_DAYS = 14    # Skip recently added series / finished seasons

# ─── Database ─────────────────────────────────────────────────────────────────
DB_PATH = "/var/lib/sonarr-animes-hunter/database.db"

# ─── Logging ──────────────────────────────────────────────────────────────────
LOG_LEVEL = "INFO"
```

### `/etc/radarr-movies-hunter/config.py`

```python
# ─── Radarr Connection ────────────────────────────────────────────────────────
RADARR_URL        = "https://radarr.example.com"
RADARR_API_KEY    = "your_api_key_here"
RADARR_VERIFY_SSL = True

# ─── Behaviour ────────────────────────────────────────────────────────────────
SEARCH_INTERVAL_MINUTES = 60     # Minimum minutes between runs
MAX_QUEUE_SIZE          = 30     # Skip run if queue >= this (0 = disabled)
SEARCH_BATCH_MISSING    = 20     # Movies with no file per run
SEARCH_BATCH_UPGRADE    = 10     # Movies below cutoff score per run
NEW_MOVIE_COOLDOWN_DAYS = 14     # Skip recently added/released movies

# ─── Database ─────────────────────────────────────────────────────────────────
DB_PATH = "/var/lib/radarr-movies-hunter/database.db"

# ─── Logging ──────────────────────────────────────────────────────────────────
LOG_LEVEL = "INFO"
```

### `/etc/radarr-animes-hunter/config.py`

```python
# ─── Radarr Connection ────────────────────────────────────────────────────────
RADARR_URL        = "https://radarr-animes.example.com"
RADARR_API_KEY    = "your_api_key_here"
RADARR_VERIFY_SSL = True

# ─── Behaviour ────────────────────────────────────────────────────────────────
SEARCH_INTERVAL_MINUTES = 60     # Minimum minutes between runs
MAX_QUEUE_SIZE          = 15     # Skip run if queue >= this (0 = disabled)
SEARCH_BATCH_MISSING    = 10     # Movies with no file per run
SEARCH_BATCH_UPGRADE    = 5      # Movies below cutoff score per run
NEW_MOVIE_COOLDOWN_DAYS = 14     # Skip recently added/released movies

# ─── Database ─────────────────────────────────────────────────────────────────
DB_PATH = "/var/lib/radarr-animes-hunter/database.db"

# ─── Logging ──────────────────────────────────────────────────────────────────
LOG_LEVEL = "INFO"
```

---

## Crontab

```cron
0 * * * * /usr/local/bin/sonarr-series-hunter
0 * * * * /usr/local/bin/sonarr-animes-hunter
0 * * * * /usr/local/bin/radarr-movies-hunter
0 * * * * /usr/local/bin/radarr-animes-hunter
```

---

## How It Works

### Priority

Both scripts prioritize using `search_count_total` — the combined count of missing and upgrade searches across all runs. This prevents a movie/series that was recently downloaded (high missing count) from jumping to the top of the upgrade queue.

Within the same total count, older items (by release date or added date) come first.

### Sonarr — Season logic

A season is only searched when **all** of the following are true:
- Has at least one monitored episode
- All monitored episodes have already aired (no future episodes — ensures season pack exists)
- The last episode aired more than `NEW_SERIES_COOLDOWN_DAYS` ago (Sonarr already searched automatically during this window)

### Radarr — Release logic

A movie is only searched when:
- `digitalRelease` or `physicalRelease` date is in the past (or no date set)
- Added more than `NEW_MOVIE_COOLDOWN_DAYS` ago (or released more than that ago)

### Upgrade detection

Both scripts compare `customFormatScore` of the current file against `cutoffFormatScore` from the quality profile. Compatible with TraSH Guides scoring setups where upgrade decisions are driven by custom format scores rather than quality tiers.

### Batch weight

Missing searches are weighted higher than upgrades by configuring a larger `SEARCH_BATCH_MISSING` relative to `SEARCH_BATCH_UPGRADE`. Recommended ratio is 2:1.

### State database

SQLite database per instance with the following key columns:

| Column | Description |
|--------|-------------|
| `search_count_missing` | Times a missing file search was dispatched |
| `search_count_upgrade` | Times an upgrade search was dispatched |
| `search_count_total` | Combined total — used for priority ordering |
| `status` | `pending` / `searching_missing` / `searching_upgrade` / `searching_both` / `completed` / `skipped` |
| `last_searched` | Timestamp of last search dispatch |

---

## Log Example

```
============================================================
Sonarr Hunter starting
Sync complete — total=502, new=0
Currently downloading: 8 series.
--- Batch [MISSING] size=5 ---
[missing][1/5] [Breaking Bad] seasons=[2] | total=0
  S02 dispatched (commandId=12345)
  → searching_missing [1/5]
[missing][2/5] [The Wire] seasons=[1, 3] | total=1
  S01 dispatched (commandId=12346)
  S03 dispatched (commandId=12347)
  → searching_missing [2/5]
Batch [MISSING] complete. 2 searched.
--- Batch [UPGRADE] size=2 ---
[upgrade][1/2] [Chernobyl] seasons=[1] | total=2
  S01 dispatched (commandId=12348)
  → searching_upgrade [1/2]
Batch [UPGRADE] complete. 1 searched.
Run complete.
```

---

## Differences from Huntarr

| Feature | Huntarr | *arr Hunter |
|---------|---------|-------------|
| State persistence | In-memory | SQLite per instance |
| Search prioritization | Sequential | By total search count + age |
| Custom format scoring | Basic | Full `cutoffFormatScore` support |
| Season pack awareness | No | Yes — waits for complete seasons |
| Cooldown for recent items | No | Yes — configurable days |
| Multiple instances | Via separate installs | Via environment variable + wrapper |
| Queue size limit | No | Yes — per instance |

---

## License

MIT
