"""
Daily Scheduler for Instagram Reels Automation

This script runs the automation daily at a specified time.
It generates and uploads one reel per day automatically.

Usage:
    python scheduler.py --pdf "path/to/book.pdf" --time "09:00"

The script will:
1. Run immediately once for testing
2. Then run daily at the specified time
3. Log all activities
4. Handle errors gracefully
"""

import argparse
import asyncio
import logging
import schedule
import time
from datetime import datetime
from pathlib import Path

# Import our main automation
from main import ReelAutomation

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'logs/scheduler_{datetime.now().strftime("%Y%m%d")}.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class DailyScheduler:
    """Scheduler for daily reel automation."""
    
    def __init__(self, pdf_path: str, schedule_time: str = "09:00"):
        """
        Initialize the scheduler.
        
        Args:
            pdf_path: Path to the PDF book
            schedule_time: Time to run daily (HH:MM format, 24-hour)
        """
        self.pdf_path = pdf_path
        self.schedule_time = schedule_time
        self.last_run = None
        
        # Validate PDF exists
        if not Path(pdf_path).exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")
        
        logger.info("=" * 70)
        logger.info("⏰ DAILY INSTAGRAM REEL SCHEDULER")
        logger.info("=" * 70)
        logger.info(f"📚 PDF: {pdf_path}")
        logger.info(f"⏰ Schedule: Daily at {schedule_time}")
        logger.info("=" * 70)
    
    async def run_automation(self):
        """Run the automation once."""
        try:
            logger.info("\n" + "=" * 70)
            logger.info(f"🚀 SCHEDULED RUN STARTED - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            logger.info("=" * 70)
            
            # Run automation
            automation = ReelAutomation(self.pdf_path, upload=True)
            count = await automation.run(count=1)
            
            if count > 0:
                logger.info("✅ Scheduled run completed successfully!")
                self.last_run = datetime.now()
            else:
                logger.error("❌ Scheduled run failed to generate reel")
            
            logger.info("=" * 70)
            logger.info(f"⏰ Next run scheduled for: {self.schedule_time} tomorrow")
            logger.info("=" * 70)
            
        except Exception as e:
            logger.error(f"❌ Error in scheduled run: {e}")
            import traceback
            traceback.print_exc()
    
    def job(self):
        """Wrapper for schedule library (sync)."""
        asyncio.run(self.run_automation())
    
    def start(self, run_immediately: bool = False):
        """
        Start the scheduler.
        
        Args:
            run_immediately: If True, run once immediately before scheduling
        """
        # Run immediately if requested
        if run_immediately:
            logger.info("\n🚀 Running immediately for testing...")
            self.job()
        
        # Schedule daily runs
        schedule.every().day.at(self.schedule_time).do(self.job)
        
        logger.info(f"\n✅ Scheduler started!")
        logger.info(f"⏰ Will run daily at {self.schedule_time}")
        logger.info("🛑 Press Ctrl+C to stop")
        
        # Keep running
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
                
        except KeyboardInterrupt:
            logger.info("\n\n⚠️ Scheduler stopped by user")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Daily Scheduler for Instagram Reels Automation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Schedule daily at 9 AM (run immediately first)
  python scheduler.py --pdf "atomic_habits.pdf" --time "09:00" --now
  
  # Schedule daily at 6 PM (wait for first scheduled run)
  python scheduler.py --pdf "atomic_habits.pdf" --time "18:00"
  
  # Schedule daily at 12 PM noon
  python scheduler.py --pdf "atomic_habits.pdf" --time "12:00" --now

Notes:
  - Time format is 24-hour (HH:MM)
  - Scheduler runs continuously (keep terminal open)
  - Use --now to test immediately before scheduling
  - Logs saved to logs/scheduler_YYYYMMDD.log
        """
    )
    
    parser.add_argument(
        "--pdf",
        required=True,
        help="Path to the PDF book"
    )
    
    parser.add_argument(
        "--time",
        default="09:00",
        help="Time to run daily in HH:MM format (24-hour, default: 09:00)"
    )
    
    parser.add_argument(
        "--now",
        action="store_true",
        help="Run immediately once before scheduling"
    )
    
    args = parser.parse_args()
    
    # Validate time format
    try:
        datetime.strptime(args.time, "%H:%M")
    except ValueError:
        logger.error(f"❌ Invalid time format: {args.time}")
        logger.error("   Use HH:MM format (24-hour), e.g., 09:00 or 18:30")
        return
    
    # Create logs directory
    Path("logs").mkdir(exist_ok=True)
    
    try:
        # Create and start scheduler
        scheduler = DailyScheduler(args.pdf, args.time)
        scheduler.start(run_immediately=args.now)
        
    except FileNotFoundError as e:
        logger.error(f"❌ {e}")
        
    except KeyboardInterrupt:
        logger.info("\n\n⚠️ Interrupted by user")
        
    except Exception as e:
        logger.error(f"❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
