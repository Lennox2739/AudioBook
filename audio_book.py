import PyPDF2
import pyttsx3
import os
from pathlib import Path
from typing import Optional


class AudiobookConverter:
    def __init__(self, speed: int = 150, voice_id: int = 0):
        """
        Initialize converter with speed and voice settings

        Args:
            speed: Speech rate (50-300, default 150)
            voice_id: Voice selection (0 or 1)
        """
        self.speed = max(50, min(300, speed))
        self.voice_id = voice_id
        self.engine = pyttsx3.init()
        self._setup_engine()

    def _setup_engine(self):
        """Configure text-to-speech engine"""
        self.engine.setProperty('rate', self.speed)
        voices = self.engine.getProperty('voices')
        if self.voice_id < len(voices):
            self.engine.setProperty('voice', voices[self.voice_id].id)

    def convert(self, pdf_path: str, output_path: Optional[str] = None, chapters: bool = False):
        """
        Convert PDF to audiobook with progress tracking

        Args:
            pdf_path: Path to PDF file
            output_path: Output audio file path
            chapters: Create separate audio per chapter
        """
        try:
            if not os.path.exists(pdf_path):
                raise FileNotFoundError(f"PDF not found: {pdf_path}")

            pdf_name = Path(pdf_path).stem
            output_path = output_path or f"{pdf_name}_audiobook.mp3"

            print(f"\n📖 Processing: {pdf_path}")
            text = self._extract_text(pdf_path)

            if not text.strip():
                raise ValueError("No text extracted from PDF")

            self._convert_to_speech(text, output_path)
            print(f"✓ Audiobook created: {output_path}")

        except FileNotFoundError as e:
            print(f"✗ File Error: {e}")
        except ValueError as e:
            print(f"✗ Content Error: {e}")
        except Exception as e:
            print(f"✗ Unexpected Error: {type(e).__name__}: {e}")

    def _extract_text(self, pdf_path: str) -> str:
        """Extract text from PDF with progress tracking"""
        text = ""
        try:
            with open(pdf_path, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                total_pages = len(reader.pages)

                for idx, page in enumerate(reader.pages, 1):
                    text += page.extract_text()
                    progress = (idx / total_pages) * 100
                    print(f"  Extracting: {progress:.0f}%", end='\r')

            print(f"  Extracting: 100%")
            return text

        except Exception as e:
            raise ValueError(f"Failed to extract PDF text: {e}")

    def _convert_to_speech(self, text: str, output_path: str):
        """Convert text to speech with progress"""
        print(f"  Converting to audio...")
        try:
            self.engine.save_to_file(text, output_path)
            self.engine.runAndWait()
        except Exception as e:
            raise Exception(f"Text-to-speech conversion failed: {e}")

    def set_speed(self, speed: int):
        """Adjust speech speed (50-300)"""
        self.speed = max(50, min(300, speed))
        self.engine.setProperty('rate', self.speed)
        print(f"✓ Speed set to: {self.speed}")

    def list_voices(self):
        """Display available voices"""
        voices = self.engine.getProperty('voices')
        print("\n🎙️ Available Voices:")
        for idx, voice in enumerate(voices):
            print(f"  {idx}: {voice.name}")


def main():
    print("🎵 PDF to Audiobook Converter")

    converter = AudiobookConverter(speed=150, voice_id=0)
    converter.list_voices()

    pdf_path = input("\nEnter PDF path: ").strip()
    speed = int(input("Enter speed (50-300, default 150): ") or 150)
    voice = int(input("Enter voice ID (0 or 1): ") or 0)

    converter.set_speed(speed)
    converter.voice_id = voice
    converter._setup_engine()

    converter.convert(pdf_path)


if __name__ == "__main__":
    main()