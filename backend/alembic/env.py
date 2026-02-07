import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context
# this is the Alembic Config object, which provides
from app.db.base import Base
from app.models.user import User

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Load environment variables from the backend .env explicitly so Alembic picks
# up the same DATABASE_URL used by the application during normal startup.
from dotenv import load_dotenv
project_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
env_path = os.path.join(project_dir, ".env")
load_dotenv(env_path)

try:
    from app.core.config import settings
except Exception:
    settings = None

# Prefer the application's DATABASE_URL when present; otherwise fall back to a
# local SQLite file for development so `alembic revision --autogenerate` can run
# without a real database connection.
app_db_url = getattr(settings, "DATABASE_URL", None) if settings else None
ini_url = config.get_main_option("sqlalchemy.url")

invalid_placeholder = False
if app_db_url is None:
    # check if ini still has the generic placeholder
    if ini_url is None or ini_url.startswith("driver://") or "host" in (ini_url or ""):
        invalid_placeholder = True

if app_db_url and "host" in app_db_url:
    # common accidental placeholder like postgresql://user:pass@host/db
    invalid_placeholder = True

if app_db_url and not invalid_placeholder:
    config.set_main_option("sqlalchemy.url", app_db_url)
elif not invalid_placeholder and ini_url and not ini_url.startswith("driver://"):
    # use the ini value if it's a real URL
    config.set_main_option("sqlalchemy.url", ini_url)
else:
    # Fallback to a local sqlite file for development convenience.
    fallback = f"sqlite:///{os.path.join(project_dir, 'dev.db')}"
    print(
        "[alembic/env] WARNING: No valid DATABASE_URL found; falling back to",
        fallback,
    )
    config.set_main_option("sqlalchemy.url", fallback)




# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
# from myapp import mymodel
# target_metadata = mymodel.Base.metadata
target_metadata = Base.metadata

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
# ... etc.


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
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
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
