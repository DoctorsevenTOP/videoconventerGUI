import os
from PIL import Image
from moviepy.video.io.VideoFileClip import VideoFileClip
import logging

class MediaConverter:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    def convert_image(self, input_path, output_path, output_format):
        """
        Convert image from one format to another with optimized settings
        """
        try:
            self.logger.info(f"Converting image: {input_path} -> {output_path}.{output_format}")
            
            # Open the input image
            with Image.open(input_path) as img:
                # Convert RGBA to RGB if saving to JPG
                if output_format.lower() == 'jpg' or output_format.lower() == 'jpeg':
                    if img.mode in ('RGBA', 'P'):
                        img = img.convert('RGB')
                    
                    # Save JPG with optimized quality
                    final_output_path = f"{output_path}.{output_format.lower()}"
                    img.save(final_output_path, format='JPEG', quality=85, optimize=True)
                    
                elif output_format.lower() == 'png':
                    # Save PNG with optimization
                    final_output_path = f"{output_path}.{output_format.lower()}"
                    img.save(final_output_path, format='PNG', optimize=True)
                    
                else:
                    # For other formats, save with default settings
                    final_output_path = f"{output_path}.{output_format.lower()}"
                    img.save(final_output_path, format=output_format.upper())
                
                return final_output_path
                
        except Exception as e:
            self.logger.error(f"Image conversion failed: {str(e)}")
            raise
    
    def convert_video(self, input_path, output_path, output_format):
        """
        Convert video from one format to another
        """
        try:
            self.logger.info(f"Converting video: {input_path} -> {output_path}.{output_format}")
            
            # Load the video clip
            video = VideoFileClip(input_path)
            
            # Define output parameters based on format
            codec_mapping = {
                'mp4': 'libx264',
                'avi': 'rawvideo',
                'mov': 'libx264',
                'mkv': 'libx264'
            }
            
            codec = codec_mapping.get(output_format.lower(), 'libx264')
            
            # Set output path with correct extension
            final_output_path = f"{output_path}.{output_format.lower()}"
            
            # Write the video file with optimized parameters for faster conversion
            video.write_videofile(
                final_output_path,
                codec=codec,
                audio_codec='aac',
                temp_audiofile='temp-audio.m4a',
                remove_temp=True,
                threads=4,  # Use multiple threads for faster processing
                preset='fast',  # Use fast preset for quicker encoding
                ffmpeg_params=['-crf', '28']  # Constant Rate Factor for faster encoding with good quality
            )
            
            # Close the video clip
            video.close()
            
            return final_output_path
            
        except Exception as e:
            self.logger.error(f"Video conversion failed: {str(e)}")
            raise
    
    def is_image(self, file_path):
        """
        Check if file is an image based on extension
        """
        image_extensions = ('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp')
        return file_path.lower().endswith(image_extensions)
    
    def is_video(self, file_path):
        """
        Check if file is a video based on extension
        """
        video_extensions = ('.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv', '.webm')
        return file_path.lower().endswith(video_extensions)