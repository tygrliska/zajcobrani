"""Zajcobraní – simulátor pravidel.

Výklad nejasných míst (parametry v RULES):
- PRAVÁ/LEVÁ nastaví směr (ne přepne). Když už směr platí, karta nemá efekt.
- DOMU leží před hráčem; ruka je do jeho dalšího tahu o 1 menší. Na začátku
  dalšího tahu ji odhodí, dobere a normálně hraje.
- STROM: další hráč buď zahraje STROM (tím STROM jde dál), nebo vynechá tah.
- ČUMÍ: útočník volí souseda (další/předchozí). Lze zahrát víc ČUMÍ najednou.
  Oběť může každé ČUMÍ zablokovat ŤAPŤAP. Bez bloku: MAX-1, odhodí 1 kartu, nedobírá.
- ZÁDA: libovolný nechráněný hráč, karta naslepo; oběť MAX-1, útočník MAX+1.
- ŤAPŤAP na vlastním tahu lze zahrát jako prázdnou kartu.
- Hráč s MAX 0 je vyřazen.
"""
import random
from collections import Counter

CARDS = ["PRAVA", "LEVA", "DOMU", "STROM", "CUMI", "TAPTAP", "ZADA"]
BASE = {"PRAVA": 7, "LEVA": 7, "DOMU": 5, "STROM": 6, "CUMI": 3, "TAPTAP": 2, "ZADA": 1}

RULES = dict(start_max=5, multi_cumi=True, turn_cap=600, domu_draw=False)


class Game:
    def __init__(self, n, deck_counts, strategies, rng, rules=RULES):
        self.n, self.rng, self.R = n, rng, rules
        self.deck = [c for c, k in deck_counts.items() for _ in range(k)]
        rng.shuffle(self.deck)
        self.discard = []
        self.maxk = [rules["start_max"]] * n
        self.hand = [[] for _ in range(n)]
        self.domu = [False] * n
        self.alive = [True] * n
        self.tree = [False] * n
        self.dir = 1
        self.strat = strategies
        self.stats = Counter()
        self.elim_turn = {}
        for p in range(n):
            for _ in range(rules["start_max"]):
                self.draw(p)

    # --- utility
    def draw(self, p):
        if not self.deck:
            if not self.discard:
                return
            self.deck = self.discard
            self.discard = []
            self.rng.shuffle(self.deck)
            self.stats["reshuffles"] += 1
        self.hand[p].append(self.deck.pop())

    def nxt(self, p, d=None):
        d = self.dir if d is None else d
        q = p
        for _ in range(self.n):
            q = (q + d) % self.n
            if self.alive[q]:
                return q
        return p

    def living(self):
        return [p for p in range(self.n) if self.alive[p]]

    def damage(self, v, turn):
        self.maxk[v] -= 1
        if self.maxk[v] <= 0:
            self.eliminate(v, turn)
            return
        if self.hand[v]:
            c = self.strat[v].discard_choice(self, v)
            self.hand[v].remove(c)
            self.discard.append(c)

    def eliminate(self, v, turn):
        self.alive[v] = False
        self.discard += self.hand[v]
        self.hand[v] = []
        if self.domu[v]:
            self.discard.append("DOMU")
            self.domu[v] = False
        self.tree[v] = False
        self.elim_turn[v] = turn

    # --- turn
    def turn(self, p, t):
        S = self.stats
        if self.domu[p]:
            self.domu[p] = False
            self.discard.append("DOMU")
            self.draw(p)
        if self.tree[p]:
            self.tree[p] = False
            if "STROM" in self.hand[p] and self.strat[p].answer_tree(self, p):
                S["tree_answered"] += 1
                self.play_strom(p)
                self.hand[p].remove("STROM")
                self.discard.append("STROM")
                self.draw(p)
            else:
                S["skipped"] += 1
            return
        if not self.hand[p]:
            S["empty_hand"] += 1
            self.draw(p)
            return
        card, extra = self.strat[p].choose(self, p)
        S["play_" + card] += 1
        if card in ("PRAVA", "LEVA"):
            nd = 1 if card == "PRAVA" else -1
            if nd == self.dir:
                S["dud"] += 1
            self.dir = nd
            self._done(p, [card])
        elif card == "DOMU":
            self.hand[p].remove("DOMU")
            self.domu[p] = True  # no draw now
            if self.R.get('domu_draw'):
                self.draw(p)
        elif card == "STROM":
            self.play_strom(p)
            self._done(p, [card])
        elif card == "TAPTAP":
            S["dud"] += 1
            self._done(p, [card])
        elif card == "CUMI":
            k = self.hand[p].count("CUMI") if self.R["multi_cumi"] else 1
            k = min(k, extra.get("count", k))
            played = []
            for _ in range(k):
                targets = [q for q in sorted({self.nxt(p, 1), self.nxt(p, -1)}) if q != p and self.alive[q] and not self.domu[q]]
                self.hand[p].remove("CUMI")
                played.append("CUMI")
                if not targets:
                    S["dud"] += 1
                    continue
                v = self.strat[p].cumi_target(self, p, targets)
                if "TAPTAP" in self.hand[v] and self.strat[v].use_taptap(self, v):
                    self.hand[v].remove("TAPTAP")
                    self.discard.append("TAPTAP")
                    self.draw(v)
                    S["blocked"] += 1
                else:
                    S["hits"] += 1
                    self.damage(v, t)
            self.discard += played
            for _ in played:
                self.draw(p)
        elif card == "ZADA":
            targets = [q for q in self.living() if q != p and not self.domu[q] and self.hand[q]]
            self.hand[p].remove("ZADA")
            self.discard.append("ZADA")
            if targets:
                v = self.strat[p].zada_target(self, p, targets)
                stolen = self.rng.choice(self.hand[v])
                self.hand[v].remove(stolen)
                self.hand[p].append(stolen)
                self.maxk[p] += 1
                self.maxk[v] -= 1
                S["steals"] += 1
                if self.maxk[v] <= 0:
                    self.eliminate(v, t)
            else:
                S["dud"] += 1
            self.draw(p)

    def _done(self, p, cards):
        for c in cards:
            self.hand[p].remove(c)
            self.discard.append(c)
            self.draw(p)

    def play_strom(self, p):
        q = self.nxt(p)
        if q == p:
            return
        if self.domu[q]:
            self.stats["dud"] += 1
            return
        self.tree[q] = True

    def run(self, first=0):
        p, t = first, 0
        while len(self.living()) > 1 and t < self.R["turn_cap"]:
            self.turn(p, t)
            t += 1
            if len(self.living()) <= 1:
                break
            p = self.nxt(p)
        liv = self.living()
        winner = liv[0] if len(liv) == 1 else None
        return winner, t


# ---------- strategie
VALUE = {"TAPTAP": 6, "CUMI": 7, "ZADA": 7, "DOMU": 4, "STROM": 5, "PRAVA": 1, "LEVA": 1}


class RandomAI:
    def __init__(self, rng):
        self.rng = rng

    def choose(self, g, p):
        return self.rng.choice(g.hand[p]), {}

    def answer_tree(self, g, p):
        return self.rng.random() < 0.5

    def cumi_target(self, g, p, t):
        return self.rng.choice(t)

    def zada_target(self, g, p, t):
        return self.rng.choice(t)

    def use_taptap(self, g, v):
        return True

    def discard_choice(self, g, v):
        return self.rng.choice(g.hand[v])


class SmartAI(RandomAI):
    def choose(self, g, p):
        h = g.hand[p]
        if "CUMI" in h:
            return "CUMI", {}
        if "ZADA" in h:
            return "ZADA", {}
        # chránit se, když je MAX nízké nebo nemám ŤAPŤAP
        if "DOMU" in h and (g.maxk[p] <= 2 or "TAPTAP" not in h) and self.rng.random() < 0.5:
            return "DOMU", {}
        if "STROM" in h and h.count("STROM") >= 2:
            return "STROM", {}
        for c in ("PRAVA", "LEVA"):
            if c in h:
                # zvol směr, aby STROM a tah šly na nejslabšího
                other = "LEVA" if c == "PRAVA" else "PRAVA"
                if other in h:
                    a, b = g.nxt(p, 1), g.nxt(p, -1)
                    want = "PRAVA" if g.maxk[a] <= g.maxk[b] else "LEVA"
                    return want, {}
                return c, {}
        if "STROM" in h:
            return "STROM", {}
        if "DOMU" in h:
            return "DOMU", {}
        return h[0], {}

    def answer_tree(self, g, p):
        return True

    def cumi_target(self, g, p, t):
        t = list(t); self.rng.shuffle(t)
        return min(t, key=lambda q: g.maxk[q])

    def zada_target(self, g, p, t):
        t = list(t); self.rng.shuffle(t)
        return min(t, key=lambda q: g.maxk[q])

    def discard_choice(self, g, v):
        return min(g.hand[v], key=lambda c: VALUE[c])


def play(n, deck, strat="smart", seed=0, rules=RULES, first=None):
    rng = random.Random(seed)
    if strat == "smart":
        S = [SmartAI(rng) for _ in range(n)]
    elif strat == "random":
        S = [RandomAI(rng) for _ in range(n)]
    else:  # mixed: hráč 0 chytrý, ostatní náhodní
        S = [SmartAI(rng)] + [RandomAI(rng) for _ in range(n - 1)]
    g = Game(n, deck, S, rng, rules)
    f = rng.randrange(n) if first is None else first
    w, t = g.run(f)
    return g, w, t, f
