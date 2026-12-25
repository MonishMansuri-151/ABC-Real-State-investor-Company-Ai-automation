# alembic/env.py
"""
Alembic environment config.
- Base.metadata se tables detect karta hai
- settings.DATABASE_URL se connection banata hai (hardcode nahi)
"""

from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context

# --- Project imports ---
from app.core.database import Base
from app.models import *  # noqa: F401,F403 — sab models register
from app.core.config import settings

# Alembic config object
config = context.config

# Logging setup (alembic.ini se)
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# URL inject karo — .env se
# config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)
config.set_main_option(
    "sqlalchemy.url",
    settings.DATABASE_URL.replace("%", "%%")
)

# Target metadata — autogenerate isse compare karta hai
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Offline mode — SQL script generate karta hai, DB connect nahi."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Online mode — actual DB connect karke migration chalata hai."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()