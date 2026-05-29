import os
import shutil
import tempfile
from fastapi import APIRouter, Depends, File, UploadFile, Form, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db
from app.schemas.post import PostResponse, FeedResponse
from app.services.post_service import PostService
from app.services.imagekit_service import imagekit_service

router = APIRouter()


@router.post("/upload", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
async def upload_file(
    file: UploadFile = File(...),
    caption: str = Form(""),
    session: AsyncSession = Depends(get_db)
):
    """
    Upload an image or video file to ImageKit and save metadata in the database.
    """
    temp_file_path = None
    try:
        # 1. Save file temporarily
        _, ext = os.path.splitext(file.filename)
        with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as temp_file:
            temp_file_path = temp_file.name
            shutil.copyfileobj(file.file, temp_file)

        # 2. Upload to CDN (ImageKit)
        upload_result = imagekit_service.upload_file(
            file_path=temp_file_path,
            file_name=file.filename
        )

        # 3. Save post metadata to database
        post = await PostService.create_post(
            session=session,
            caption=caption,
            url=upload_result.url,
            file_name=file.filename,
            file_type=file.content_type
        )
        
        return post
        
    finally:
        # Cleanup temporary file
        if temp_file_path and os.path.exists(temp_file_path):
            os.remove(temp_file_path)


@router.get("/feed", response_model=FeedResponse)
async def get_all_posts(
    limit: int | None = 100,
    session: AsyncSession = Depends(get_db)
):
    """
    Retrieve a paginated feed of all uploaded posts.
    """
    posts = await PostService.get_feed(session=session, limit=limit)
    return {"posts": posts}
