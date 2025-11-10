from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

class PostgreSQL:
    def __init__(self):
        self.database_url = "postgresql+asyncpg://root:root@db:5432/yt_board"
        self.engine = create_async_engine(
            url=self.database_url
        )
        self.session_factory = async_sessionmaker(
            bind=self.engine, class_=AsyncSession, expire_on_commit=False
        )

    async def get_session(self):
        """Get a new database session."""
        return self.session_factory()