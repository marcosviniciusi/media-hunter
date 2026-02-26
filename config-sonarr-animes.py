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
