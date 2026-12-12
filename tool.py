# Created and owned by Shoukhin.
import argparse,json
from pathlib import Path
from core import run,collect
def main():
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("--live",action="store_true");a=p.parse_args()
    try:
        with Path(a.input).open("rb") as f:b=f.read(2097153)
        if len(b)>2097152:raise ValueError("input limit")
        d=json.loads(b.decode())
        if a.live:d=dict(d,sensors=collect())
        print(json.dumps(run(d),indent=2))
    except (ValueError,TypeError,KeyError,OSError):p.error("invalid policy or observation")
if __name__=="__main__":main()
