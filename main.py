"""
Automated Instagram Reels Generator - Main Script

This script automates the complete workflow:
1. Extract content from PDF books
2. Generate engaging scripts using AI
3. Create professional reels with TTS and visuals
4. Upload to Instagram using official Graph API

Usage:
    python main.py --pdf "path/to/book.pdf" --upload

Requirements:
    - See requirements.txt
    - Configure .env file (see .env.example)
    - Complete Instagram Graph API setup (see SETUP_GUIDE.md)
"""

import argparse
import asyncio
import os
import sys
import logging
from datetime import datetime
from typing import Optional

# Import our modules
from content_extractor import PDFExtractor
from content_generator import ContentGenerator
from media_generator import MediaGenerator
from instagram_uploader import InstagramUploader

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'logs/automation_{datetime.now().strftime("%Y%m%d")}.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class ReelAutomation:
    """Main automation class that orchestrates the entire workflow."""
    
    def __init__(self, pdf_path: str, upload: bool = False):
        """
        Initialize the automation.
        
        Args:
            pdf_path: Path to the PDF book
            upload: Whether to upload to Instagram
        """
        self.pdf_path = pdf_path
        self.upload = upload
        
        # Initialize components
        logger.info("🚀 Initializing Reel Automation...")
        
        try:
            self.extractor = PDFExtractor(pdf_path)
            self.content_gen = ContentGenerator()
            self.media_gen = MediaGenerator()
            
            if self.upload:
                self.uploader = InstagramUploader()
                # Verify Instagram connection
                if not self.uploader.verify_connection():
                    logger.warning("⚠️ Instagram connection failed. Upload will be skipped.")
                    self.upload = False
            
            logger.info("✅ Initialization complete!")
            
        except ValueError as e:
            logger.error(f"❌ Initialization failed: {e}")
            raise
    
    async def generate_reel(self, chunk: str) -> Optional[str]:
        """
        Generate a single reel from a text chunk.
        
        Args:
            chunk: Text content to generate reel from
            
        Returns:
            Path to generated video, or None if failed
        """
        try:
            # Step 1: Generate script
            logger.info("\n📝 [1/3] Generating script with AI...")
            script_data = self.content_gen.generate_script(chunk)
            
            if not script_data:
                logger.error("❌ Failed to generate script")
                return None
            
            logger.info(f"✅ Script generated:")
            logger.info(f"   Hook: {script_data.get('hook')}")
            logger.info(f"   Quote: {script_data.get('quote')[:100]}...")
            
            # Step 2: Generate audio
            logger.info("\n🎤 [2/3] Generating audio with TTS...")
            audio_filename = f"audio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp3"
            audio_path = await self.media_gen.generate_audio(
                script_data.get('quote', ''),
                output_name=audio_filename
            )
            logger.info(f"✅ Audio generated: {audio_path}")
            
            # Step 3: Create video
            logger.info("\n🎬 [3/3] Creating video...")
            video_filename = f"reel_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
            video_path = self.media_gen.create_video(
                audio_path,
                script_data.get('quote', ''),
                script_data.get('hook', ''),
                output_filename=video_filename
            )
            
            if video_path:
                logger.info(f"✅ Video created: {video_path}")
                # Store caption for later use
                self.last_caption = script_data.get('caption', '')
                return video_path
            else:
                logger.error("❌ Failed to create video")
                return None
                
        except Exception as e:
            logger.error(f"❌ Error generating reel: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    async def run(self, count: int = 1) -> int:
        """
        Run the automation to generate and optionally upload reels.
        
        Args:
            count: Number of reels to generate
            
        Returns:
            Number of reels successfully generated
        """
        logger.info("=" * 70)
        logger.info("🎬 STARTING AUTOMATED REEL GENERATION")
        logger.info("=" * 70)
        logger.info(f"📚 Source: {self.pdf_path}")
        logger.info(f"🎯 Target: {count} reel(s)")
        logger.info(f"📤 Upload: {'Yes' if self.upload else 'No'}")
        logger.info("=" * 70)
        
        # Extract content
        logger.info("\n📖 Extracting content from PDF...")
        chunks = self.extractor.get_chunks()
        
        if not chunks:
            logger.error("❌ No content extracted from PDF")
            return 0
        
        logger.info(f"✅ Extracted {len(chunks)} chunks from PDF")
        
        # Generate reels
        generated_count = 0
        
        for i in range(min(count, len(chunks))):
            logger.info("\n" + "=" * 70)
            logger.info(f"🎬 GENERATING REEL {i + 1}/{count}")
            logger.info("=" * 70)
            
            chunk = chunks[i]
            video_path = await self.generate_reel(chunk)
            
            if video_path:
                generated_count += 1
                
                # Upload if requested
                if self.upload:
                    logger.info("\n📤 Uploading to Instagram...")
                    success = self.uploader.upload_reel(video_path, self.last_caption)
                    
                    if success:
                        logger.info("✅ Upload successful!")
                    else:
                        logger.error("❌ Upload failed")
                        logger.info(f"💾 Video saved locally: {video_path}")
                else:
                    logger.info(f"\n💾 Video saved: {video_path}")
                    logger.info("   (Use --upload flag to upload to Instagram)")
            else:
                logger.error(f"❌ Failed to generate reel {i + 1}")
        
        # Summary
        logger.info("\n" + "=" * 70)
        logger.info("📊 AUTOMATION COMPLETE")
        logger.info("=" * 70)
        logger.info(f"✅ Successfully generated: {generated_count}/{count} reels")
        
        if generated_count > 0 and not self.upload:
            logger.info(f"💾 Videos saved in: output/")
            logger.info("💡 Tip: Use --upload flag to automatically upload to Instagram")
        
        return generated_count


async def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Automated Instagram Reels Generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate 1 reel (no upload)
  python main.py --pdf "atomic_habits.pdf"
  
  # Generate and upload 1 reel
  python main.py --pdf "atomic_habits.pdf" --upload
  
  # Generate 3 reels (no upload)
  python main.py --pdf "atomic_habits.pdf" --count 3
  
  # Generate and upload 3 reels
  python main.py --pdf "atomic_habits.pdf" --count 3 --upload

Setup:
  1. Install dependencies: pip install -r requirements.txt
  2. Configure .env file (see .env.example)
  3. Complete Instagram Graph API setup (see SETUP_GUIDE.md)
        """
    )
    
    parser.add_argument(
        "--pdf",
        required=True,
        help="Path to the PDF book"
    )
    
    parser.add_argument(
        "--count",
        type=int,
        default=1,
        help="Number of reels to generate (default: 1)"
    )
    
    parser.add_argument(
        "--upload",
        action="store_true",
        help="Upload generated reels to Instagram"
    )
    
    args = parser.parse_args()
    
    # Validate PDF exists
    if not os.path.exists(args.pdf):
        logger.error(f"❌ PDF file not found: {args.pdf}")
        sys.exit(1)
    
    # Create logs directory
    os.makedirs("logs", exist_ok=True)
    
    try:
        # Run automation
        automation = ReelAutomation(args.pdf, args.upload)
        count = await automation.run(args.count)
        
        # Exit with appropriate code
        sys.exit(0 if count > 0 else 1)
        
    except KeyboardInterrupt:
        logger.warning("\n\n⚠️ Interrupted by user")
        sys.exit(130)
        
    except Exception as e:
        logger.error(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
