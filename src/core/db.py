from collections.abc import Generator
from contextlib import asynccontextmanager

from sqlmodel import Session, create_engine, select
from supabase import create_client

from .config import settings
from ..models.user import User

# make sure all SQLModel models are imported (src.models) before initializing DB
# otherwise, SQLModel might fail to initialize relationships properly
# for more details: https://github.com/fastapi/full-stack-fastapi-template/issues/28

# Synchronous engine for existing code
engine = create_engine(str(settings.SQLALCHEMY_DATABASE_URI))

# For now, use synchronous session in async context
# TODO: Migrate to proper async engine when psycopg3 async is properly configured


def get_db() -> Generator[Session, None]:
    with Session(engine) as session:
        yield session


@asynccontextmanager
async def get_db_session():
    """Get database session for async services (currently synchronous session in async context)."""
    session = Session(engine)
    try:
        yield session
    finally:
        session.close()


def init_db(session: Session) -> None:
    # Tables should be created with Alembic migrations
    # But if you don't want to use migrations, create
    # the tables un-commenting the next lines
    # from sqlmodel import SQLModel
    # # This works because the models are already imported and registered from src.models
    # SQLModel.metadata.create_all(engine)

    # Superuser creation is template-specific; remove for standard use
    pass