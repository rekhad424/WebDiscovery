import argparse
from urllib.parse import urlparse, urljoin, quote
from urllib.request import urlopen
from urllib.error import HTTPError, URLError
from html.parser import HTMLParser


checked_count = 0
status_counts = {}
# Request one link and display its HTTP status.
def check_link(link_url):
    global checked_count
    checked_count +=1
    #print("Checking:", link_url)

    try:
        with urlopen(link_url, timeout=5) as response:
            status = response.status
            #print(f"{status:<8} {link_url}")
            if 200 <= status <400:
              print(f"{status:<8} {link_url}")
            status_counts[status] = status_counts.get(status,0) +1

    except HTTPError as error:

        status = error.code
        if 200 <= status <400:
          print(f"{error.code:<8} {link_url}")
        status_counts[status] = status_counts.get(status,0) +1

    except URLError as error:
        print(f"{'ERROR':<8} {link_url} — {error.reason}")


# Extract links from the starting page.
class Link(HTMLParser):
    def __init__(self, page_url):
        super().__init__()
        self.page_url = page_url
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
                        link_parts.scheme == target.scheme
                        and link_parts.netloc == target.netloc
                    ):
                       self.links.append(full_url)
                      
                    else:
                        print(f"{'EXTERNAL':<8} {full_url}")


# Read the target address from the command line.
parser = argparse.ArgumentParser(
    description="Find links on a page and check their HTTP statuses."
)

parser.add_argument(
    "--url",
    required=True,
    help="Website address to check"
)

parser.add_argument(
    "--wordlist",
    help="File containing paths to check"
)
args = parser.parse_args()
# Check the basic URL format.
target = urlparse(args.url)

if target.scheme in ("http", "https"):
    print("Protocol accepted")
else:
    parser.error("The URL must start with http:// or https://")

if not target.hostname:
    parser.error("The URL must include a hostname or IP address.")

print("\n" + "=" * 60)
print("                     WEBDISCOVERY")
print("=" * 60)
print("Target:", args.url)
print()
print(f"{'STATUS':<8} URL")
print("-" * 60)

#wordlist block - check path only when wordlist is supplied
if args.wordlist:
    try:
      with open(args.wordlist, "r", encoding="utf-8") as file:
        for line in file:
            path = line.strip()

            if path:
                encoded_path = quote(path.lstrip("/"), safe="/")
                full_url = args.url.rstrip("/") + "/" + encoded_path
                check_link(full_url)
    except OSError as error:
        print("Could not read the wordlist:", error)
#extract and check links from the starting page
else:
    try:
      with urlopen(args.url, timeout=5) as response:
        print(f"{response.status:<8} {args.url} [starting page]")

        page_bytes = response.read()
        html = page_bytes.decode("utf-8", errors="replace")
        page_url = response.geturl()

      html_parser = Link(page_url)
      html_parser.feed(html)

    # Check collected links without parsing their content.
      for link in html_parser.links:
        check_link(link)

    except HTTPError as error:
      print("HTTP error:", error.code)
    
    except URLError as error:
      print("Connection failed:", error.reason)
  
print("\n" + "-" * 60)
print("SUMMARY")
print("Link/path checks attempted:", checked_count)

for status, count in sorted(status_counts.items()):
    print(f"  HTTP {status}: {count}")

print("-" * 60)
