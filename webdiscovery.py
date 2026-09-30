import argparse
from urllib.parse import urlparse, urljoin, quote
from html.parser import HTMLParser
from urllib.request import urlopen
from urllib.error import URLError, HTTPError
from link_parser import Link
import scanner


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
                scanner.check_link(full_url)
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

      html_parser = Link(page_url, target)
      html_parser.feed(html)

    # Check collected links without parsing their content.
      for link in html_parser.links:
        scanner.check_link(link)

    except HTTPError as error:
      print("HTTP error:", error.code)
    
    except URLError as error:
      print("Connection failed:", error.reason)
  
print("\n" + "-" * 60)
print("SUMMARY")
print("Link/path checks attempted:", scanner.checked_count)

for status, count in sorted(scanner.status_counts.items()):
    print(f"  HTTP {status}: {count}")

print("-" * 60)
