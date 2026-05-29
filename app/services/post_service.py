from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import status

from app.models.post import Post
from app.core.exceptions import AppException


class PostService:
    @staticmethod
    async def create_post(
        session: AsyncSession, 
        caption: str, 
        url: str, 
        file_name: str, 
        file_type: str
    ) -> Post:
        """Create a new post in the database."""
        try:
            post = Post(
                caption=caption,
                url=url,
                file_name=file_name,
                file_type=file_type
            )
            session.add(post)
            await session.commit()
            await session.refresh(post)
            return post
        except Exception as e:
            await session.rollback()
            raise AppException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Database error while saving post: {str(e)}"
            )

    @staticmethod
    async def get_feed(session: AsyncSession, limit: int | None = None) -> list[Post]:
        """Fetch all posts ordered by creation time descending."""
        try:
            query = select(Post).order_by(Post.created_at.desc())
            if limit:
                query = query.limit(limit)
                
            result = await session.execute(query)
            return list(result.scalars().all())
        except Exception as e:
            raise AppException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Database error while fetching feed: {str(e)}"
            )
