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
