# Motore "storie" GlowTech: video 9:16 narrativi (aggancio emotivo -> problema -> Nova -> CTA).
# Uso: python3 storie.py stills N   |   python3 storie.py render N   (N = numero video, es. 16)
import cairocffi as cairo, math, subprocess, sys, os, wave, struct
from storie_specs import SPECS

W, H, FPS = 1080, 1920, 30
BLUE = (0.25, 0.52, 1.0); VIOLET = (0.58, 0.36, 0.98); RED = (1.0, 0.36, 0.43); GREEN = (0.15, 0.78, 0.4)
FONT = "Inter"

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eback(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def prog(t, s, d): return clamp((t - s) / d)

BG = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
_c = cairo.Context(BG); _c.set_source_rgb(0.027, 0.031, 0.075); _c.paint()
for (x, y, r, col, a) in [(150, 350, 900, BLUE, 0.22), (980, 1500, 1000, VIOLET, 0.22), (540, 1000, 700, (0.35, 0.3, 0.9), 0.08)]:
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    _c.set_source(g); _c.paint()

def grad(x0, y0, x1, y1, a=1.0):
    g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgba(0, *BLUE, a); g.add_color_stop_rgba(1, *VIOLET, a); return g

def rrect(c, x, y, w, h, r):
    r = min(r, h / 2, w / 2); c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()

def font(c, size, bold=False):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
def tw(c, s): return c.text_extents(s)[4]

def text(c, s, x, y, size, col=(1, 1, 1), a=1.0, bold=False, align="l", source=None):
    font(c, size, bold); w = tw(c, s)
    if align == "c": x -= w / 2
    elif align == "r": x -= w
    c.move_to(x, y)
    if source is not None:
        c.push_group(); c.text_path(s); c.set_source(source); c.fill(); c.pop_group_to_source(); c.paint_with_alpha(a)
    else:
        c.set_source_rgba(*col, a); c.show_text(s)
    return w

def wrap(c, s, size, maxw, bold=False):
    font(c, size, bold); lines, cur = [], ""
    for wd in s.split():
        t = (cur + " " + wd).strip()
        if tw(c, t) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

def glass(c, x, y, w, h, r, a=1.0, fill=0.09, stroke=0.16):
    rrect(c, x, y, w, h, r); c.set_source_rgba(1, 1, 1, fill * a); c.fill_preserve()
    c.set_line_width(2); c.set_source_rgba(1, 1, 1, stroke * a); c.stroke()

def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()

# ---------- didascalie (livello comune a tutte le scene) ----------
def draw_caps(c, t, caps):
    for cp in caps:
        at = cp["at"]; until = cp.get("until")
        if t < at or (until is not None and t > until + 0.25): continue
        a = eo(prog(t, at, 0.4)); rise = 30 * (1 - a)
        if until is not None: a *= 1 - eo(prog(t, until, 0.25))
        size = cp.get("size", 70); lh = size * 1.18; lines = cp["lines"]; st = cp.get("st", "w")
        y0 = cp.get("y", 1480) - (len(lines) - 1) * lh / 2 + rise
        for i, ln in enumerate(lines):
            s = st[i] if i < len(st) else st[-1]; y = y0 + i * lh
            if s == "g":
                font(c, size, True); w = tw(c, ln)
                text(c, ln, W / 2, y, size, bold=True, align="c", a=a, source=grad(W / 2 - w / 2, y - size, W / 2 + w / 2, y))
            elif s == "r": text(c, ln, W / 2, y, size, col=RED, a=a, bold=True, align="c")
            elif s == "n": text(c, ln, W / 2, y, size, a=0.72 * a, bold=False, align="c")
            else: text(c, ln, W / 2, y, size, a=a, bold=True, align="c")

# ---------- scene ----------
def sc_beats(c, t, p): pass

def sc_lock(c, t, p):
    a = eo(t / 0.4); na = p.get("notif_at", 0.35)
    text(c, p.get("date", ""), W / 2, 400, 44, a=0.7 * a, align="c")
    text(c, p["time"], W / 2, 600, 220, a=a, bold=True, align="c")
    if t >= na:
        pp = eback(prog(t, na, 0.55)); y = -260 + 1020 * pp
        x = 80 + (7 * math.sin(t * 90) * clamp(1 - (t - na) / 0.6) if t > na + 0.25 else 0)
        notif(c, x, y, p.get("app", "WhatsApp"), p["from"], p["msg"])

def notif(c, x, y, app, frm, msg, a=1.0):
    c.push_group()
    glass(c, x, y, 920, 230, 48, fill=0.13, stroke=0.2)
    rrect(c, x + 36, y + 36, 64, 64, 18); c.set_source_rgb(*(GREEN if app == "WhatsApp" else (0.3, 0.75, 0.35) if app == "Telefono" else BLUE)); c.fill()
    text(c, app, x + 120, y + 80, 34, a=0.65); text(c, "ora", x + 880, y + 80, 32, a=0.55, align="r")
    text(c, frm, x + 40, y + 150, 42, bold=True)
    m = msg; font(c, 36)
    if tw(c, m) > 840:
        while tw(c, m + "…") > 840: m = m[:-1]
        m = m.rstrip() + "…"
    text(c, m, x + 40, y + 200, 36, a=0.9)
    c.pop_group_to_source(); c.paint_with_alpha(a)

def sc_stack(c, t, p):
    items = [it for it in p["items"] if t >= it[0]]
    top = p.get("top", 300); step = 250; n = len(items)
    for i, it in enumerate(items):
        shift = sum(eo(prog(t, j[0], 0.4)) for j in items[i + 1:])
        enter = 1 - eback(prog(t, it[0], 0.45))
        y = top + step * shift - (top + 260) * enter
        a = clamp(4 - shift)
        if y < 1450 and a > 0: notif(c, 80, y, it[1], it[2], it[3], a=a)
    if n:
        e = eback(prog(t, p["items"][0][0], 0.3))
        rrect(c, 900, top - 40, 110, 70, 35); c.set_source_rgba(*RED, clamp(e)); c.fill()
        text(c, str(n), 955, top + 10, 42, bold=True, align="c", a=clamp(e))

def sc_clock(c, t, p):
    def mins(s): h, m = s.split(":"); return int(h) * 60 + int(m)
    s0, s1 = mins(p["from"]), mins(p["to"])
    if s1 < s0: s1 += 24 * 60
    k = eo(prog(t, 0.3, 1.6)); m = int(s0 + (s1 - s0) * k) % (24 * 60)
    b = eo(prog(t, 0.2, 0.3))
    text(c, f"{m // 60:02d}:{m % 60:02d}", W / 2, 800, 200, a=b, bold=True, align="c")
    glass(c, 110, 900, 860, 190, 40, a=b, fill=0.1)
    text(c, p["msg"], 150, 975, 38, a=0.92 * b)
    text(c, p.get("status", "Nessuna risposta"), 150, 1040, 32, col=RED, a=0.9 * b, bold=True)

def bubble(c, x, y, side, lines, stamp, kind, size, pad, lh, bw, bh, a):
    c.push_group()
    rrect(c, x, y, bw, bh, 34)
    if side == "l": c.set_source_rgba(1, 1, 1, 0.11)
    else: c.set_source(grad(x, y, x + bw, y + bh))
    c.fill()
    if kind == "voice":
        c.set_source_rgba(1, 1, 1, 0.95); c.move_to(x + 40, y + 40); c.line_to(x + 40, y + 90); c.line_to(x + 80, y + 65); c.close_path(); c.fill()
        for i in range(26):
            hh = 10 + 34 * abs(math.sin(i * 1.7) * math.cos(i * 0.6))
            rrect(c, x + 110 + i * 15, y + 65 - hh / 2, 7, hh, 3); c.set_source_rgba(1, 1, 1, 0.75); c.fill()
        text(c, lines[0], x + 40, y + bh - 22, 26, a=0.7)
    elif kind == "photo":
        g = cairo.LinearGradient(x, y, x + bw, y + bh)
        g.add_color_stop_rgb(0, 0.85, 0.7, 0.45); g.add_color_stop_rgb(1, 0.95, 0.88, 0.7)
        rrect(c, x + 14, y + 14, bw - 28, bh - 60, 26); c.set_source(g); c.fill()
        # sagoma stilizzata di capelli
        c.set_source_rgba(1, 1, 1, 0.35); c.arc(x + bw / 2, y + 150, 70, math.pi, 2 * math.pi); c.fill()
        c.rectangle(x + bw / 2 - 70, y + 150, 140, 120); c.fill()
        text(c, "Foto", x + 30, y + bh - 20, 26, a=0.7)
    else:
        for i, l in enumerate(lines): text(c, l, x + pad, y + pad + 34 + i * lh, size)
    if stamp: text(c, stamp, x + bw - pad + 6, y + bh - 22, 26, a=0.6, align="r")
    c.pop_group_to_source(); c.paint_with_alpha(a)

def sc_chat(c, t, p):
    msgs = p["msgs"]; typing = p.get("typing", [])
    size, maxw, pad, lh = 38, 600, 34, 50
    # layout di tutti i messaggi visibili
    blocks = []
    for m in msgs:
        at, side, s = m[0], m[1], m[2]; stamp = m[3] if len(m) > 3 else ""; kind = m[4] if len(m) > 4 else "text"
        if t < at: break
        if kind == "voice": lines, bw, bh = [s], 560, 150
        elif kind == "photo": lines, bw, bh = [s], 420, 380
        else:
            lines = wrap(c, s, size, maxw); font(c, size)
            bw = max(max(tw(c, l) for l in lines) + pad * 2, 260); bh = len(lines) * lh + pad * 2 + 30
        extra = 110 if kind == "btn" else 0
        blocks.append([at, side, lines, stamp, kind, bw, bh, extra])
    tot = sum(b[6] + b[7] + 26 for b in blocks)
    ty = [b for b in typing if b[0] <= t < b[1]]
    if ty: tot += 116
    limit = p.get("bottom", 1340) - 440
    # scorrimento morbido quando la chat supera lo spazio
    over = max(0, tot - limit)
    c.save(); c.rectangle(0, 410, W, H); c.clip()
    y = 440 - over
    for (at, side, lines, stamp, kind, bw, bh, extra) in blocks:
        pp = eo(prog(t, at, 0.35)); x = 80 if side == "l" else W - 80 - bw; dy = 40 * (1 - pp)
        bubble(c, x, y + dy, side, lines, stamp, kind, size, pad, lh, bw, bh, pp)
        if kind == "btn":
            for j, lab in enumerate(p.get("buttons", ["CONFERMO", "NON CONFERMO"])):
                bx = x + j * (bw / 2 + 6); bwd = bw / 2 - 6
                rrect(c, bx, y + dy + bh + 14, bwd, 84, 28); c.set_source_rgba(1, 1, 1, 0.12 * pp); c.fill()
                text(c, lab, bx + bwd / 2, y + dy + bh + 68, 30, col=(0.65, 0.75, 1), a=pp, bold=True, align="c")
        y += bh + extra + 26
    for a, b in ty:
        bw, bh = 170, 90; x = W - 80 - bw
        rrect(c, x, y, bw, bh, 34); c.set_source(grad(x, y, x + bw, y + bh, 0.55)); c.fill()
        for i in range(3):
            o = -10 * max(0, math.sin((t - a) * 7 - i * 0.8))
            c.set_source_rgba(1, 1, 1, 0.9); c.arc(x + 50 + i * 35, y + 45 + o, 9, 0, 2 * math.pi); c.fill()
    c.restore()
    # intestazione sopra
    c.set_source_surface(BG); c.rectangle(0, 0, W, 410); c.fill()
    glass(c, 60, 250, 960, 140, 40, fill=0.08)
    c.set_source(grad(100, 280, 180, 360)); c.arc(140, 320, 42, 0, 2 * math.pi); c.fill()
    text(c, "N", 140, 337, 46, bold=True, align="c")
    text(c, p.get("title", "Il tuo salone"), 210, 312, 40, bold=True)
    text(c, "Nova sta scrivendo..." if ty else p.get("sub", "risponde Nova · 24/7"), 210, 360, 30,
         col=(0.6, 0.7, 1.0) if ty else (1, 1, 1), a=0.85 if ty else 0.55)

def sc_agenda(c, t, p):
    a = eo(t / 0.3); h0, h1 = p.get("hours", (9, 17))
    text(c, "Agenda", 90, 330, 34, a=0.55 * a); text(c, p["date"], 90, 400, 56, bold=True, a=a)
    top = 470; rowh = min(220, 900 / (h1 - h0))
    for i, h in enumerate(range(h0, h1 + 1)):
        yy = top + i * rowh
        text(c, f"{h:02d}:00", 90, yy + 12, 28, a=0.45 * a)
        c.set_source_rgba(1, 1, 1, 0.08 * a); c.rectangle(210, yy, 790, 2); c.fill()
    def geom(b0, b1, col):
        y0 = top + (b0 - h0) * rowh + 6; hh = (b1 - b0) * rowh - 10
        if col == 0: return 230, y0, 760, hh
        return (230 if col == 1 else 620), y0, 370, hh
    for b in p.get("blocks", []):
        x, y0, w, hh = geom(b[0], b[1], b[3] if len(b) > 3 else 0)
        rrect(c, x, y0, w, hh, 22); c.set_source_rgba(1, 1, 1, 0.07 * a); c.fill()
        if len(b) > 4:  # tempo di posa (inizio, fine)
            _, py0, _, phh = geom(b[4][0], b[4][1], 0)
            c.save(); rrect(c, x, py0, w, phh, 16); c.clip()
            c.set_source_rgba(0.6, 0.7, 1, 0.12 * a); c.paint()
            c.set_line_width(3); c.set_source_rgba(0.6, 0.7, 1, 0.18 * a)
            for k in range(-20, 40): c.move_to(x + k * 30, py0); c.line_to(x + k * 30 + phh, py0 + phh)
            c.stroke(); c.restore()
            text(c, "in posa", x + w - 24, py0 + 40, 28, col=(0.7, 0.8, 1), a=0.8 * a, align="r")
        text(c, b[2], x + 26, y0 + 48, 32, a=0.6 * a)
    for nb in p.get("new", []):
        at, b0, b1, label, badge = nb[:5]; col = nb[5] if len(nb) > 5 else 0
        if t < at: continue
        pp = eback(prog(t, at, 0.6)); x, y0, w, hh = geom(b0, b1, col); x = x + 700 * (1 - pp)
        glow(c, x + w / 2, y0 + hh / 2, 380, VIOLET, 0.3 * clamp(pp))
        rrect(c, x, y0, w, hh, 22); c.set_source(grad(x, y0, x + w, y0 + hh)); c.fill()
        sz = 34 if w > 500 else 30
        text(c, label, x + 26, y0 + min(46, hh / 2 + 6) if hh < 80 else y0 + 46, sz, bold=True)
        if hh >= 80: text(c, badge, x + 26, y0 + 86, 25 if w > 500 else 23, a=0.88)

def sc_compare(c, t, p):
    la, va, sa = p["a"]; lb, vb, sb = p["b"]; atb = p.get("at_b", 1.2)
    pp = eo(prog(t, 0.1, 0.4)); yo = 40 * (1 - pp)
    c.push_group(); glass(c, 90, 420 + yo, 900, 360, 44, fill=0.07)
    text(c, la, 140, 510 + yo, 42, a=0.6); text(c, va, 140, 630 + yo, 96, bold=True, a=0.85); text(c, sa, 140, 720 + yo, 40, a=0.6)
    c.pop_group_to_source(); c.paint_with_alpha(pp)
    if t > atb:
        q = eo(prog(t, atb, 0.45)); yo = 40 * (1 - q)
        c.push_group(); glow(c, 540, 1010 + yo, 560, VIOLET, 0.3)
        rrect(c, 90, 830 + yo, 900, 360, 44); c.set_source_rgba(1, 1, 1, 0.08); c.fill_preserve()
        c.set_line_width(4); c.set_source(grad(90, 830, 990, 1190)); c.stroke()
        text(c, lb, 140, 920 + yo, 42, a=0.85); text(c, vb, 140, 1040 + yo, 110, bold=True, source=grad(140, 960, 760, 1060))
        text(c, sb, 140, 1130 + yo, 40, a=0.9)
        c.pop_group_to_source(); c.paint_with_alpha(q)

def fmt_num(v):
    s = f"{int(round(v)):,}".replace(",", "."); return s

def sc_count(c, t, p):
    items = p["items"]; top = p.get("top", 420); step = p.get("step", 340)
    for i, it in enumerate(items):
        at, label, v0, v1, unit, sub, style = it
        if t < at: continue
        q = eo(prog(t, at, 0.4)); v = v0 + (v1 - v0) * eo(prog(t, at + 0.1, 1.0)); y = top + i * step + 30 * (1 - q)
        c.push_group()
        if style == "g":
            glow(c, 540, y + 150, 520, VIOLET, 0.25)
            rrect(c, 90, y, 900, 300, 44); c.set_source_rgba(1, 1, 1, 0.08); c.fill_preserve(); c.set_line_width(4); c.set_source(grad(90, y, 990, y + 300)); c.stroke()
        else: glass(c, 90, y, 900, 300, 44, fill=0.07)
        text(c, label, 140, y + 80, 40, a=0.7)
        num = fmt_num(v); font(c, 110, True); nw = tw(c, num)
        if style == "g": text(c, num, 140, y + 200, 110, bold=True, source=grad(140, y + 100, 140 + nw, y + 200))
        elif style == "r": text(c, num, 140, y + 200, 110, bold=True, col=RED)
        else: text(c, num, 140, y + 200, 110, bold=True, a=0.9)
        text(c, unit, 140 + nw + 24, y + 200, 46, a=0.8, bold=True)
        text(c, sub, 140, y + 262, 32, a=0.55)
        c.pop_group_to_source(); c.paint_with_alpha(q)

def sc_check(c, t, p):
    items = p["items"]; top = p.get("top", 440); step = p.get("step", 150); strike = p.get("strike", False)
    if p.get("title"):
        a = eo(t / 0.4); text(c, p["title"], W / 2, 340, 54, bold=True, align="c", a=a)
    for i, (at, s) in enumerate(items):
        if t < at: continue
        q = eo(prog(t, at, 0.35)); y = top + i * step; x = 90 + 40 * (1 - q)
        c.push_group(); glass(c, x, y, 900, 120, 36, fill=0.08)
        ck = eback(prog(t, at + 0.2, 0.35))
        c.set_source(grad(x + 30, y + 30, x + 90, y + 90)); c.arc(x + 70, y + 60, 32 * clamp(ck, 0, 1.2), 0, 2 * math.pi); c.fill()
        if ck > 0.3:
            c.set_source_rgba(1, 1, 1, 1); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(x + 56, y + 61); c.line_to(x + 67, y + 72); c.line_to(x + 86, y + 50); c.stroke()
        w = text(c, s, x + 130, y + 73, 38, a=0.92)
        if strike:
            sk = eo(prog(t, at + 0.35, 0.35))
            c.set_source_rgba(*RED, 0.9); c.set_line_width(5); c.move_to(x + 125, y + 60); c.line_to(x + 125 + (w + 10) * sk, y + 60); c.stroke()
        c.pop_group_to_source(); c.paint_with_alpha(q)

def sc_call(c, t, p):
    ring = p.get("ring", 2.2)
    a = eo(t / 0.3)
    cx, cy = W / 2, 520
    if t < ring:
        for k in range(3):
            ph = ((t * 1.2) + k / 3) % 1
            c.set_source_rgba(1, 1, 1, 0.25 * (1 - ph) * a); c.set_line_width(4); c.arc(cx, cy, 110 + 160 * ph, 0, 2 * math.pi); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.14 * a); c.arc(cx, cy, 110, 0, 2 * math.pi); c.fill()
        text(c, p.get("initial", "?"), cx, cy + 30, 90, bold=True, align="c", a=a)
        text(c, p["name"], cx, 740, 56, bold=True, align="c", a=a)
        text(c, "Chiamata in arrivo…", cx, 800, 36, a=0.6 * a, align="c")
    else:
        q = eo(prog(t, ring, 0.4))
        glow(c, cx, cy, 300, VIOLET, 0.35 * q)
        c.set_source(grad(cx - 110, cy - 110, cx + 110, cy + 110)); c.arc(cx, cy, 110, 0, 2 * math.pi); c.fill()
        for i in range(9):  # onda vocale
            hh = 20 + 70 * abs(math.sin(t * 8 + i * 0.9)) * (0.6 + 0.4 * math.sin(i))
            rrect(c, cx - 88 + i * 20, cy - hh / 2, 10, hh, 5); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
        text(c, "Risponde Nova", cx, 740, 56, bold=True, align="c", a=q)
        el = int(t - ring); text(c, f"00:{el:02d}", cx, 800, 36, a=0.6 * q, align="c")
    y = 900
    for (at, who, s) in p.get("lines", []):
        if t < at: break
        q = eo(prog(t, at, 0.35)); lines = wrap(c, s, 36, 760, False)
        c.push_group()
        col = (0.65, 0.75, 1.0) if who == "n" else (1, 1, 1)
        text(c, "Nova" if who == "n" else "Cliente", 120, y + 10, 28, col=col, a=0.8, bold=True)
        for i, l in enumerate(lines): text(c, l, 120, y + 60 + i * 48, 36, a=0.92)
        c.pop_group_to_source(); c.paint_with_alpha(q)
        y += 70 + len(lines) * 48 + 14
    if y > 1360:
        pass

def sc_orb(c, t, p):
    a = eo(t / 0.4); cx, cy = W / 2, 560
    talk = any(at <= t < at + 1.6 for (at, who, _) in p["lines"] if who == "n")
    amp = 1 + (0.08 * math.sin(t * 14) if talk else 0.02 * math.sin(t * 3))
    glow(c, cx, cy, 380, VIOLET, 0.35 * a); glow(c, cx, cy, 260, BLUE, 0.35 * a)
    n = 420
    for i in range(n):  # sfera di puntini
        yy = 1 - 2 * (i + 0.5) / n; rr = math.sqrt(1 - yy * yy); th = i * 2.39996 + t * 0.6
        x3, z3 = rr * math.cos(th), rr * math.sin(th)
        R = 210 * amp; px, py = cx + x3 * R, cy + yy * R
        d = (z3 + 1) / 2; k = (x3 + 1) / 2
        col = (BLUE[0] * (1 - k) + VIOLET[0] * k, BLUE[1] * (1 - k) + VIOLET[1] * k, BLUE[2] * (1 - k) + VIOLET[2] * k)
        c.set_source_rgba(*col, (0.25 + 0.75 * d) * a); c.arc(px, py, 2.5 + 3.5 * d, 0, 2 * math.pi); c.fill()
    text(c, "Hey Nova", cx, 880, 40, bold=True, align="c", a=0.8 * a)
    y = 980
    for (at, who, s) in p["lines"]:
        if t < at: break
        q = eo(prog(t, at, 0.35)); lines = wrap(c, s, 38, 820, who == "u")
        c.push_group()
        for i, l in enumerate(lines):
            if who == "u": text(c, l, W / 2, y + i * 50, 38, bold=True, align="c", a=0.95)
            else: text(c, l, W / 2, y + i * 50, 38, col=(0.72, 0.8, 1.0), align="c", a=0.95)
        c.pop_group_to_source(); c.paint_with_alpha(q)
        y += len(lines) * 50 + 34

def sc_cta(c, t, p):
    a = eo(t / 0.4); pulse = 0.5 + 0.5 * math.sin(t * 5)
    glow(c, 540, 700, 620, BLUE, 0.25 * a)
    font(c, 150, True); w = tw(c, "GlowTech")
    text(c, "GlowTech", W / 2, 640 + 30 * (1 - a), 150, bold=True, align="c", a=a, source=grad(W / 2 - w / 2, 560, W / 2 + w / 2, 660))
    b = eo(prog(t, 0.35, 0.4))
    for i, l in enumerate(p.get("lines", ["Nova risponde ai tuoi clienti", "su WhatsApp, 24 ore su 24."])):
        text(c, l, W / 2, 790 + i * 62 + 25 * (1 - b), 52, align="c", a=b)
    if t > 0.8:
        q = eback(prog(t, 0.8, 0.5)); s = 0.9 + 0.1 * q + 0.02 * pulse
        c.save(); c.translate(540, 1080); c.scale(s, s)
        glow(c, 0, 0, 480, VIOLET, 0.25 + 0.12 * pulse)
        rrect(c, -380, -75, 760, 150, 75); c.set_source(grad(-380, 0, 380, 0)); c.fill()
        text(c, p.get("button", "Prova gratis 3 giorni"), 0, 17, 52, bold=True, align="c"); c.restore()
    r = eo(prog(t, 1.3, 0.4))
    if t > 1.3: text(c, "Link in bio · glowtech.it", W / 2, 1290, 42, align="c", a=0.75 * r)

FN = dict(beats=sc_beats, lock=sc_lock, stack=sc_stack, clock=sc_clock, chat=sc_chat, agenda=sc_agenda,
          compare=sc_compare, count=sc_count, check=sc_check, call=sc_call, orb=sc_orb, cta=sc_cta)

def draw(sc, t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    c.set_source_surface(BG); c.paint()
    FN[sc["type"]](c, t, sc); draw_caps(c, t, sc.get("caps", []))
    return surf

# ---------- suoni ----------
def build_audio(spec, path):
    sr = 44100; scenes = spec["scenes"]; total = sum(s["dur"] for s in scenes)
    buf = [0.0] * int(sr * total + sr)
    def add(t0, dur, f):
        b = int(t0 * sr)
        for i in range(int(dur * sr)):
            k = b + i
            if k < len(buf): buf[k] += f(i / sr)
    def ping(t0, f1=1320, f2=1980, vol=0.3, d=0.35):
        add(t0, d, lambda tt: vol * math.exp(-tt * 14) * min(1, tt * 400) * (0.6 * math.sin(2 * math.pi * f1 * tt) + 0.4 * math.sin(2 * math.pi * f2 * tt)))
    def boom(t0, vol=0.4):
        add(t0, 0.6, lambda tt: vol * math.exp(-tt * 6) * math.sin(2 * math.pi * 90 * math.exp(-tt * 3) * tt))
    def ringtone(t0, dur):
        n = 0
        while n * 1.0 < dur:
            add(t0 + n, 0.45, lambda tt: 0.12 * min(1, tt * 50) * min(1, (0.45 - tt) * 50) * (math.sin(2 * math.pi * 440 * tt) + math.sin(2 * math.pi * 480 * tt)))
            n += 1
    st = 0
    for s in scenes:
        ty = s["type"]
        if s.get("hit"): boom(st, 0.35)
        if ty == "lock": ping(st + s.get("notif_at", 0.35))
        if ty == "stack":
            for it in s["items"]: ping(st + it[0], 1320, 1980, 0.22)
        if ty == "chat":
            for m in s["msgs"]: ping(st + m[0], *((1320, 1980) if m[1] == "l" else (990, 1480)), 0.28)
        if ty == "agenda":
            for nb in s.get("new", []): ping(st + nb[0] + 0.1, 880, 1320, 0.3, 0.5)
        if ty in ("compare",): boom(st + s.get("at_b", 1.2), 0.45)
        if ty == "count":
            for it in s["items"]: boom(st + it[0], 0.3)
        if ty == "check":
            for at, _ in s["items"]: ping(st + at + 0.2, 1568, 2349, 0.18, 0.25)
        if ty == "call":
            ringtone(st + 0.1, s.get("ring", 2.2) - 0.2); ping(st + s.get("ring", 2.2), 880, 1320, 0.3, 0.5)
        if ty == "orb":
            for at, who, _ in s["lines"]: ping(st + at, 660 if who == "u" else 990, 990 if who == "u" else 1480, 0.16, 0.4)
        if ty == "cta": boom(st, 0.45); ping(st + 0.85, 1180, 1770, 0.3, 0.5)
        st += s["dur"]
    with wave.open(path, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(b"".join(struct.pack("<h", int(clamp(v, -1, 1) * 32000)) for v in buf[:int(sr * total)]))

def render(spec, outdir):
    os.makedirs("out", exist_ok=True); names = []
    for i, sc in enumerate(spec["scenes"]):
        n = int(round(sc["dur"] * FPS)); tmp = f"out/s{spec['n']}_{i}.tmp.mp4"; fin = f"out/s{spec['n']}_{i}.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
        for f in range(n):
            s = draw(sc, f / FPS); s.flush(); p.stdin.write(bytes(s.get_data()))
        p.stdin.close()
        if p.wait() != 0: sys.exit("ffmpeg failed")
        os.replace(tmp, fin); names.append(os.path.abspath(fin))
    lst = f"out/list{spec['n']}.txt"
    with open(lst, "w") as f:
        for nm in names: f.write(f"file '{nm}'\n")
    wav = f"out/sfx{spec['n']}.wav"; build_audio(spec, wav)
    final = os.path.join(outdir, f"{spec['n']}-{spec['slug']}.mp4"); tmp = final[:-4] + ".tmp.mp4"
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", tmp])
    if r.returncode != 0: sys.exit("mux failed")
    os.replace(tmp, final); return final

def sheet(spec, path):
    from PIL import Image
    shots = []
    for sc in spec["scenes"]:
        tt = sc.get("still", sc["dur"] - 0.3); s = draw(sc, tt); s.write_to_png("/tmp/_s.png"); shots.append(Image.open("/tmp/_s.png").convert("RGB").resize((360, 640)))
    im = Image.new("RGB", (360 * len(shots), 640))
    for i, s in enumerate(shots): im.paste(s, (i * 360, 0))
    im.save(path, quality=85)

if __name__ == "__main__":
    cmd, which = sys.argv[1], sys.argv[2:]
    sel = [s for s in SPECS if not which or str(s["n"]) in which]
    for s in sel:
        if cmd == "stills": sheet(s, f"out/sheet_{s['n']}.jpg")
        elif cmd == "render": print(render(s, "../video"))
