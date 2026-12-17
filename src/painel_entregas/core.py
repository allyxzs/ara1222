"""Delivery numbers and goals: attainment, punctuality, streaks."""
DEMO=[{'date': '2026-12-10', 'delivered': 118, 'goal': 120, 'on_time': 109, 'failed': 4, 'distance_km': 412.5}, {'date': '2026-12-11', 'delivered': 126, 'goal': 120, 'on_time': 119, 'failed': 2, 'distance_km': 438.0}, {'date': '2026-12-12', 'delivered': 131, 'goal': 125, 'on_time': 124, 'failed': 1, 'distance_km': 455.2}, {'date': '2026-12-13', 'delivered': 97, 'goal': 125, 'on_time': 84, 'failed': 9, 'distance_km': 390.8}, {'date': '2026-12-14', 'delivered': 129, 'goal': 125, 'on_time': 121, 'failed': 3, 'distance_km': 447.6}, {'date': '2026-12-15', 'delivered': 134, 'goal': 130, 'on_time': 128, 'failed': 2, 'distance_km': 461.3}, {'date': '2026-12-16', 'delivered': 128, 'goal': 130, 'on_time': 120, 'failed': 4, 'distance_km': 449.9}]
def _r2(x): return round(float(x)+1e-9,2)
def _num(v,field):
    if not isinstance(v,(int,float)) or isinstance(v,bool) or v<0: raise ValueError(f"invalid {field}")
    return float(v)
def panel(data):
    rows=data.get("days") if isinstance(data,dict) else data
    if not isinstance(rows,list) or not rows: raise ValueError("expected a non-empty array of days")
    items=[];td=tg=to=tf=0.0;dist=0.0;streak=best_streak=0
    for row in rows:
        if not isinstance(row,dict): raise ValueError("each day must be an object")
        delivered=_num(row.get("delivered"),"delivered");goal=_num(row.get("goal"),"goal")
        on_time=_num(row.get("on_time",0),"on_time");failed=_num(row.get("failed",0),"failed")
        km=_num(row.get("distance_km",0),"distance_km");date=str(row.get("date","-"))
        td+=delivered;tg+=goal;to+=on_time;tf+=failed;dist+=km
        streak=streak+1 if goal and delivered>=goal else 0;best_streak=max(best_streak,streak)
        items.append({"date":date,"delivered":int(delivered),"goal":int(goal),
            "attainment_pct":_r2(100*delivered/goal) if goal else 0,
            "on_time_pct":_r2(100*on_time/delivered) if delivered else 0,
            "failed":int(failed),"distance_km":_r2(km)})
    best=max(items,key=lambda x:x["delivered"]);worst=min(items,key=lambda x:x["delivered"])
    attainment=_r2(100*td/tg) if tg else 0;on_time_pct=_r2(100*to/td) if td else 0
    notes=[]
    if attainment<100:notes.append("rec_below_goal")
    if on_time_pct<95:notes.append("rec_on_time")
    if tf>0:notes.append("rec_failed")
    if attainment>=100 and on_time_pct>=95:notes.append("rec_ok")
    return {"ok":True,"metrics":{"days":len(items),"total_delivered":int(td),"total_goal":int(tg),
        "attainment_pct":attainment,"on_time_pct":on_time_pct,"failed":int(tf),
        "total_distance_km":_r2(dist),"avg_per_day":_r2(td/len(items)),
        "best_day":best["date"],"worst_day":worst["date"],"goal_streak_max":best_streak},
        "items":items,"notes":notes}
def grafico():
    d=panel(DEMO);items=d["items"];mx=max(max(i["delivered"],i["goal"]) for i in items)
    bars=""
    for i,it in enumerate(items):
        x=60+i*104;h1=round(190*it["delivered"]/mx);h2=round(190*it["goal"]/mx)
        bars+=(f'<rect x="{x}" y="{250-h1}" width="34" height="{h1}" rx="7" fill="#38bdf8"/>'
               f'<rect x="{x+40}" y="{250-h2}" width="34" height="{h2}" rx="7" fill="#7dd3fc" opacity="0.45"/>'
               f'<text x="{x}" y="278" fill="#aeb8ca" font-family="sans-serif" font-size="13">{it["date"][5:]}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 310">'
      '<rect width="820" height="310" rx="24" fill="#0b0f17"/>'
      '<text x="30" y="42" fill="#7dd3fc" font-family="sans-serif" font-size="22" font-weight="700">'
      'ARA 1222 · delivered vs. goal by day (demo)</text>'+bars+"</svg>\n")
