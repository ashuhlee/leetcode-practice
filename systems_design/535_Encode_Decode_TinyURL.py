# https://leetcode.com/problems/encode-and-decode-tinyurl

class Codec:
    def __init__(self):
        self.map = {}
        self.id = 0
        self.base = 'http://tinyurl.com/'

    # Encodes a URL to a shortened URL
    def encode(self, longUrl: str) -> str:
        self.id += 1
        short = str(self.id)

        self.map[short] = longUrl
        return self.base + short

    # Decodes a shortened URL to its original URL
    def decode(self, shortUrl: str) -> str:
        url_id = shortUrl.split('/')[-1]
        # look up and return original url using ID
        return self.map[url_id]