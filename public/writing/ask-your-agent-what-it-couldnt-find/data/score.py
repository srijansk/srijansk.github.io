"""Scoring. strict = BIRD's official execution accuracy: set(rows) equal. lenient = same row set after rounding
numbers to 2 decimals, allowing columns in another order and extra columns (each gold column must appear)."""
import sqlite3, time, itertools
def run(dbs, db, sql, limit=30):
    c = sqlite3.connect(f"file:{dbs}/{db}.sqlite?mode=ro", uri=True); c.text_factory = lambda b: b.decode('utf8', 'replace'); t = time.time()
    c.set_progress_handler(lambda: time.time() - t > limit, 100000)
    try: return c.execute(sql).fetchall()
    except Exception as e: return 'ERROR ' + str(e)[:80]
def norm(v):
    if isinstance(v, bool): return v
    if isinstance(v, (int, float)): return round(float(v), 2)
    if isinstance(v, str):
        try: return round(float(v), 2)
        except ValueError: return v.strip()
    return v
def strict(p, g): return not isinstance(p, str) and set(p) == set(g)
def lenient(p, g):
    if isinstance(p, str): return False
    if set(p) == set(g): return True
    if not p or not g: return False
    P = [tuple(map(norm, r)) for r in p]; G = {tuple(map(norm, r)) for r in g}
    n, m = len(P[0]), len(next(iter(G)))
    if n < m or n > 12: return False
    gcols = [{r[j] for r in G} for j in range(m)]; pcols = [{r[i] for r in P} for i in range(n)]
    opts = [[i for i in range(n) if pcols[i] == gcols[j]] for j in range(m)]
    return any(len(set(pick)) == m and {tuple(r[i] for i in pick) for r in P} == G for pick in itertools.product(*opts))
if __name__ == '__main__':
    assert strict([(1, 'a'), (1, 'a')], [(1, 'a')]) and not strict([('a', 1)], [(1, 'a')])
    assert lenient([('a', 1.001, 'x')], [(1, 'a')]) and not lenient([('a',)], [(1, 'a')]) and not lenient([(2, 'a')], [(1, 'a')])
    assert not strict('ERROR', [(1,)]) and not lenient([], [(1,)])
    print('scoring self-test ok')
