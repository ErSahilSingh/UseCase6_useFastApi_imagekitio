import os
from imagekitio import ImageKit
from fastapi import status

from app.core.config import settings
from app.core.exceptions import AppException


class ImageKitService:
    def __init__(self):
        try:
            self.client = ImageKit(
                public_key=settings.IMAGEKIT_PUBLIC_KEY,
                private_key=settings.IMAGEKIT_PRIVATE_KEY,
                url_endpoint=settings.IMAGEKIT_URL
            )
        except Exception as e:
            raise AppException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to initialize ImageKit client: {str(e)}"
            )

    def upload_file(self, file_path: str, file_name: str):
        """Upload a file from a local path to ImageKit."""
        try:
            upload_result = self.client.upload(
                file=file_path,
                file_name=file_name
            )
            return upload_result
        except Exception as e:
            raise AppException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail=f"Failed to upload file to ImageKit: {str(e)}"
            )

# Create a singleton instance to be used across the app
imagekit_service = ImageKitService()
