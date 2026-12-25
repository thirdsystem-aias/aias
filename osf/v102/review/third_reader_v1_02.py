"""third_reader_v1_02.py -- the blind reader of the review with rules 2 and 4 of section 3 as they stand since Entry 2 of DEVIATIONS.md.
blind_v1_02.py stays as it was frozen; this file adds to it and isn't blind. Like the blind one, it counts every mention (rules 5 and 6 aren't in it)."""
import re

import blind_v1_02 as Z

NOT_MAKE_UP = "computer computers laptop laptops pc pcs windows macbook macos cheese santa costume costumes".split()
IN_FRONT = "a an the my your his her our their this that every any each new old apple christmas little movie film".split()
GOODS = """lipstick lipsticks foundation foundations concealer powder mascara primer eyeliner liner eyeshadow blush bronzer gloss brush brushes makeup make
cosmetics beauty shade shades range line lineup counter counters product products brand palette formula""".split()


def forms(sp):
    """One capital a word, and the first letter raised."""
    up = lambda w: next((w[:k] + c.upper() + w[k + 1:] for k, c in enumerate(w) if c.isalnum()), w)      # noqa: E731
    return {re.sub(r"[^ -]+", lambda m: up(m[0].lower()), sp), up(sp)}


class Reader(Z.Reader):
    def __init__(self, rivals, extra=()):
        super().__init__(rivals, extra)
        self.common = {(k, sp) for k, rows in self.by.items() for _, sp, _, ev in rows if ev}
        for k, rows in self.by.items():
            listed = {Z.clean(sp) for _, sp, _, _ in rows}
            rows += [(Z.pattern(f), sp, fam, ev) for _, sp, fam, ev in list(rows) for f in forms(Z.clean(sp)) - listed]
            self.by[k] = [(p, (k, sp), fam, ev or sp.lower().replace(".", "") in ("mac", "elf")) for p, sp, fam, ev in rows]

    def _ok(self, t, i, m, sp):
        w = re.match(r"(mac|elf)(?:$|'|s|\.$)", m[0], re.I)
        if w:
            m = re.compile(r"[A-Za-z]{3}(?:'s|s'|s|')?").match(t, i)      # without a point at the end
            line = re.split(r"[.!?;\n]", t[:i])[-1] + m[0] + re.split(r"[.!?;\n]", t[m.end():])[0]
            pre, post = re.search(r"([A-Za-z]+) $", t[:i]), re.match(r"[ -]([A-Za-z]+)", t[m.end():])
            pre, post = pre[1].lower() if pre else "", post[1].lower() if post else ""
            if any(x in NOT_MAKE_UP for x in re.findall(r"\w+", line.lower())) or pre == "big" or post in ("address", "os", "ears", "hat") or t[m.end():].lower().startswith(" on the shelf"):
                return False
            if w[1] != w[1].upper() and (m[0][3:] in ("s", "s'") or post == "app" or pre in IN_FRONT and post not in GOODS):
                return False
        return sp not in self.common or super()._ok(t, i, m, sp[1])

    def families(self, kind, text):
        t = re.sub(r"https?://\S+", " ", re.sub(r"!?\[([^\]\n]*)\]\([^)\n]*\)", r"\1", text))
        return super().families(kind, re.sub("[\u00b7\u2022\u2219\u22c5](?=[A-Za-z])", "\u00b7", t))
