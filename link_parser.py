from html.parser import HTMLParser
from urllib.parse import urlparse, urljoin, quote



# Extract links from the starting page.
class Link(HTMLParser):
    def __init__(self, page_url, target):
        super().__init__()
        self.page_url = page_url
        self.target = target
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            for name, value in attrs:
                if name == "href" and value:
                    full_url = urljoin(self.page_url, value)
                   # print("Link found:", full_url)

                    link_parts = urlparse(full_url)

                    # Collect links matching the target's
                    # protocol and server address.
                    if (
                        link_parts.scheme == self.target.scheme
                        and link_parts.netloc == self.target.netloc
                    ):
                       self.links.append(full_url)
                      
                    else:
                        print(f"{'EXTERNAL':<8} {full_url}")