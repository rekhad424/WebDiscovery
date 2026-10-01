
from urllib.parse import urlparse, parse_qs


def extract_params(url):
   # print("URL received:", url)
    parts = urlparse(url)
    #print("Query string:", parts.query)
    parameters = parse_qs(parts.query, keep_blank_values=True)
    #print(parameters)

    for name, values in parameters.items():
        print("Parameters:", name)
        print("Values:", ", ".join(values))
