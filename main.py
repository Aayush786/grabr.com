from fastapi import FastAPI
import yt_dlp

app = FastAPI()

@app.get("/get-media/")
def get_media(url: str):
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            # extract_info with download=False just gets the metadata
            info = ydl.extract_info(url, download=False)
            return {
                "title": info.get("title", "Unknown"),
                "direct_url": info.get("url"), # The mobile app can use this to download
                "thumbnail": info.get("thumbnail")
            }
        except Exception as e:
            return {"error": str(e)}