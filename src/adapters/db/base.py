from __future__ import annotations

import os
from peewee import PostgresqlDatabase
from api.settings import settings

# Força UTF-8
os.environ["PGCLIENTENCODING"] = "UTF8"

database = PostgresqlDatabase(
    settings.db_name,
    user=settings.db_user,
    password=settings.db_password,
    host="127.0.0.1",
    port=settings.db_port,
)