# WebDiscovery

A Python command-line tool for discovering web paths during authorized security testing.

## Features

- Extracts links from a starting page.
- Checks HTTP statuses for links matching the target's protocol and server.
- Checks paths from a supplied wordlist.
- Displays response counts by HTTP status.
- Currently displays individual results with statuses from 200 to 399.

## Requirements

- Python 3
- No third-party Python packages required.

## Usage

Show help:

```bash
python3 webdiscovery.py --help
```

Extract and check links from a page:

```bash
python3 webdiscovery.py --url http://127.0.0.1:8000/
```

Check paths from a wordlist:

```bash
python3 webdiscovery.py --url http://127.0.0.1:8000/ --wordlist paths.txt
```

An example  URL is added as of now. It will change with the target URL.

## Limitations

- Link discovery examines only the starting page; it is not recursive.
- Redirects are followed automatically, so reported statuses may belong to the destination.
- Redirect destinations are not yet restricted to the original target.
- Duplicate links may be checked more than once.
- The summary counts link/path checks, excluding the initial homepage request.
- A successful HTTP response does not prove a vulnerability or that a physical directory exists.

## Responsible use

Use only on systems you own or have explicit permission to test.
