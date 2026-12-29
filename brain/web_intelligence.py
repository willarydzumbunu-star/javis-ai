
import webbrowser
from urllib.parse import quote_plus

class WebIntelligence:

    def search_google(self, query):
        url = (
            "https://www.google.com/search?q="
            + quote_plus(query)
        )

        webbrowser.open(url)

        return "Searching Google for " + query

    def open_site(self, website):
        allowed_sites = {
            "google": "https://www.google.com",
            "youtube": "https://www.youtube.com",
            "github": "https://github.com",
            "wikipedia": "https://www.wikipedia.org"
        }

        website = website.lower().strip()

        if website not in allowed_sites:
            return "That website is not on my approved list."

        webbrowser.open(allowed_sites[website])

        return "Opening " + website
