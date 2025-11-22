import os
import asyncio
import edge_tts
import random
from moviepy.editor import *
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import textwrap

# Monkey patch for MoviePy compatibility with Pillow 10+
if not hasattr(Image, 'ANTIALIAS'):
    Image.ANTIALIAS = Image.LANCZOS

class MediaGenerator:
    def __init__(self):
        self.output_dir = "output"
        os.makedirs(self.output_dir, exist_ok=True)

    async def generate_audio(self, text, voice="en-US-ChristopherNeural", output_name="audio.mp3"):
        """Generates audio using Edge TTS."""
        output_path = os.path.join(self.output_dir, output_name)
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(output_path)
        return output_path

    def create_gradient_image(self, width=1080, height=1920):
        """Creates a random gradient background."""
        img = Image.new("RGB", (width, height), "#000000")
        draw = ImageDraw.Draw(img)
        
        # Random colors
        top_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        bottom_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        
        for y in range(height):
            r = int(top_color[0] + (bottom_color[0] - top_color[0]) * y / height)
            g = int(top_color[1] + (bottom_color[1] - top_color[1]) * y / height)
            b = int(top_color[2] + (bottom_color[2] - top_color[2]) * y / height)
            draw.line([(0, y), (width, y)], fill=(r, g, b))
            
        path = os.path.join(self.output_dir, "background.png")
        img.save(path)
        return path

    def create_text_image(self, text, width=900, fontsize=50, color="white", stroke_width=2):
        """Creates an image with text using PIL to avoid ImageMagick dependency."""
        # Estimate height
        lines = textwrap.wrap(text, width=30) # Approximate char width
        line_height = int(fontsize * 1.2)
        height = len(lines) * line_height + 20
        
        img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        try:
            font = ImageFont.truetype("arial.ttf", fontsize)
        except IOError:
            font = ImageFont.load_default()
            
        y = 0
        for line in lines:
            # Draw stroke/shadow
            for adj in range(-stroke_width, stroke_width+1):
                for adj2 in range(-stroke_width, stroke_width+1):
                    draw.text((10+adj, y+adj2), line, font=font, fill="black")
            # Draw text
            draw.text((10, y), line, font=font, fill=color)
            y += line_height
            
        return img

    def create_video(self, audio_path, text, hook, background_path=None, output_filename="final_reel.mp4"):
        """Composes the video with Instagram-compliant specifications."""
        try:
            # Load Audio
            audio_clip = AudioFileClip(audio_path)
            duration = audio_clip.duration + 1  # Add 1 second buffer

            # Load Background
            if background_path and os.path.exists(background_path):
                bg_clip = ImageClip(background_path).set_duration(duration)
            else:
                # Fallback to gradient
                bg_path = self.create_gradient_image()
                bg_clip = ImageClip(bg_path).set_duration(duration)

            # Ensure 9:16 aspect ratio (1080x1920) for Instagram Reels
            bg_clip = bg_clip.resize(height=1920)
            if bg_clip.w < 1080:
                bg_clip = bg_clip.resize(width=1080)
            bg_clip = bg_clip.crop(x1=bg_clip.w/2 - 540, y1=0, width=1080, height=1920)

            # Create Text Clips using PIL
            # Hook (Title)
            hook_img = self.create_text_image(hook, fontsize=70, stroke_width=3)
            hook_clip = ImageClip(np.array(hook_img)).set_duration(duration).set_position(('center', 200))

            # Main Quote
            txt_img = self.create_text_image(text, fontsize=50, stroke_width=2)
            txt_clip = ImageClip(np.array(txt_img)).set_duration(duration).set_position('center')

            # Composite
            final_video = CompositeVideoClip([bg_clip, hook_clip, txt_clip])
            final_video = final_video.set_audio(audio_clip)
            
            # Use custom filename
            output_path = os.path.join(self.output_dir, output_filename)
            
            # Instagram-compliant settings:
            # - Codec: H264 (libx264)
            # - Audio: AAC
            # - FPS: 24 (within 23-60 range)
            # - Bitrate: Under 25Mbps
            final_video.write_videofile(
                output_path,
                fps=24,
                codec="libx264",
                audio_codec="aac",
                bitrate="8000k",  # 8Mbps (well under 25Mbps limit)
                preset="medium"   # Balance between speed and quality
            )
            
            return output_path
        except Exception as e:
            print(f"Error creating video: {e}")
            import traceback
            traceback.print_exc()
            return None

if __name__ == "__main__":
    # Test
    mg = MediaGenerator()
    asyncio.run(mg.generate_audio("Hello, this is a test of the automated reels generator."))
    mg.create_video(os.path.join("output", "audio.mp3"), "This is the main quote text that will appear.", "HOOK TITLE")
