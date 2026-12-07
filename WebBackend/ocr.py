"""Optional local server OCR. No external upload or retained image files."""
from io import BytesIO
import subprocess, shutil, threading
from PIL import Image, ImageOps, UnidentifiedImageError
LIMIT=10*1024*1024
SEM=threading.BoundedSemaphore(2)
Image.MAX_IMAGE_PIXELS=25_000_000
def recognize(data:bytes):
    if not data or len(data)>LIMIT: raise ValueError('Image must be under 10 MB')
    if not shutil.which('tesseract'): raise RuntimeError('Install Tesseract and Arabic language data')
    try:
        with Image.open(BytesIO(data)) as image:
            if image.width*image.height>25_000_000: raise ValueError('Image dimensions too large')
            image=ImageOps.exif_transpose(image).convert('RGB'); image.thumbnail((2200,2200)); out=BytesIO(); image.save(out,'PNG')
    except (UnidentifiedImageError,Image.DecompressionBombError,OSError) as e: raise ValueError('Invalid or unsupported image') from e
    if not SEM.acquire(blocking=False): raise RuntimeError('OCR busy; retry shortly')
    try:
        p=subprocess.run(['tesseract','stdin','stdout','-l','ara+eng','--psm','6'],input=out.getvalue(),capture_output=True,timeout=25,check=False)
        if p.returncode: raise RuntimeError('Arabic OCR unavailable or failed')
        return p.stdout.decode('utf-8').strip()
    except subprocess.TimeoutExpired as e: raise RuntimeError('OCR timed out') from e
    finally: SEM.release()
