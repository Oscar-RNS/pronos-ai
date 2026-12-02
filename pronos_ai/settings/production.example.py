# settings/production.example.py
# Optional: copy this file to production.py only if you need a dedicated
# production settings module. Every value is read from the project root .env
# file through base.py, so no secrets belong in this file.

from .base import *  # noqa: F401,F403
