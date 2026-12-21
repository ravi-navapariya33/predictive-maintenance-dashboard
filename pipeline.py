import csv, json, random, sqlite3
from contextlib import closing
from datetime import datetime, timedelta, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def generate(path):
    rng=random.Random(42); start=datetime(2025,1,1,tzinfo=timezone.utc)
    with path.open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['machine_id','timestamp','temperature_c','vibration_mm_s','operating_hours'])
        for m in range(1,5):
            for h in range(168):
                drift=max(0,h-100) if m in (2,4) else 0
                w.writerow([f'M-{m:02}',(start+timedelta(hours=h)).isoformat(),round(48+m*2+drift*(.39 if m==2 else .21)+rng.uniform(-1.5,1.5),2),round(2+m*.3+drift*(.073 if m==2 else .043)+rng.uniform(-.2,.2),2),500*m+h])

def build(root=ROOT):
    data=root/'data'; data.mkdir(exist_ok=True)
    raw=data/'sensor_readings.csv'; generate(raw)
    db=data/'maintenance.sqlite'
    with closing(sqlite3.connect(db)) as con, con:
        con.executescript((root/'schema.sql').read_text()); con.execute('DELETE FROM readings')
        with raw.open() as f:
            rows=[(r['machine_id'],r['timestamp'],float(r['temperature_c']),float(r['vibration_mm_s']),int(r['operating_hours'])) for r in csv.DictReader(f)]
        if any(not (-40<=r[2]<=150 and 0<=r[3]<=50 and r[4]>=0) for r in rows): raise ValueError('Invalid reading')
        con.executemany('INSERT INTO readings VALUES (?,?,?,?,?)',rows)
        con.row_factory=sqlite3.Row
        metrics=[dict(r) for r in con.execute('SELECT * FROM condition_metrics ORDER BY machine_id,timestamp')]
    with (data/'condition_metrics.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=metrics[0].keys()); w.writeheader(); w.writerows(metrics)
    # Embedded JSON means dashboard opens directly without a web server.
    template=(root/'dashboard_template.html').read_text()
    (root/'dashboard.html').write_text(template.replace('__DATA__',json.dumps(metrics)),encoding='utf-8')
    print(f'Generated {len(metrics)} condition readings and dashboard.html')
    return metrics

if __name__=='__main__': build()
