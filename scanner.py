from urllib.request import urlopen
from urllib.error import URLError, HTTPError
from parameter import extract_params



checked_count = 0
status_counts = {}


def check_link(link_url):
    global checked_count
    checked_count +=1
   #extract_params(link_url)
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

    except TimeoutError:
        print(f"{'TIMEOUT':<8} {link_url}")          