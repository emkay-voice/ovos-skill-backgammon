"""Backgammon: the rules, Emkay's play and the game by voice. Plain Python, no OVOS.

The points are numbered 1 to 24 from your side for both players, as they are
said: your checkers move from 24 down to 1 and off, Emkay's from 1 up to 24
and off. "pts" holds the 26 places: 1-24 are points (positive counts are
yours, negative Emkay's); the bars and the checkers borne off are kept apart.
A move is (from, to): 25 is your bar and 0 your off; for Emkay 0 is its bar
and 25 its off."""
import random

YOU, EMKAY = "you", "emkay"
BAR, OFF = "bar", "off"
LEVELS = ("easy", "normal", "hard")
# of the 36 rolls, how many hit a lone checker at this distance (no blocks counted)
SHOTS = {1: 11, 2: 12, 3: 14, 4: 15, 5: 15, 6: 17, 7: 6, 8: 6, 9: 5, 10: 3, 11: 2, 12: 3, 15: 1, 16: 1, 18: 1, 20: 1, 24: 1}


def start():
    pts = [0] * 26
    for p, n in ((24, 2), (13, 5), (8, 3), (6, 5)):
        pts[p] = n
        pts[25 - p] = -n
    return {"pts": pts, "bar": {YOU: 0, EMKAY: 0}, "off": {YOU: 0, EMKAY: 0}}


def mirror(st):
    """The position seen from the other side: Emkay's checkers become "yours"."""
    pts = [0] * 26
    for p in range(1, 25):
        pts[p] = -st["pts"][25 - p]
    return {"pts": pts, "bar": {YOU: st["bar"][EMKAY], EMKAY: st["bar"][YOU]},
            "off": {YOU: st["off"][EMKAY], EMKAY: st["off"][YOU]}}


def copy(st):
    return {"pts": list(st["pts"]), "bar": dict(st["bar"]), "off": dict(st["off"])}


# --- moves for "you" (Emkay plays on the mirrored position) --------------------------------
def all_home(st):
    return st["bar"][YOU] == 0 and all(st["pts"][p] <= 0 for p in range(7, 25))


def single(st, d):
    """The moves one die allows."""
    pts = st["pts"]
    if st["bar"][YOU]:
        t = 25 - d
        return [(25, t)] if pts[t] >= -1 else []
    out = []
    home = all_home(st)
    for p in range(1, 25):
        if pts[p] <= 0:
            continue
        t = p - d
        if t >= 1:
            if pts[t] >= -1:
                out.append((p, t))
        elif home and (t == 0 or not any(pts[q] > 0 for q in range(p + 1, 7))):
            out.append((p, 0))
    return out


def apply(st, move):
    """The position after one checker's move, and whether it hit."""
    st = copy(st)
    f, t = move
    pts = st["pts"]
    if f == 25:
        st["bar"][YOU] -= 1
    else:
        pts[f] -= 1
    hit = False
    if t == 0:
        st["off"][YOU] += 1
    else:
        if pts[t] == -1:
            pts[t] = 0
            st["bar"][EMKAY] += 1
            hit = True
        pts[t] += 1
    return st, hit


def plays(st, dice):
    """Every legal way to play a roll: (moves, position after). The rules ask for
    as many dice as can be played, and the larger die when only one can be."""
    seqs = {}
    orders = [list(dice) * 2] if dice[0] == dice[1] else [list(dice), list(reversed(dice))]
    best = [0]

    def walk(pos, left, done):
        moved = False
        if left:
            for m in single(pos, left[0]):
                nxt, _ = apply(pos, m)
                walk(nxt, left[1:], done + [(m, left[0])])
                moved = True
        if not moved:
            used = len(done)
            best[0] = max(best[0], used)
            key = (tuple(pos["pts"]), pos["bar"][YOU], pos["bar"][EMKAY], pos["off"][YOU])
            if key not in seqs or len(seqs[key][0]) < used:
                seqs[key] = (done, pos)

    for order in orders:
        walk(st, order, [])
    out = [(d, p) for d, p in seqs.values() if len(d) == best[0]]
    if best[0] == 1 and dice[0] != dice[1]:
        big = max(dice)
        if any(d[0][1] == big for d, _ in out):
            out = [(d, p) for d, p in out if d[0][1] == big]
    return out


def pips(st):
    you = sum(p * n for p, n in enumerate(st["pts"]) if n > 0) + 25 * st["bar"][YOU]
    emkay = sum((25 - p) * -n for p, n in enumerate(st["pts"]) if n < 0) + 25 * st["bar"][EMKAY]
    return you, emkay


def contact(st):
    mine = [p for p in range(1, 25) if st["pts"][p] > 0] + ([25] if st["bar"][YOU] else [])
    theirs = [p for p in range(1, 25) if st["pts"][p] < 0] + ([0] if st["bar"][EMKAY] else [])
    return bool(mine and theirs and max(mine) > min(theirs))


def evaluate(st, level="normal"):
    """How good the position is for "you" (higher is better)."""
    me, them = pips(st)
    score = (them - me) * 1.0 + 12 * st["off"][YOU]
    if not contact(st):
        return score * 2
    pts = st["pts"]
    score += 22 * st["bar"][EMKAY] - 22 * st["bar"][YOU]
    for p in range(1, 25):
        n = pts[p]
        if n >= 2:
            score += 9 if p <= 6 else 6 if p <= 11 else 1
        if n == 1:
            shooters = [q for q in range(0, p) if (q == 0 and st["bar"][EMKAY]) or (q and pts[q] < 0)]
            if shooters:
                hits = max(SHOTS.get(p - q, 0) for q in shooters)
                weight = 0.9 if level == "hard" else 0.6
                score -= weight * hits / 36 * (25 - p + 6)
    # a run of made points (a prime) in front of Emkay's back checkers
    run = best = 0
    for p in range(1, 13):
        run = run + 1 if pts[p] >= 2 else 0
        best = max(best, run)
    score += 4 * best * (1.5 if level == "hard" else 1)
    return score


def choose(st, dice, level="normal", seed=0):
    """Emkay's play for a roll on the position seen from its side ("you" on mirror)."""
    options = plays(st, dice)
    if not options or not options[0][0]:
        return []
    rng = random.Random(seed)
    scored = sorted(options, key=lambda o: -evaluate(o[1], level) + rng.random() * 0.01)
    if level == "easy":
        return rng.choice(scored[:4])[0]
    return scored[0][0]


# --- the game ---------------------------------------------------------------------------
def new_game(level="normal", first=YOU, real=False, seed=None):
    g = start()
    g.update(turn=first, dice=[], left=[], real=real, moves=0, last=None, over=None, gammon=False, prev=None,
             level=level if level in LEVELS else "normal", seed=random.randrange(10 ** 6) if seed is None else seed)
    return g


def state(g):
    return {"pts": list(g["pts"]), "bar": dict(g["bar"]), "off": dict(g["off"])}


def to_you(m):
    """An Emkay move found on the mirrored position, in your numbering (0 = its bar, 25 = its off)."""
    f, t = m
    return 25 - f if f != 25 else 0, 25 - t if t != 0 else 25


def path(st, f, t, left):
    """How one checker goes from f to t with the dice left: [(move, die, hit)], fewest dice first."""
    from itertools import permutations
    for k in range(1, len(left) + 1):
        for perm in sorted(set(permutations(left, k)), reverse=True):
            pos, at, seq = st, f, []
            for d in perm:
                m = next((m for m in single(pos, d) if m[0] == at), None)
                if not m or (m[1] == 0 and t != 0):
                    break
                pos, hit = apply(pos, m)
                seq.append((m, d, hit))
                at = m[1]
                if at == t:
                    break
            if at == t and len(seq) == k:
                return seq
    return None


class Game:
    """A game and the words of the language it is played in."""

    def __init__(self, g, words):
        self.g = g
        self.words = words

    def say(self, key, capital=True, **values):
        text = self.words["say"][key]
        if isinstance(text, list):
            text = random.Random(self.g["moves"]).choice(text)
        text = text.format(**values)
        return text[:1].upper() + text[1:] if capital else text

    def _norm(self, utterance):
        from .spoken_numbers import _normalize
        return f" {_normalize(utterance)} "

    def _said(self, utterance, key):
        from .spoken_numbers import _normalize
        said = self._norm(utterance)
        return any(f" {_normalize(w)} " in said for w in self.words.get(key, []))

    def listing(self, items):
        items = [str(i) for i in items]
        if not items:
            return self.say("none", capital=False)
        if len(items) == 1:
            return items[0]
        return self.say("list", capital=False, items=", ".join(items[:-1]), last=items[-1])

    def rng(self):
        return random.Random(self.g["seed"] * 1000 + self.g["moves"])

    def numbers(self, text, top):
        from .spoken_numbers import numbers_in
        return [n for n in numbers_in(text, self.words.get("lang", "en"), top=top) if 0 <= n <= top]

    def tokens(self, utterance):
        """Points, the bar (25) and off (0) in the order said: "bar to 22", "6 off", "13 7 13 9"."""
        from .spoken_numbers import _normalize
        said = self._norm(utterance)
        for kind, value in ((BAR, " 25 "), (OFF, " 0 ")):
            for w in sorted(self.words.get(kind, []), key=len, reverse=True):
                said = said.replace(f" {_normalize(w)} ", value)
        return self.numbers(said, 25)

    def point(self, p, who):
        """A place said aloud: a point number, the bar, or off."""
        if (who == YOU and p == 25) or (who == EMKAY and p == 0):
            return self.say("the_bar", capital=False)
        if (who == YOU and p == 0) or (who == EMKAY and p == 25):
            return self.say("off", capital=False)
        return str(p)

    def moves_text(self, who, moves, capital=True):
        parts = [self.say("move", capital=False, frm=self.point(f, who), to=self.point(t, who)) for f, t in moves]
        text = self.listing(parts)
        return text[:1].upper() + text[1:] if capital else text

    def dice_text(self, dice):
        if dice[0] == dice[1]:
            return self.say("doubles", a=dice[0], capital=False)
        return self.say("dice_pair", a=dice[0], b=dice[1], capital=False)

    def status(self):
        g = self.g
        you, me = pips(state(g))
        text = self.say("status", you=you, me=me)
        if g["off"][YOU] or g["off"][EMKAY]:
            text += " " + self.say("borne_off", you=g["off"][YOU], me=g["off"][EMKAY])
        return text

    def prompt(self):
        g = self.g
        if g["left"]:
            return self.say("your_move", dice=self.listing(sorted(g["left"], reverse=True)))
        return self.say("your_roll_real" if g["real"] else "your_roll")

    def _won(self, who):
        g = self.g
        g["over"] = "won" if who == YOU else "lost"
        g["gammon"] = g["off"][EMKAY if who == YOU else YOU] == 0
        return self.say(("you_win" if who == YOU else "i_win") + ("_gammon" if g["gammon"] else ""))

    def _set(self, st):
        g = self.g
        g["pts"], g["bar"], g["off"] = list(st["pts"]), dict(st["bar"]), dict(st["off"])

    def emkay_turn(self):
        g = self.g
        r = self.rng()
        dice = [r.randint(1, 6), r.randint(1, 6)]
        g["moves"] += 1
        side = mirror(state(g))
        seq = choose(side, dice, g["level"], g["seed"] + g["moves"])
        text = self.say("i_roll", dice=self.dice_text(dice))
        g["dice"], g["left"], g["turn"] = [], [], YOU
        if not seq:
            g["last"] = {"who": EMKAY, "dice": dice, "moves": [], "hits": []}
            return text + " " + self.say("i_cannot") + " " + self.prompt()
        moves, hits = [], []
        for m, _ in seq:
            side, hit = apply(side, m)
            moves.append(to_you(m))
            if hit:
                hits.append(to_you(m)[1])
        self._set(mirror(side))
        g["last"] = {"who": EMKAY, "dice": dice, "moves": moves, "hits": hits}
        text += " " + self.moves_text(EMKAY, moves, capital=False) + "."
        for h in hits:
            text += " " + self.say("i_hit", point=h)
        if g["off"][EMKAY] == 15:
            return text + " " + self._won(EMKAY)
        return text + " " + self.prompt()

    def describe(self):
        g = self.g
        if g["over"]:
            return self.status()
        if g["moves"] == 0:
            intro = self.say("intro_real" if g["real"] else "intro_rules")
            if g["turn"] == EMKAY:
                return intro + " " + self.say("i_start") + " " + self.emkay_turn()
            return intro + " " + self.prompt()
        if g["turn"] == EMKAY:
            return self.emkay_turn()
        last = g["last"]
        if last and last["who"] == EMKAY and not g["dice"]:
            text = self.say("i_rolled", dice=self.dice_text(last["dice"]))
            if last["moves"]:
                text += " " + self.moves_text(EMKAY, last["moves"], capital=False) + "."
            return text + " " + self.prompt()
        return self.prompt()

    def can_move(self):
        st = state(self.g)
        return any(single(st, d) for d in set(self.g["left"]))

    def _start_roll(self, dice):
        g = self.g
        g["dice"] = list(dice)
        g["left"] = list(dice) * (2 if dice[0] == dice[1] else 1)
        g["moves"] += 1
        g["prev"] = {"pts": list(g["pts"]), "bar": dict(g["bar"]), "off": dict(g["off"]), "left": list(g["left"])}
        text = self.say("you_rolled", dice=self.dice_text(dice))
        if not self.can_move():
            g["dice"], g["left"], g["turn"] = [], [], EMKAY
            return text + " " + self.say("you_cannot") + " " + self.emkay_turn()
        return text + " " + self.prompt()

    def handle(self, utterance):
        g = self.g
        if self._said(utterance, "help"):
            return self.say("help_real" if g["real"] else "help")
        if self._said(utterance, "status_q"):
            return self.status() + " " + self.prompt()
        if self._said(utterance, "repeat"):
            return self.describe()
        if self._said(utterance, "undo"):
            prev = g.get("prev")
            if not g["left"] and not g["dice"] or not prev or prev["left"] == g["left"]:
                return self.say("nothing_to_undo")
            self._set(prev)
            g["left"] = list(prev["left"])
            return self.say("undone") + " " + self.prompt()
        if not g["dice"]:  # the roll: Emkay's dice, or two real ones said
            n = [x for x in self.numbers(utterance, 6) if x >= 1]
            if len(n) >= 2:
                return self._start_roll(n[:2])
            if self._said(utterance, "roll") and not g["real"]:
                r = self.rng()
                return self._start_roll([r.randint(1, 6), r.randint(1, 6)])
            if g["real"] and len(n) == 1:
                return self.say("two_dice")
            return self.say("say_roll_real" if g["real"] else "say_roll")
        if self._said(utterance, "hint"):
            left = g["left"]
            dice = left[:2] if len(left) >= 2 else [left[0], 0]
            options = [o for o in plays(state(g), dice) if o[0]] if dice[1] else []
            if not dice[1]:
                options = [([(m, left[0])], apply(state(g), m)[0]) for m in single(state(g), left[0])]
            if options:
                best = max(options, key=lambda o: evaluate(o[1]))[0]
                return self.say("hint", moves=self.moves_text(YOU, [m for m, _ in best]))
        toks = self.tokens(utterance)
        # "move a checker from 13 to 7": start at the first place one of yours can leave
        while len(toks) > 1 and len(toks) % 2 and toks[0] != 25 and not (1 <= toks[0] <= 24 and g["pts"][toks[0]] > 0):
            toks = toks[1:]
        if len(toks) == 1 and 1 <= toks[0] <= 24:
            p = toks[0]
            st = state(g)
            ends = sorted({m[1] for d in set(g["left"]) for m in single(st, d) if m[0] == p}, reverse=True)
            if g["pts"][p] <= 0 or not ends:
                return self.say("cannot_from", frm=p)
            return self.say("can_go", frm=p, to=self.listing(self.point(e, YOU) for e in ends))
        if len(toks) < 2:
            return self.say("say_move")
        done, hits, reply = [], [], None
        for k in range(0, len(toks) - 1, 2):
            f, t = toks[k], toks[k + 1]
            if not g["left"]:
                break
            if f != 25 and g["bar"][YOU]:
                reply = self.say("bar_first")
                break
            if f != 25 and not (1 <= f <= 24 and g["pts"][f] > 0):
                reply = self.say("no_checker", frm=self.point(f, YOU))
                break
            seq = path(state(g), f, t, g["left"])
            if not seq:
                reply = self.say("illegal", frm=self.point(f, YOU), to=self.point(t, YOU),
                                 dice=self.listing(sorted(g["left"], reverse=True)))
                break
            st = state(g)
            for m, d, hit in seq:
                st, _ = apply(st, m)
                g["left"].remove(d)
                if hit:
                    hits.append(m[1])
            self._set(st)
            done.append((f, t))
        g["moves"] += 1
        text = (self.moves_text(YOU, done) + ". ") if done else ""
        for h in hits:
            text += self.say("you_hit", point=h) + " "
        if g["off"][YOU] == 15:
            return text + self._won(YOU)
        if reply:
            return text + reply
        if g["left"] and self.can_move():
            return text + self.prompt()
        g["dice"], g["left"], g["turn"] = [], [], EMKAY
        return text + self.emkay_turn()
