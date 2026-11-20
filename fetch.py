from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api.proxies import WebshareProxyConfig

def get_video_id(url):
    url = url.strip()
    for marker in ("youtu.be/", "/shorts/", "/live/", "v="):
        if marker in url:
            return url.split(marker)[1].split("?")[0].split("&")[0].split("/")[0]
    raise ValueError("That doesn't look like a YouTube link.")

def get_transcript(url):
    video_id = get_video_id(url)
    fetcher = YouTubeTranscriptApi()

    transcript_list = fetcher.list(video_id)
    best = transcript_list.find_transcript(
        ["en", "id", "zh", "ja", "ko", "es", "fr", "de", "pt", "ar"]
        # "en" — English
        # "id" — Indonesian
        # "zh" — Chinese
        # "ja" — Japanese
        # "ko" — Korean
        # "es" — Spanish
        # "fr" — French
        # "de" — German
        # "pt" — Portuguese
        # "ar" — Arabic
    )
    transcript = best.fetch()
    language = best.language_code

    full_text = ""
    for chunk in transcript:
        full_text += chunk.text + " "
    return full_text, language

# if __name__ == "__main__":
#     url = input("Paste a Youtube URL: ")
#     transcript = get_transcript(url)
#     print("\n--- TRANSCRIPT ---\n")
#     # Print the first 500 characters of the transcript
#     print(transcript[:500]) 
