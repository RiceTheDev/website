import config
import requests

def get_comments() -> list:
    print("fetching guestbook...")
    try:
        req = requests.get(config.GUESTBOOK_URL + "/guestbook")
        req.raise_for_status()

        comments = req.json()

        comments_count = len(comments)

        if (comments_count == 0):
            print("WARNING: no guestbook writes! returning empty list.")
            return []
        
        print(f"done fetching guestbook, {comments_count} comment{"" if comments_count == 1 else "s"}")
        return comments
    except Exception as e:
        print(f"ERROR: {e} on guestbook fetch! returning empty list.")
        return []