# def detect_cms(html):
#     if "/wp-content/" in html or "/wp-includes/" in html:
#         return "Possible Wordpress: found WordPress asset paths"

#     if "joomla" in html:
#         return "Possible Joomla: found Joomla in HTML"

#     return "CMS not detected"

from html.parser import HTMLParser

class CMSParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cms = None

    def handle_starttag(self, tag, attrs):
        if tag == "meta":
            attributes = dict(attrs)
            name = (attributes.get("name") or "").lower()
            content = (attributes.get("content") or "").lower()

            if name == "generator" and "joomla" in content:
                self.cms = attributes.get("content", "")

            elif name == "generator" and "drupal" in content:
                self.cms = attributes.get("content", "")

            elif name == "generator" and "wordpress" in content:
                self.cms = attributes.get("content", "")

def detect_cms(html):
    parser = CMSParser()
    parser.feed(html)

    if parser.cms:
        return parser.cms
    html_lower = html.lower()

    if "/wp-content/" in html_lower or "/wp-includes/" in html_lower:
        return "Possible Wordpress: found WordPress asset paths"

    return "CMS not detected"