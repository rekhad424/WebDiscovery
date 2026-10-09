import argparse
from urllib.parse import urlparse, quote
from urllib.request import urlopen
from urllib.error import URLError, HTTPError

from link_parser import Link
import scanner
from cms_detector import detect_cms


# Read command-line options.
parser = argparse.ArgumentParser(
    description="Find links on a page and check their HTTP statuses."
)

parser.add_argument(
    "--url", "-u",
    required=True,
    help="Website address to check"
)

parser.add_argument(
    "--wordlist", "-w", 
    help="File containing paths to check"
)

args = parser.parse_args()


# Validate the target address.
target = urlparse(args.url)

if target.scheme not in ("http", "https"):
    parser.error("The URL must start with http:// or https://")

if not target.hostname:
    parser.error("The URL must include a hostname or IP address.")


# Prepare default values for the starting-page request.
server = "Unknown - no response received"
homepage_status = None
homepage_error = None
html = None
page_url = args.url
cms_result = "Not Analysed"

# Request the target before displaying the information panel.
try:
    with urlopen(args.url, timeout=15) as response:
        homepage_status = response.status
        server = response.headers.get("Server", "Not provided")
        page_url = response.geturl()

        page_bytes = response.read()
        encoding = response.headers.get_content_charset() or "utf-8"
        html = page_bytes.decode(encoding, errors="replace")
        cms_result = detect_cms(html)

        # Only link-discovery mode needs the page content.
        # if not args.wordlist:
        #     page_bytes = response.read()
        #     encoding = response.headers.get_content_charset() or "utf-8"
        #     html = page_bytes.decode(encoding, errors="replace")
        #     cms_result = detect_cms(html)

except HTTPError as error:
    homepage_status = error.code
    server = error.headers.get("Server", "Not provided")
    homepage_error = f"Starting page returned HTTP {error.code}"
    error.close()

except URLError as error:
    homepage_error = str(error.reason)

except TimeoutError:
    homepage_error = "Starting-page request timed out."


# Choose labels for the information panel.
if args.wordlist:
    mode = "Wordlist scanning"
    wordlist = args.wordlist
else:
    mode = "Link discovery"
    wordlist = "Not used"


# Display scan information.
print("\n" + "=" * 60)
print("                     WEBDISCOVERY")
print("=" * 60)
print(f"[+] {'Target:':<18} {args.url}")
print(f"[+] {'Mode:':<18} {mode}")
print(f"[+] {'Method:':<18} GET")
print(f"[+] {'Server:':<18} {server}")
print(f"[+] {'CMS:':<18} {cms_result}")
print(f"[+] {'Wordlist:':<18} {wordlist}")
print(f"[+] {'Requests:':<18} Sequential")
print(f"[+] {'Display statuses:':<18} 200–399")
print(f"[+] {'Request timeout:':<18} 15 seconds")
print("=" * 60)

if homepage_error:
    print("Starting-page note:", homepage_error)

print()
print(f"{'STATUS':<8} URL")
print("-" * 60)


# Wordlist mode.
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

    except KeyboardInterrupt:
        print("\nScan interrupted by user.")


# Link-discovery mode: reuse the downloaded homepage.
else:
    if html is not None:
        print(f"{homepage_status:<8} {args.url} [starting page]")

        html_parser = Link(page_url, target)
        html_parser.feed(html)

        for link in html_parser.links:
            scanner.check_link(link)
    else:
        print("Could not read the starting page; link discovery skipped.")


# Display the existing scan summary.
print("\n" + "-" * 60)
print("SUMMARY")
print("Link/path checks attempted:", scanner.checked_count)

for status, count in sorted(scanner.status_counts.items()):
    print(f"  HTTP {status}: {count}")

print("Starting-page request excluded from these counts.")
print("-" * 60)


