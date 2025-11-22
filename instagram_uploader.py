"""
Instagram Graph API Uploader - Official & Safe Method

This is the ONLY uploader in this refactored codebase.
Uses Instagram's official Graph API for Business/Creator accounts.

Requirements:
- Instagram Business or Creator account
- Facebook Page linked to Instagram
- Facebook App with Instagram Graph API access
- AWS S3 bucket for video hosting

Setup: See SETUP_GUIDE.md
"""

import os
import time
import logging
import requests
import boto3
from typing import Optional, Dict, Any
from dotenv import load_dotenv
from botocore.exceptions import ClientError

load_dotenv()
logger = logging.getLogger(__name__)


class InstagramUploader:
    """
    Official Instagram Graph API uploader.
    
    This class handles:
    1. Video upload to AWS S3
    2. Creating media container on Instagram
    3. Publishing the reel
    4. Checking upload status
    """
    
    def __init__(self):
        # Instagram Graph API credentials
        self.access_token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
        self.account_id = os.getenv("INSTAGRAM_ACCOUNT_ID")
        self.api_version = "v18.0"
        
        # AWS S3 credentials
        self.aws_access_key = os.getenv("AWS_ACCESS_KEY_ID")
        self.aws_secret_key = os.getenv("AWS_SECRET_ACCESS_KEY")
        self.s3_bucket = os.getenv("AWS_S3_BUCKET_NAME")
        self.s3_region = os.getenv("AWS_S3_REGION", "us-east-1")
        
        # Validate credentials
        self._validate_credentials()
        
        # Initialize S3 client
        self.s3_client = boto3.client(
            's3',
            aws_access_key_id=self.aws_access_key,
            aws_secret_access_key=self.aws_secret_key,
            region_name=self.s3_region
        )
        
        logger.info("✅ Instagram Graph API Uploader initialized")
    
    def _validate_credentials(self) -> None:
        """Validate that all required credentials are present."""
        missing = []
        
        if not self.access_token or self.access_token == "your_page_access_token_here":
            missing.append("INSTAGRAM_ACCESS_TOKEN")
        if not self.account_id or self.account_id == "your_instagram_business_account_id_here":
            missing.append("INSTAGRAM_ACCOUNT_ID")
        if not self.aws_access_key or self.aws_access_key == "your_aws_access_key_here":
            missing.append("AWS_ACCESS_KEY_ID")
        if not self.aws_secret_key or self.aws_secret_key == "your_aws_secret_key_here":
            missing.append("AWS_SECRET_ACCESS_KEY")
        if not self.s3_bucket or self.s3_bucket == "your-instagram-videos-bucket":
            missing.append("AWS_S3_BUCKET_NAME")
        
        if missing:
            raise ValueError(
                f"Missing required environment variables: {', '.join(missing)}\n"
                f"Please configure them in your .env file.\n"
                f"See SETUP_GUIDE.md for instructions."
            )
    
    def verify_connection(self) -> bool:
        """
        Verify connection to Instagram account.
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            url = f"https://graph.facebook.com/{self.api_version}/{self.account_id}"
            params = {
                "fields": "username,followers_count,media_count",
                "access_token": self.access_token
            }
            
            response = requests.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            logger.info(f"✅ Connected to Instagram account: @{data.get('username')}")
            logger.info(f"   Followers: {data.get('followers_count', 'N/A')}")
            logger.info(f"   Posts: {data.get('media_count', 'N/A')}")
            
            return True
            
        except requests.exceptions.RequestException as e:
            logger.error(f"❌ Failed to connect to Instagram: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"   Response: {e.response.text}")
            return False
    
    def upload_to_s3(self, video_path: str) -> Optional[str]:
        """
        Upload video to AWS S3 and return public URL.
        
        Args:
            video_path: Local path to video file
            
        Returns:
            Public URL of uploaded video, or None if failed
        """
        try:
            file_name = os.path.basename(video_path)
            # Add timestamp to make filename unique
            unique_name = f"{int(time.time())}_{file_name}"
            
            logger.info(f"📤 Uploading video to S3: {unique_name}")
            
            # Upload with public-read ACL
            self.s3_client.upload_file(
                video_path,
                self.s3_bucket,
                unique_name,
                ExtraArgs={
                    'ACL': 'public-read',
                    'ContentType': 'video/mp4'
                }
            )
            
            # Construct public URL
            url = f"https://{self.s3_bucket}.s3.{self.s3_region}.amazonaws.com/{unique_name}"
            logger.info(f"✅ Video uploaded to S3: {url}")
            
            return url
            
        except ClientError as e:
            logger.error(f"❌ Failed to upload to S3: {e}")
            return None
    
    def create_media_container(self, video_url: str, caption: str) -> Optional[str]:
        """
        Create a media container for the reel.
        
        Args:
            video_url: Public URL where video is hosted
            caption: Caption for the reel
            
        Returns:
            Container ID if successful, None otherwise
        """
        try:
            url = f"https://graph.facebook.com/{self.api_version}/{self.account_id}/media"
            
            params = {
                "media_type": "REELS",
                "video_url": video_url,
                "caption": caption,
                "share_to_feed": True,  # Also share to main feed
                "access_token": self.access_token
            }
            
            logger.info("📦 Creating media container...")
            response = requests.post(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            container_id = data.get("id")
            
            logger.info(f"✅ Media container created: {container_id}")
            return container_id
            
        except requests.exceptions.RequestException as e:
            logger.error(f"❌ Failed to create media container: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"   Response: {e.response.text}")
            return None
    
    def check_container_status(self, container_id: str) -> Optional[str]:
        """
        Check the status of a media container.
        
        Args:
            container_id: ID of the container to check
            
        Returns:
            Status string: "FINISHED", "IN_PROGRESS", "ERROR", or None
        """
        try:
            url = f"https://graph.facebook.com/{self.api_version}/{container_id}"
            params = {
                "fields": "status_code",
                "access_token": self.access_token
            }
            
            response = requests.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            status = data.get("status_code")
            
            return status
            
        except requests.exceptions.RequestException as e:
            logger.error(f"❌ Failed to check container status: {e}")
            return None
    
    def publish_container(self, container_id: str) -> Optional[str]:
        """
        Publish a media container to Instagram.
        
        Args:
            container_id: ID of the container to publish
            
        Returns:
            Media ID of published post, or None if failed
        """
        try:
            url = f"https://graph.facebook.com/{self.api_version}/{self.account_id}/media_publish"
            
            params = {
                "creation_id": container_id,
                "access_token": self.access_token
            }
            
            logger.info("🚀 Publishing reel to Instagram...")
            response = requests.post(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            media_id = data.get("id")
            
            logger.info(f"✅ Reel published! Media ID: {media_id}")
            return media_id
            
        except requests.exceptions.RequestException as e:
            logger.error(f"❌ Failed to publish reel: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"   Response: {e.response.text}")
            return None
    
    def upload_reel(self, video_path: str, caption: str, max_wait_time: int = 300) -> bool:
        """
        Complete workflow to upload a reel to Instagram.
        
        Args:
            video_path: Local path to video file
            caption: Caption for the reel
            max_wait_time: Maximum time to wait for processing (seconds)
            
        Returns:
            True if successful, False otherwise
        """
        logger.info("=" * 60)
        logger.info("📤 STARTING INSTAGRAM REEL UPLOAD")
        logger.info("=" * 60)
        
        # Step 1: Upload to S3
        logger.info("\n[1/4] Uploading video to S3...")
        video_url = self.upload_to_s3(video_path)
        if not video_url:
            logger.error("❌ Upload failed at S3 stage")
            return False
        
        # Step 2: Create media container
        logger.info("\n[2/4] Creating media container on Instagram...")
        container_id = self.create_media_container(video_url, caption)
        if not container_id:
            logger.error("❌ Upload failed at container creation stage")
            return False
        
        # Step 3: Wait for processing
        logger.info("\n[3/4] Waiting for Instagram to process video...")
        start_time = time.time()
        
        while time.time() - start_time < max_wait_time:
            status = self.check_container_status(container_id)
            
            if status == "FINISHED":
                logger.info("✅ Video processing complete!")
                break
            elif status == "ERROR":
                logger.error("❌ Instagram reported an error processing the video")
                return False
            elif status == "IN_PROGRESS":
                logger.info(f"⏳ Processing... ({int(time.time() - start_time)}s elapsed)")
                time.sleep(10)  # Check every 10 seconds
            else:
                logger.warning(f"⚠️ Unknown status: {status}")
                time.sleep(10)
        else:
            logger.error(f"❌ Timeout: Video processing took longer than {max_wait_time}s")
            return False
        
        # Step 4: Publish
        logger.info("\n[4/4] Publishing reel...")
        media_id = self.publish_container(container_id)
        
        if media_id:
            logger.info("\n" + "=" * 60)
            logger.info("🎉 SUCCESS! REEL UPLOADED TO INSTAGRAM!")
            logger.info("=" * 60)
            logger.info(f"📱 Media ID: {media_id}")
            logger.info(f"🔗 Check your Instagram profile to see the reel!")
            return True
        else:
            logger.error("❌ Upload failed at publishing stage")
            return False
    
    def get_media_insights(self, media_id: str) -> Optional[Dict[str, Any]]:
        """
        Get insights/analytics for a published reel.
        
        Args:
            media_id: ID of the published media
            
        Returns:
            Dictionary with insights data, or None if failed
        """
        try:
            url = f"https://graph.facebook.com/{self.api_version}/{media_id}/insights"
            params = {
                "metric": "impressions,reach,saved,video_views,likes,comments,shares",
                "access_token": self.access_token
            }
            
            response = requests.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            logger.info(f"📊 Insights for media {media_id}:")
            
            insights = {}
            for item in data.get("data", []):
                metric = item.get("name")
                value = item.get("values", [{}])[0].get("value", 0)
                insights[metric] = value
                logger.info(f"   {metric}: {value}")
            
            return insights
            
        except requests.exceptions.RequestException as e:
            logger.error(f"❌ Failed to get insights: {e}")
            return None


def main():
    """Test the uploader."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    try:
        uploader = InstagramUploader()
        
        # Verify connection
        if uploader.verify_connection():
            logger.info("\n✅ Setup verified! Ready to upload reels.")
            logger.info("\nTo upload a reel, use:")
            logger.info('  uploader.upload_reel("path/to/video.mp4", "Your caption here")')
        else:
            logger.error("\n❌ Setup verification failed!")
            logger.error("Please check your credentials in .env file")
            logger.error("See SETUP_GUIDE.md for help")
            
    except ValueError as e:
        logger.error(f"\n❌ Configuration Error: {e}")
        logger.error("\nPlease complete the setup:")
        logger.error("1. Convert to Instagram Business/Creator account")
        logger.error("2. Create Facebook Page and link to Instagram")
        logger.error("3. Create Facebook App with Instagram Graph API")
        logger.error("4. Set up AWS S3 bucket")
        logger.error("5. Configure .env file with all credentials")
        logger.error("\nSee SETUP_GUIDE.md for detailed instructions")


if __name__ == "__main__":
    main()
