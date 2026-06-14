"""
Web Performance Analyzer - Analyze website speed and performance.
"""
import requests, time

class WebPerfAnalyzer:
    def __init__(self, url: str):
        self.url = url if url.startswith("http") else f"https://{url}"

    def analyze(self) -> dict:
        start = time.time()
        resp = requests.get(self.url, timeout=30)
        return {
            "url": self.url,
            "load_time": round(time.time() - start, 3),
            "status": resp.status_code,
            "content_size_kb": round(len(resp.content) / 1024, 2),
            "server": resp.headers.get("Server", "unknown"),
            "grade": "Good" if time.time() - start < 1.5 else ("Fair" if time.time() - start < 3 else "Poor")
        }

if __name__ == "__main__":
    import sys
    url = sys.argv[1] if len(sys.argv) > 1 else "google.com"
    d = WebPerfAnalyzer(url).analyze()
    print(f"{d["url"]}: {d["load_time"]}s | {d["content_size_kb"]}KB | Grade: {d["grade"]}")
