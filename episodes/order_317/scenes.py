"""ฉากตอน order_317: ออเดอร์ตีสามสิบเจ็ด (1 ช็อตต่อ 1 บรรทัด) — สไตล์ sigma ต่อยอดจาก funeral_photo/class_photo"""
import importlib.util
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import chars as C  # noqa: E402

_FPS = os.path.join(os.path.dirname(__file__), "..", "funeral_photo", "scenes.py")
_spec = importlib.util.spec_from_file_location("fp_scenes", _FPS)
FP = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(FP)
_CPS = os.path.join(os.path.dirname(__file__), "..", "class_photo", "scenes.py")

from gfx import INK, WHITE, H, W, e_io, e_out, hexc, hn, lerp, pop  # noqa: E402,F401
from people import _rr, _shade, _smooth_path, _stroke  # noqa: E402,F401

CX, CY = W / 2, H / 2
run_shots, bg, ots, slide = FP.run_shots, FP.bg, FP.ots, FP.slide
darken, glow, fill_rect, vignette = C.darken, C.glow, C.fill_rect, C.vignette
P = C.P

SUB_COLOR, SUB_PHRASES, SUB_TOP = FP.SUB_COLOR, True, FP.SUB_TOP
SUB_STROKE, SUB_SHADOW, SUB_SIZE = None, 1.0, 50
AMBIENCE = {"rain": 0.015, "drone": 0.1}
FP.LIGHTS.update({
    "stall": (960, 370, (1.0, 0.82, 0.55), 0.6), "flat": (1140, 150, (0.7, 0.82, 1.0), 0.45),
    "flat507": (1370, 165, (1.0, 0.85, 0.6), 0.6), "stairs5": (300, 200, (0.85, 0.92, 1.0), 0.45),
    "corr": (900, 300, (0.75, 0.85, 1.0), 0.45), "corr_fire": (900, 700, (1.0, 0.55, 0.2), 0.8),
    "home": (1470, 300, (1.0, 0.92, 0.78), 0.5), "country": (1500, 0, (1.0, 0.95, 0.82), 0.4),
    "hosp_old": (1340, 420, (0.7, 0.9, 1.0), 0.5), "road_n": (1420, 220, (1.0, 0.8, 0.5), 0.65),
})

_names = ["hook", "oat", "daeng", "order", "flat", "stairs", "lookback", "truth", "night2", "home", "news", "ready",
          "fire", "mother", "father", "pun", "deliver", "lesson", "after", "cliff"]
CAMERA = {n: ("push_in", "pan_right", "pull_out", "pan_left")[i % 4] for i, n in enumerate(_names)}
CAMERA.update({"hook": "push_in", "fire": "dutch", "mother": "push_in", "night2": "push_in", "cliff": "push_in"})
TRANSITIONS = {n: "fade" for n in _names}
TRANSITIONS.update({"oat": "zoom", "flat": "zoom", "fire": "zoom"})
NO_IRIS = set()


# ---------------------------------------------------------------- helpers
def stall(g, zoom=1.0, fx=CX, fy=CY):
    bg(g, "stall", C.set_stall, zoom, fx, fy)


def flat(g, w507=0.0, zoom=1.0, fx=CX, fy=CY):
    key = "flat507" if w507 > 0.5 else "flat"
    bg(g, key, lambda g2: C.set_flat_ext(g2, False, 1.0 if w507 > 0.5 else 0.0), zoom, fx, fy, radius=5)


def road(g, zoom=1.0, fx=CX, fy=CY):
    bg(g, "road_n", C.set_road_night, zoom, fx, fy)


def home(g, zoom=1.0, fx=CX, fy=CY):
    bg(g, "home", C.set_home, zoom, fx, fy)


def face(g, look, x, y, sc, mood="neutral", talk=0.0, turn=0.0, look_at=(0, 0), seed=0):
    FP.shoulders(g, look, x, y, sc)
    with g.at(x, y, sc):
        C.head(g, look, mood, talk, turn, look_at, seed)


def talk(t):
    return 0.6 * max(0.0, math.sin(t * 8))


def name_card(g, lt, name, role, x=48, y=100):
    """การ์ดชื่อมุมซ้ายบน (ใต้ชื่อช่อง) ~3.2 วิ"""
    k = min(1.0, e_out(min(lt / 0.35, 1.0))) * (1.0 - e_io(min(max(lt - 3.2, 0) / 0.35, 1.0)))
    if k <= 0.01:
        return
    c = g.c
    wbox = max(300, 34 * len(name) * 0.75 + 90, 16 * len(role) * 0.62 + 70)
    with g.alpha(k):
        with g.at(x - 30 * (1 - k), y):
            _rr(c, 0, 0, wbox, 110, 12)
            c.set_source_rgba(0.98, 0.97, 0.94, 0.96)
            c.fill()
            g.circle(30, 34, 7, hexc("#3fae5a"), 0)
            g.text(name, 48, 34, 36, "kanit", hexc("#1c1c1e"), anchor="l")
            g.text(role, 30, 80, 22, "kanitm", hexc("#6b6b70"), anchor="l")


def tag(fn, name, role):
    def shot(g, t, lt):
        fn(g, t, lt)
        g.card = (lt, name, role)
    return shot


def POST(g, t):
    FP.POST(g, t)
    card = getattr(g, "card", None)
    if card:
        name_card(g, *card)
        g.card = None


def riding(g, t, lt, x=CX, look=None, sc=0.95, mood="neutral", turn=0.0, lamp=1.0):
    """โอ๊ตขี่มอเตอร์ไซค์ มุมหน้าตรง: ตัวช่วงบนหลังแฮนด์ ไฟหน้าสว่าง (x = กลางรถ)"""
    look = look or C.OAT
    c = g.c
    bob = 3 * math.sin(t * 9)
    yf = 1230 + bob                      # ปลายเท้า (สมมติ) ของคนขี่
    s_ = sc * look.height
    _rr(c, x - 250 * sc, yf - 560 * s_, 500 * sc, 260 * sc, 30)   # กล่องส่งอาหารด้านหลัง
    _shade(c, C.VEST, 4, 0.2)
    P(g, x, yf, look, sc, mood=mood, pose="down", turn=turn, seed=1, legs=False, shadow=False)
    gy = yf - 470 * s_                    # ระดับแฮนด์
    for sx in (-1, 1):                    # แขนจากไหล่ลงมาจับแฮนด์
        sh = (x + sx * 112 * look.build * s_, yf - 690 * s_)
        el = (x + sx * 190 * s_, yf - 560 * s_)
        gr = (x + sx * 230 * s_, gy)
        _stroke(c, [sh, el], 58 * s_, look.suit, 1.0)
        _stroke(c, [el, gr], 46 * s_, look.skin, 1.0)
    _stroke(c, [(x - 300 * s_, gy + 10), (x - 60 * s_, gy - 10), (x + 60 * s_, gy - 10), (x + 300 * s_, gy + 10)],
            22 * s_, hexc("#2a2a2e"), 1.0)   # แฮนด์
    for sx in (-1, 1):
        _stroke(c, [(x + sx * 200 * s_, gy - 10), (x + sx * 250 * s_, gy - 150 * s_)], 8 * s_, hexc("#2a2a2e"), 1.0)
        g.blob(x + sx * 262 * s_, gy - 170 * s_, 40 * s_, 26 * s_, hexc("#3a3c40"), 3, 2)   # กระจก
        C.hand_blob(g, x + sx * 232 * s_, gy + 4, look.skin, 1.5 * s_, 0)
    _smooth_path(c, [(x - 150 * s_, gy + 10), (x + 150 * s_, gy + 10), (x + 200 * s_, gy + 200 * s_),
                     (x + 120 * s_, yf + 200), (x - 120 * s_, yf + 200), (x - 200 * s_, gy + 200 * s_)])
    _shade(c, hexc("#c9ccd2"), 4, 0.25)   # บังลมหน้า
    _rr(c, x - 70 * s_, gy + 60 * s_, 140 * s_, 70 * s_, 30)
    _shade(c, hexc("#fff6d8"), 3, 0.1)    # ไฟหน้า
    glow(g, x, gy + 95 * s_, 420, C.LAMP, 0.45 * lamp)


def night_sky(g):
    fill_rect(g.c, -800, -800, W + 1600, H + 1600, hexc("#0c1118"))


def table_top(g, col=hexc("#2a2018")):
    fill_rect(g.c, -800, -800, W + 1600, H + 1600, col)
    glow(g, CX, CY, 900, C.LAMP, 0.25)


def sub_band(g, top=720):
    """แถบเงาไล่ดำด้านล่าง: ของในภาพจางลงก่อนถึงซับ (ไม่มีตัวหนังสือในภาพโดนซับทับ)"""
    import cairo
    lg = cairo.LinearGradient(0, top, 0, top + 200)
    lg.add_color_stop_rgba(0, 0.03, 0.035, 0.045, 0.0)
    lg.add_color_stop_rgba(1, 0.03, 0.035, 0.045, 0.92)
    g.c.set_source(lg)
    g.c.rectangle(-1500, top, W + 3000, H + 1500)
    g.c.fill()


def phone_ots(g, t, lt, kind, row=None, bgfn=None):
    """ข้ามไหล่โอ๊ตมองจอมือถือ: หลังหัว+ไหล่ซ้ายจอ, มือถือใหญ่กลางขวา"""
    (bgfn or night_sky)(g)
    darken(g, 0.35)
    C.ots_back(g, C.OAT, 330, 560, 3.2, t)
    px, py, psc = 1180, 470, 1.75
    C.phone_card(g, px, py, psc, kind, 1.0, t)
    C.hand_blob(g, px + 175, py + 60, C.OAT.skin, 3.2, -90)
    _rr(g.c, px + 140, py + 80, 120, 600, 50)   # ข้อมือ/แขนจากขอบล่าง
    _shade(g.c, C.OAT.skin, 3, 0.25)
    if row is not None:
        c = g.c
        c.set_line_width(5)
        c.set_source_rgba(0.95, 0.35, 0.25, 0.95)
        _rr(c, px - 92 * psc, py + row * psc - 26 * psc, 184 * psc, 52 * psc, 10)
        c.stroke()
    glow(g, px, py, 700, (0.6, 0.85, 1.0, 1), 0.12)
    g.light = (px, py, (0.75, 0.9, 1.0), 0.5)


def phone_close(g, t, lt, kind, k=1.0, zoom=1.0, fx=0.0, fy=0.0, bgfn=None, rot=-4, mood="neutral", press=0.0):
    """มุมมองบุคคลที่ 3: โอ๊ต (ครึ่งตัว) ก้มดูมือถือ + จอมือถือขยายลอยข้างตัว
    zoom > 1 = ไฮไลต์บรรทัดที่ y=fy (พิกัดจอมือถือ) ด้วยกรอบเส้น (ไม่ทับตัวหนังสือ)"""
    (bgfn or night_sky)(g)
    darken(g, 0.3)
    call = kind == "call"
    pose = "phone2" if call else "phone_look"
    ox, oy, osc = 560, 1560, 1.45
    if call:
        pose = "phone"
    P(g, ox, oy, C.OAT, osc, mood=mood, pose=pose, turn=-0.3 if call else 0.35, seed=1, look_at=(0.5, 0.0 if call else 0.7))
    hx, hy = C.hand_xy(ox, oy, C.OAT, osc, pose, 1)
    if call:
        hx, hy = hx + 55, hy - 70
    with g.at(hx - 6, hy - 40 if not call else hy - 30, 0.42, -8 if not call else 12):
        _rr(g.c, -110, -220, 220, 440, 28)
        _shade(g.c, hexc("#1d1f22"), 3, 0.1)
        fill_rect(g.c, -96, -196, 192, 392, hexc("#bfe6ff") if not call else hexc("#1b2430"))
    C.hand_blob(g, hx, hy, C.OAT.skin, 1.3 * osc, 0)
    glow(g, hx, hy - 120, 360, (0.6, 0.85, 1.0, 1), 0.22)   # แสงจอส่องหน้า
    kk = e_out(min(lt / 0.35, 1.0))
    cx_, cy_, csc = 1330, 470, 1.72 * (0.85 + 0.15 * kk)
    with g.alpha(kk):
        C.phone_card(g, cx_, cy_, csc, kind, k, t)
        if zoom > 1.05:   # กรอบไฮไลต์บรรทัดที่พูดถึง
            y = cy_ + fy * csc
            c = g.c
            c.set_line_width(5)
            c.set_source_rgba(0.95, 0.35, 0.25, 0.95)
            _rr(c, cx_ - 92 * csc, y - 26 * csc, 184 * csc, 52 * csc, 10)
            c.stroke()
        if press > 0:   # นิ้วกดปุ่มรับงาน (วงคลื่น)
            r = 30 + 60 * press
            g.c.set_source_rgba(1, 1, 1, 0.6 * (1 - press))
            g.c.set_line_width(5)
            g.c.arc(cx_, cy_ + 162 * csc, r, 0, 2 * math.pi)
            g.c.stroke()
    g.light = (hx, hy - 150, (0.75, 0.9, 1.0), 0.5)


# ================================================================ 1 hook
def s_hook(g, t, L, d):
    def a(g, t, lt):   # ออเดอร์เด้งตอนตีสามสิบเจ็ด
        phone_close(g, t, lt, "order", min(lt / 0.5, 1.0), 1.0, 0, 0, road, mood="worry")

    def b(g, t, lt):   # ข้าวต้มกุ้งสองถ้วย ถ้วยเล็กไม่ใส่ผักชี
        table_top(g)
        C.bowl(g, 720, 560, 2.0, True, 1.0, t)
        C.bowl(g, 1300, 600, 2.0, False, 1.0, t + 1, small=True)
        g.light = (CX, 200, (1.0, 0.82, 0.55), 0.55)

    def c_(g, t, lt):   # แฟลตไฟไหม้
        bg(g, "flat_low", C.set_flat_low, 1.0 + 0.06 * slide(lt), CX, 520 - 60 * slide(lt))   # มุมต่ำมองเงย (ELS)
        vignette(g, 0.6)

    def d_(g, t, lt):   # โอ๊ตยืนมองแบงก์ไหม้ในมือ หน้าแฟลต
        flat(g, 0.0, 1.25, CX, 520)
        darken(g, 0.2)
        ox, oy, osc = 760, 1560, 1.45
        P(g, ox, oy, C.OAT, osc, mood="worry", pose="phone_look", turn=0.3, seed=1, look_at=(0.4, 0.8))
        hx, hy = C.hand_xy(ox, oy, C.OAT, osc, "phone_look", 1)
        for k in range(3):
            C.burnt_note(g, hx + 10 + k * 8, hy - 30 + k * 6, 0.55, -10 + k * 8, 1.0)
        C.hand_blob(g, hx, hy, C.OAT.skin, 1.3 * osc, 0)
        C.smoke(g, hx + 60, hy - 50, t, 4, 0.3, 4, 40)
        g.light = (hx, hy - 200, (0.75, 0.9, 1.0), 0.5)
    run_shots(g, t, L, d, [a, b, c_, d_])


# ================================================================ 2 oat
def s_oat(g, t, L, d):
    def a(g, t, lt):   # ขี่ไรเดอร์กลางดึก
        road(g, 1.15 + 0.05 * slide(lt), CX, CY - 40)
        riding(g, t, lt, 900)

    def b(g, t, lt):
        road(g, 1.4, 1400, 400)
        face(g, C.OAT, 860, 600, 3.3, "smile", talk(t) * 0.3, 0.3, (0.4, 0), 1)

    def c_(g, t, lt):   # หนี้ + เสื้อกั๊กของพ่อ
        home(g, 1.2, 600, 500)
        darken(g, 0.35)
        c = g.c
        with g.at(1180, 260, 1.5):   # เสื้อกั๊กแขวนไม้แขวน
            _stroke(c, [(-70, 0), (0, -40), (70, 0)], 6, hexc("#8a7a60"), 1.0)
            _stroke(c, [(0, -40), (0, -70), (16, -80)], 5, hexc("#8a7a60"), 1.0)
            g.poly([(-110, 0), (-30, 0), (-24, 300), (-120, 300)], C.VEST, 3, amp=0)
            g.poly([(30, 0), (110, 0), (120, 300), (24, 300)], C.VEST, 3, amp=0)
            for sx in (-1, 1):
                fill_rect(c, sx * 72 - 46, 150, 92, 18, C.REFL)
        for k in range(4):   # ใบแจ้งหนี้
            with g.at(560 + k * 60, 640 - k * 30, 1.0, -10 + k * 7):
                _rr(c, -170, -120, 340, 240, 4)
                _shade(c, hexc("#f2efe6"), 2, 0.1)
                for i in range(4):
                    _stroke(c, [(-140, -70 + i * 36), (120, -70 + i * 36)], 8, hexc("#c9c6bc"), 1.0)
        g.label("ค้างชำระ", 740, 470, 48, "kanit", hexc("#c8443a"), rot=-6)

    def d_(g, t, lt):   # รูปพ่อ
        home(g, 1.6, 460, 240)
        darken(g, 0.3)
        C.father_photo(g, CX, 430, 1.5 + 0.06 * slide(lt), -2)

    def e(g, t, lt):   # คนแถวบ้านซุบซิบ
        home(g)
        darken(g, 0.25)
        n1 = C.Look(hair="bun", hair_col=hexc("#3a3030"), skin=hexc("#c99168"), outfit="tee", suit=hexc("#7a8a9a"),
                    pants=hexc("#4a4a50"), w=56, age=0.6, build=1.0)
        n2 = C.Look(hair="short", hair_col=hexc("#2a2420"), skin=hexc("#d4a07a"), outfit="tee", suit=hexc("#b89a6a"),
                    pants=hexc("#4a4238"), w=54, age=0.5, build=0.9)
        P(g, 1150, 1180, n1, 0.8, mood="smug", pose="think", turn=0.4, seed=21, talk=True)
        P(g, 1500, 1180, n2, 0.8, mood="smug", pose="cross", turn=-0.4, seed=22)
        kid = C.Look(hair="crew", hair_col=hexc("#17130f"), skin=hexc("#c98f63"), outfit="tee", suit=hexc("#d9d2c0"),
                     pants=hexc("#3a3f48"), w=54, height=0.72, headsc=1.25, build=0.75, age=0.0)
        C.ots_back(g, kid, 430, 640, 2.6, t)   # ข้ามไหล่เด็กโอ๊ต (OTS)

    def f(g, t, lt):
        road(g, 1.4, 1400, 400)
        darken(g, 0.25)
        with g.at(CX, 440 + 2 * 8.5, 8.5):   # ECU ดวงตา
            C.head(g, C.OAT, "sad", 0.0, -0.1, (0, 0.6), 1)
    run_shots(g, t, L, d, [a, tag(b, "โอ๊ต", "ไรเดอร์กะดึก · 24 ปี"), c_, d_, e, f])


# ================================================================ 3 daeng
def s_daeng(g, t, L, d):
    def a(g, t, lt):   # จอดหน้าร้านข้าวต้มโต้รุ่ง
        stall(g)
        P(g, 1250, 1060, C.DAENG, 0.62, mood="smile", pose="hold", turn=-0.2, seed=5)
        x = lerp(-400, 520, e_out(min(lt / 2.2, 1.0)))
        C.motorbike(g, x, 1010, 0.75, True, 1, 1.0)

    def b(g, t, lt):
        stall(g, 1.5, 1100, 450)
        face(g, C.DAENG, 980, 620, 3.2, "smile", talk(t) * 0.5, -0.2, (-0.3, 0), 5)
        C.ladle(g, 1400, 1000, 1.6, 12)

    def c_(g, t, lt):   # ตะโกนชี้กระบวย
        stall(g, 1.3, 1100, 500)
        with g.at(1180, 0, 1.0, sx=-1, sy=1):   # หันมาชี้ทางโอ๊ต (ซ้ายจอ)
            P(g, 0, 1350, C.DAENG, 1.15, mood="shout", pose="point", turn=-0.3, seed=5, talk=True)
        C.ots_back(g, C.OAT, 380, 600, 3.0, t)   # ข้ามไหล่โอ๊ต (OTS)

    def d_(g, t, lt):   # ป้าเล่าเรื่องผี โอ๊ตกินข้าวต้มเฉย ๆ
        stall(g, 1.1)
        P(g, 1250, 1200, C.DAENG, 0.88, mood="shock", pose="shrug", turn=-0.5, seed=5, talk=True)
        P(g, 600, 1240, C.OAT, 0.86, mood="smug", pose="present", turn=0.5, seed=1)
        hx, hy = C.hand_xy(600, 1240, C.OAT, 0.86, "present", 1)
        C.bowl(g, hx - 40, hy - 40, 0.42, True, 1.0, t)

    def e(g, t, lt):
        stall(g, 1.4, CX, 450)   # 2S ครึ่งตัวสองคน
        darken(g, 0.15)
        face(g, C.OAT, 560, 640, 2.5, "smug", 0.0, 0.45, (0.8, 0), 1)
        face(g, C.DAENG, 1360, 640, 2.5, "worry", talk(t), -0.45, (-0.8, 0), 5)

    def f(g, t, lt):
        stall(g, 1.5, 700, 450)
        face(g, C.OAT, 900, 600, 3.3, "smile", 0.35 + 0.25 * math.sin(t * 10), 0.3, (0.5, 0), 1)
    run_shots(g, t, L, d, [a, tag(b, "ป้าแดง", "ร้านข้าวต้มโต้รุ่ง · 60 ปี"), c_, d_, e, f])


# ================================================================ 4 order
def s_order(g, t, L, d):
    def a(g, t, lt):
        phone_close(g, t, lt, "order", min(lt / 0.4, 1.0), 1.0, 0, 0, stall)

    def b(g, t, lt):
        phone_ots(g, t, lt, "order", -74, stall)

    def c_(g, t, lt):
        phone_ots(g, t, lt, "order", 13, stall)

    def d_(g, t, lt):
        phone_close(g, t, lt, "order", 1.0, 2.6, 0, 88, stall)

    def e(g, t, lt):   # กดรับงาน
        phone_close(g, t, lt, "order", 1.0, 1.0, 0, 0, stall, mood="smile", press=min(max(lt - 0.6, 0) / 0.6, 1.0))

    def f(g, t, lt):   # ป้าแดงตักข้าวต้มใส่ถุง
        stall(g, 1.3, 1000, 500)
        P(g, 1150, 1200, C.DAENG, 0.9, mood="neutral", pose="present", turn=-0.3, seed=5)
        hx, hy = C.hand_xy(1150, 1200, C.DAENG, 0.9, "present", -1)
        C.food_bag(g, hx + 10, hy - 6, 0.6)

    def h(g, t, lt):
        stall(g, 1.5, 1100, 450)
        darken(g, 0.2)
        face(g, C.DAENG, 960, 620, 3.4, "worry", talk(t) * 0.6, -0.3, (-0.4, 0.2), 5)
    run_shots(g, t, L, d, [a, b, c_, d_, e, f, h])


# ================================================================ 5 flat
def s_flat(g, t, L, d):
    def a(g, t, lt):
        flat(g)
        x = lerp(-300, 700, e_out(min(lt / 2.0, 1.0)))
        C.motorbike(g, x, 1010, 0.7, True, 1, 1.0)   # ช็อตกว้าง (LS)

    def b(g, t, lt):
        flat(g, 0.0, 1.5, CX, 380)
        vignette(g, 0.6)

    def c_(g, t, lt):   # ป้ายอันตราย
        flat(g, 0.0, 1.8, 900, 780)
        c = g.c
        with g.at(CX, 470, 1.0, -3):
            _rr(c, -380, -150, 760, 300, 10)
            _shade(c, hexc("#e8c84a"), 4, 0.1)
            g.text("อาคารอันตราย", 0, -45, 76, "kanit", INK)
            g.text("ห้ามเข้า", 0, 60, 64, "kanit", hexc("#c8443a"))

    def d_(g, t, lt):
        bg(g, "street_top", C.set_street_top, 1.0 + 0.08 * slide(lt))   # มุมบนลงล่าง (bird's-eye)
        C.top_bike(g, 760, 420, 0.8, 90)
        C.top_person(g, 1060, 470, 0.9, C.OAT, 0, 1.0)
        darken(g, 0.15)
        g.light = (1060, 560, (0.75, 0.9, 1.0), 0.5)

    def e(g, t, lt):
        phone_close(g, t, lt, "call", 1.0, 1.0, 0, 0, flat)
        C.glow(g, CX + 80, 470, 600, (0.6, 0.8, 1.0, 1), 0.1 + 0.05 * math.sin(t * 6))

    def f(g, t, lt):
        bg(g, "flat_low", C.set_flat_low, 1.1, 1100, 500)
        darken(g, 0.15)
        C.ots_back(g, C.OAT, 520, 640, 2.8, t)   # ข้ามไหล่ มองเงยตึก
    run_shots(g, t, L, d, [a, b, c_, d_, e, f])


def _todo(name):
    def s(g, t, L, d):
        night_sky(g)
        g.text(name, CX, CY, 60, "kanit", WHITE)
    return s


for _n in _names:
    if "s_" + _n not in globals():
        globals()["s_" + _n] = _todo(_n)

SCENES = {n: globals()["s_" + n] for n in _names}
