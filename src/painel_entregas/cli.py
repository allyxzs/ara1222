import json,sys
from .core import DEMO,grafico,panel
from .server import PORTA,make_server
def _show(d,title):
    m=d["metrics"];print(title)
    print(f"Days: {m['days']} · Delivered: {m['total_delivered']}/{m['total_goal']} ({m['attainment_pct']}%) · On-time: {m['on_time_pct']}%")
    print(f"Failed: {m['failed']} · Distance: {m['total_distance_km']} km · Avg/day: {m['avg_per_day']} · Best goal streak: {m['goal_streak_max']}")
    for i in d["items"]: print(f"  {i['date']}: {i['delivered']}/{i['goal']} ({i['attainment_pct']}%), on-time {i['on_time_pct']}%, failed {i['failed']}")
    print("Recommendations: "+", ".join(d["notes"]))
def main(argv=None):
    args=[x for x in (argv if argv is not None else sys.argv[1:]) if not x.startswith("--lang")]
    cmd=args[0] if args else "demo"
    try:
        if cmd in ("--version","version"): print("ara1222 1.0.0")
        elif cmd=="demo": _show(panel(DEMO),"ARA 1222 Delivery Dashboard — demo (fictional days) (2026-12-17)")
        elif cmd=="panel":
            if len(args)<2: print("usage: ara1222 panel <file.json>",file=sys.stderr);return 2
            _show(panel(json.load(open(args[1],encoding="utf-8"))),"ARA 1222 Delivery Dashboard — panel")
        elif cmd=="grafico":
            if len(args)>1: open(args[1],"w",encoding="utf-8").write(grafico())
            else: sys.stdout.write(grafico())
        elif cmd=="serve":
            print(f"ARA 1222 at http://127.0.0.1:{PORTA}");make_server().serve_forever()
        else: print(f"unknown command: {cmd}",file=sys.stderr);return 2
    except Exception as e: print(f"error: {e}",file=sys.stderr);return 1
    return 0
