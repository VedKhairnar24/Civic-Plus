from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """
    Base class for all SQLAlchemy database models.
    """
    pass


# Import models here as they are created.
# These imports allow Alembic to discover their tables.
