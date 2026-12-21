import concurrent.futures
import importlib.util
import json
import urllib.request
import urllib.error
import ssl

spec = importlib.util.spec_from_file_location("sources", "qa-deliverables/content/sources.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
urls = sorted({s["url"] for s in m.SOURCES.values()})
print("unique urls", len(urls))

ctx = ssl.create_default_context()
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"


def check(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/xhtml+xml,application/pdf,*/*;q=0.8"})
    try:
        with urllib.request.urlopen(req, timeout=25, context=ctx) as r:
            return {"url": url, "status": r.status, "ok": 200 <= r.status < 400, "final": r.geturl()}
    except urllib.error.HTTPError as e:
        return {"url": url, "status": e.code, "ok": 200 <= e.code < 400, "error": str(e)}
    except Exception as e:
        return {"url": url, "status": None, "ok": False, "error": f"{type(e).__name__}: {e}"}


with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    results = list(ex.map(check, urls))
ok = sum(1 for r in results if r["ok"])
bad = [r for r in results if not r["ok"]]
with open("qa-deliverables/reports/link-check.json", "w") as f:
    json.dump({"total": len(results), "ok": ok, "not_ok": bad}, f, indent=2)
print("ok", ok, "not ok", len(bad))
for r in bad:
    print("BAD", r["status"], r["url"], r.get("error", ""))
