import sys, statistics as st
from zajco import play, BASE, RULES


def evaluate(deck, n, games=2000, rules=RULES, seed0=0):
    T, stale, firstwin, duds, plays, hits, blocks, firstelim = [], 0, 0, 0, 0, 0, 0, []
    for s in range(games):
        g, w, t, f = play(n, deck, "smart", seed0 + s, rules)
        if w is None:
            stale += 1
            continue
        T.append(t)
        firstwin += (w == f)
        S = g.stats
        duds += S["dud"] + S["skipped"]
        plays += t
        hits += S["hits"] + S["steals"]
        blocks += S["blocked"]
        if g.elim_turn:
            firstelim.append(min(g.elim_turn.values()) / t)
    # vliv dovednosti: chytrý hráč 0 vs náhodní
    sk = 0
    m = games // 2
    for s in range(m):
        g, w, t, f = play(n, deck, "mixed", 10**6 + seed0 + s, rules)
        sk += (w == 0)
    ok = len(T) or 1
    return dict(
        n=n, size=sum(deck.values()),
        rounds_med=st.median(T) / n if T else None,
        turns_p90=sorted(T)[int(.9 * len(T))] if T else None,
        stale=stale / games,
        first=firstwin / ok,
        skill=sk / m,
        dud=duds / max(plays, 1),
        hits=hits / ok, blocks=blocks / ok,
        firstelim=st.mean(firstelim) if firstelim else None,
    )


def fmt(r):
    return (f"n={r['n']} size={r['size']:>2} kol(med)={r['rounds_med']:.1f} p90tahů={r['turns_p90']} "
            f"pat={r['stale']:.1%} 1.hráč={r['first']:.1%} (fér {1/r['n']:.0%}) dovednost={r['skill']:.1%} "
            f"prázdné={r['dud']:.1%} zásahy={r['hits']:.1f} bloky={r['blocks']:.1f} 1.vyřazení@{r['firstelim']:.0%}")


if __name__ == "__main__":
    for n in (2, 3, 4, 5):
        print(fmt(evaluate(BASE, n, 1000)))
