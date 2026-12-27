#!/usr/bin/env python3
"""Generate clean monochrome Warring States ink-line SVG realia illustrations (zero English)."""
from pathlib import Path

IMG_DIR = Path(__file__).resolve().parent.parent / "images"
IMG_DIR.mkdir(parents=True, exist_ok=True)

STYLE = """
  .bg { fill: #fbf7ef; stroke: #c9bca5; stroke-width: 2; }
  .border-inner { fill: none; stroke: #8c7a62; stroke-width: 1; stroke-dasharray: 4,3; }
  .ink { fill: none; stroke: #2c221e; stroke-width: 2.4; stroke-linecap: round; stroke-linejoin: round; }
  .ink-thin { fill: none; stroke: #2c221e; stroke-width: 1.4; stroke-linecap: round; stroke-linejoin: round; }
  .wash { fill: #e9dfd0; stroke: #2c221e; stroke-width: 2; stroke-linejoin: round; }
  .accent { fill: #8c3a2b; stroke: #2c221e; stroke-width: 1.6; stroke-linejoin: round; }
  .accent-line { fill: none; stroke: #8c3a2b; stroke-width: 2.2; stroke-linecap: round; }
  .title { font-family: "Noto Serif CJK TC", "Songti TC", "PMingLiU", serif; font-size: 19px; fill: #2c221e; font-weight: bold; }
  .label { font-family: "Noto Serif CJK TC", "Songti TC", "PMingLiU", serif; font-size: 15px; fill: #2c221e; }
  .label-sm { font-family: "Noto Serif CJK TC", "Songti TC", "PMingLiU", serif; font-size: 13px; fill: #4d3d33; }
  .oc { font-family: "Charis SIL", "Noto Serif", Georgia, serif; font-size: 12px; fill: #7a2e1d; }
  .oc-lg { font-family: "Charis SIL", "Noto Serif", Georgia, serif; font-size: 15px; fill: #7a2e1d; }
"""


def wrap_svg(w: int, h: int, title_zh: str, body: str) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title_zh}">
  <title>{title_zh}</title>
  <style>{STYLE}</style>
  <rect class="bg" x="3" y="3" width="{w-6}" height="{h-6}" rx="6"/>
  <rect class="border-inner" x="11" y="11" width="{w-22}" height="{h-22}" rx="3"/>
  {body}
</svg>
'''


def make_cover() -> str:
    body = """
  <rect fill="none" stroke="#8c3a2b" stroke-width="3" x="48" y="48" width="704" height="1004" rx="4"/>
  <rect fill="none" stroke="#2c221e" stroke-width="1.5" x="62" y="62" width="676" height="976" rx="2"/>
  <text x="400" y="155" text-anchor="middle" font-family="Noto Serif CJK TC, Songti TC, serif" font-size="24" fill="#5a3e2b" letter-spacing="8">先秦雅言直讀讀本</text>
  <line class="accent-line" x1="220" y1="185" x2="580" y2="185"/>
  <text x="400" y="295" text-anchor="middle" font-family="Noto Serif CJK TC, Songti TC, serif" font-size="78" fill="#2c221e" font-weight="bold" letter-spacing="18">雅言自通</text>
  <text x="400" y="348" text-anchor="middle" class="oc-lg" font-size="24" letter-spacing="3">Grā'  ngan  sbits  hlōng</text>

  <!-- Bronze Tripod Ding -->
  <g transform="translate(400, 560)">
    <!-- ears -->
    <path class="wash" d="M -98,-88 C -106,-142 -66,-142 -72,-88 Z"/>
    <path class="wash" d="M 98,-88 C 106,-142 66,-142 72,-88 Z"/>
    <path fill="#fbf7ef" stroke="#2c221e" stroke-width="2" d="M -89,-96 C -94,-126 -76,-126 -79,-96 Z"/>
    <path fill="#fbf7ef" stroke="#2c221e" stroke-width="2" d="M 89,-96 C 94,-126 76,-126 79,-96 Z"/>
    <!-- rim -->
    <ellipse class="wash" cx="0" cy="-78" rx="126" ry="18"/>
    <!-- belly -->
    <path class="wash" d="M -116,-78 C -126,28 -78,94 0,94 C 78,94 126,28 116,-78 Z"/>
    <!-- thunder pattern band (huiwen) -->
    <path class="ink-thin" d="M -114,-44 L 114,-44"/>
    <path class="ink-thin" d="M -110,-6 L 110,-6"/>
    <path class="ink-thin" d="M -92,-25 L -78,-25 L -78,-37 L -62,-37 L -62,-13 L -46,-13 L -46,-25 L -32,-25 L -32,-37 L -16,-37 L -16,-13 L 0,-13 L 0,-25 L 16,-25 L 16,-37 L 32,-37 L 32,-13 L 48,-13 L 48,-25 L 62,-25 L 62,-37 L 78,-37 L 78,-13 L 94,-13"/>
    <!-- subtle seal in belly -->
    <rect fill="#8c3a2b" x="-30" y="16" width="60" height="58" rx="5"/>
    <text x="0" y="42" text-anchor="middle" font-family="Noto Serif CJK TC, Songti TC, serif" font-size="22" fill="#fbf7ef" font-weight="bold">新鄭</text>
    <text x="0" y="65" text-anchor="middle" font-family="Noto Serif CJK TC, Songti TC, serif" font-size="16" fill="#fbf7ef">韓邑</text>
    <!-- tripod legs -->
    <path class="wash" d="M -76,78 L -98,218 C -98,230 -68,230 -66,218 L -48,88 Z"/>
    <path class="wash" d="M 76,78 L 98,218 C 98,230 68,230 66,218 L 48,88 Z"/>
    <path class="wash" d="M -18,93 L -16,226 C -16,238 16,238 16,226 L 18,93 Z"/>
    <!-- ground ink brush line -->
    <path class="ink-thin" d="M -175,238 Q 0,245 175,238"/>
  </g>

  <line class="accent-line" x1="250" y1="860" x2="550" y2="860"/>
  <text x="400" y="910" text-anchor="middle" font-family="Noto Serif CJK TC, Songti TC, serif" font-size="30" fill="#2c221e" font-weight="bold" letter-spacing="4">卷一・新鄭篇</text>
  <text x="400" y="952" text-anchor="middle" font-family="Noto Serif CJK TC, Songti TC, serif" font-size="21" fill="#5a3e2b" letter-spacing="3">第一至七課　直讀雅言・無注自通</text>
  <text x="400" y="998" text-anchor="middle" class="oc" font-size="15">白一平・沙加爾上古音系校訂本</text>
"""
    return wrap_svg(800, 1100, "雅言自通 卷一 封面", body)


def make_ch01() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">七國形勢與江河</text>
  <!-- Yellow River (河) -->
  <path fill="none" stroke="#5a3e2b" stroke-width="3.2" stroke-dasharray="10,2" d="M 55,95 C 120,82 145,112 215,100 C 285,88 335,118 425,92"/>
  <text x="150" y="79" class="label-sm">河</text>
  <text x="172" y="79" class="oc">gāj</text>
  <!-- Yangtze River (江) -->
  <path fill="none" stroke="#5a3e2b" stroke-width="3.6" d="M 50,205 C 135,222 215,192 315,212 C 375,224 415,205 450,202"/>
  <text x="148" y="232" class="label-sm">江</text>
  <text x="170" y="232" class="oc">krōng</text>

  <!-- Seven States circles -->
  <g transform="translate(225, 148)">
    <!-- 韓 center -->
    <circle class="accent" cx="0" cy="0" r="24"/>
    <text x="0" y="6" text-anchor="middle" font-family="Noto Serif CJK TC, serif" font-size="17" fill="#fbf7ef" font-weight="bold">韓</text>
    <text x="0" y="38" text-anchor="middle" class="oc">新鄭</text>
    <!-- 秦 west -->
    <circle class="wash" cx="-125" cy="-12" r="20"/>
    <text x="-125" y="-6" text-anchor="middle" class="label">秦</text>
    <text x="-125" y="22" text-anchor="middle" class="oc">dzin</text>
    <!-- 趙 north -->
    <circle class="wash" cx="-25" cy="-76" r="19"/>
    <text x="-25" y="-70" text-anchor="middle" class="label">趙</text>
    <!-- 燕 northeast -->
    <circle class="wash" cx="102" cy="-84" r="19"/>
    <text x="102" y="-78" text-anchor="middle" class="label">燕</text>
    <!-- 魏 north-east near center -->
    <circle class="wash" cx="46" cy="-42" r="19"/>
    <text x="46" y="-36" text-anchor="middle" class="label">魏</text>
    <!-- 齊 east -->
    <circle class="wash" cx="145" cy="-10" r="20"/>
    <text x="145" y="-4" text-anchor="middle" class="label">齊</text>
    <text x="145" y="24" text-anchor="middle" class="oc">dzə̄j</text>
    <!-- 楚 south -->
    <circle class="wash" cx="0" cy="68" r="21"/>
    <text x="0" y="74" text-anchor="middle" class="label">楚</text>
    <text x="34" y="74" class="oc">shra'</text>
  </g>

  <!-- Right side: Bronze weapon (兵/戈) & tripod -->
  <line class="ink-thin" x1="455" y1="54" x2="455" y2="232"/>
  <g transform="translate(525, 138)">
    <!-- Ge halberd (兵) -->
    <line class="ink" x1="-18" y1="-72" x2="-18" y2="74"/>
    <path class="wash" d="M -24,-48 L 36,-54 L 48,-40 L 10,-32 L -10,-12 L -24,-14 Z"/>
    <text x="0" y="102" text-anchor="middle" class="label">兵（戈）</text>
    <text x="0" y="118" text-anchor="middle" class="oc">prang</text>
  </g>
"""
    return wrap_svg(600, 270, "七國形勢與江河", body)


def make_ch02() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">陶盆與簡冊</text>
  <!-- Cracked clay basin (陶盆) -->
  <g transform="translate(175, 148)">
    <path class="wash" d="M -98,-26 C -88,48 -58,72 0,72 C 58,72 88,48 98,-26 Z"/>
    <ellipse fill="#fbf7ef" stroke="#2c221e" stroke-width="2.2" cx="0" cy="-26" rx="98" ry="18"/>
    <!-- Crack lines -->
    <path class="accent-line" d="M -18,-9 L -8,14 L -22,34 L -10,56 L -16,71"/>
    <path class="accent-line" d="M -8,14 L 18,28 L 28,48"/>
    <!-- broken shard -->
    <path class="wash" d="M 76,58 L 112,50 L 104,76 L 78,72 Z"/>
    <text x="0" y="100" text-anchor="middle" class="label">陶盆</text>
    <text x="0" y="117" text-anchor="middle" class="oc">lū  bə̄n（← 分 pən）</text>
  </g>

  <!-- Bound bamboo slips (簡冊) -->
  <g transform="translate(445, 140)">
    <rect class="wash" x="-78" y="-58" width="18" height="122" rx="2"/>
    <rect class="wash" x="-56" y="-58" width="18" height="122" rx="2"/>
    <rect class="wash" x="-34" y="-58" width="18" height="122" rx="2"/>
    <rect class="wash" x="-12" y="-58" width="18" height="122" rx="2"/>
    <rect class="wash" x="10" y="-58" width="18" height="122" rx="2"/>
    <rect class="wash" x="32" y="-58" width="18" height="122" rx="2"/>
    <rect class="wash" x="54" y="-58" width="18" height="122" rx="2"/>
    <!-- Hemp binding cords -->
    <path class="accent-line" d="M -84,-32 L 78,-32"/>
    <path class="accent-line" d="M -84,32 L 78,32"/>
    <!-- Vertical strokes simulating script -->
    <path class="ink-thin" d="M -69,-18 L -69,18 M -47,-20 L -47,16 M -25,-16 L -25,20 M -3,-19 L -3,17 M 19,-18 L 19,15 M 41,-20 L 41,18 M 63,-17 L 63,16"/>
    <text x="0" y="100" text-anchor="middle" class="label">簡書</text>
    <text x="0" y="117" text-anchor="middle" class="oc">krēn'  sta</text>
  </g>
"""
    return wrap_svg(600, 280, "陶盆與簡冊", body)


def make_ch03() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">麻履與度尺</text>
  <!-- Hemp sandal/shoe (履) -->
  <g transform="translate(180, 148)">
    <!-- sole -->
    <path class="wash" d="M -102,28 C -98,52 -40,60 40,56 C 95,54 114,34 102,16 C 85,4 48,10 10,16 C -48,22 -96,10 -102,28 Z"/>
    <!-- woven straps -->
    <path class="ink" d="M -72,22 C -62,-28 -18,-36 18,-18 C 36,-8 44,12 46,24"/>
    <path class="ink-thin" d="M -45,20 L -25,-18 M -18,18 L 6,-22 M 12,16 L 34,-4"/>
    <path class="ink-thin" d="M -88,36 C -40,46 40,44 96,32"/>
    <text x="0" y="92" text-anchor="middle" class="label">履（麻鞋）</text>
    <text x="0" y="109" text-anchor="middle" class="oc">rij'</text>
  </g>

  <!-- Measuring cord & notched strip (度) -->
  <g transform="translate(435, 142)">
    <rect class="wash" x="-112" y="-12" width="224" height="28" rx="3"/>
    <path class="ink-thin" d="M -92,-12 L -92,2 M -72,-12 L -72,-2 M -52,-12 L -52,2 M -32,-12 L -32,-2 M -12,-12 L -12,2 M 8,-12 L 8,-2 M 28,-12 L 28,2 M 48,-12 L 48,-2 M 68,-12 L 68,2 M 88,-12 L 88,-2"/>
    <!-- Measuring cord looped above -->
    <path class="accent-line" d="M -88,-32 C -50,-56 50,-56 88,-32"/>
    <path class="ink-thin" d="M -88,-38 L -88,-22 M 88,-38 L 88,-22"/>
    <text x="0" y="98" text-anchor="middle" class="label">度（尺繩）</text>
    <text x="0" y="115" text-anchor="middle" class="oc">dāks（度 dāk 之派生）</text>
  </g>
"""
    return wrap_svg(600, 275, "麻履與度尺", body)


def make_ch04() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">耒耜、樹株與走兔</text>
  <!-- Lei wooden plow (耒) -->
  <g transform="translate(115, 148)">
    <path class="ink" d="M -14,-74 L -6,34"/>
    <path class="ink" d="M -26,-24 L 18,-28"/>
    <path class="wash" d="M -16,32 L 10,32 L 20,76 L 4,76 L -2,44 L -12,76 L -26,76 Z"/>
    <text x="0" y="102" text-anchor="middle" class="label">耒</text>
    <text x="0" y="118" text-anchor="middle" class="oc">rūj'</text>
  </g>

  <!-- Tree stump (株) -->
  <g transform="translate(300, 152)">
    <path class="wash" d="M -42,66 C -34,36 -28,0 -32,-38 L 30,-38 C 26,0 32,36 46,66 Q 18,58 0,66 Q -20,58 -42,66 Z"/>
    <ellipse fill="#fbf7ef" stroke="#2c221e" stroke-width="2" cx="-1" cy="-38" rx="31" ry="11"/>
    <ellipse class="ink-thin" cx="-1" cy="-38" rx="19" ry="6"/>
    <ellipse class="ink-thin" cx="-1" cy="-38" rx="8" ry="2.5"/>
    <path class="ink-thin" d="M -14,-18 L -16,28 M 6,-12 L 10,36 M 18,-24 L 22,12"/>
    <text x="0" y="98" text-anchor="middle" class="label">株</text>
    <text x="0" y="114" text-anchor="middle" class="oc">tro</text>
  </g>

  <!-- Running hare (兔) -->
  <g transform="translate(475, 148)">
    <!-- body -->
    <path class="wash" d="M -54,18 C -46,-18 2,-24 34,-6 C 54,4 64,20 44,32 C 18,46 -34,42 -54,18 Z"/>
    <!-- head & long ears -->
    <path class="wash" d="M -42,4 C -68,-4 -76,-20 -58,-28 C -42,-34 -26,-16 -24,0 Z"/>
    <path class="wash" d="M -42,-26 C -30,-66 -12,-70 -16,-22"/>
    <path class="wash" d="M -28,-22 C -12,-60 4,-62 -6,-18"/>
    <circle fill="#2c221e" cx="-54" cy="-14" r="2.8"/>
    <!-- legs -->
    <path class="ink" d="M -38,32 L -66,48 M 30,28 L 62,48 M 48,18 C 60,12 66,24 54,28"/>
    <!-- impact motion lines -->
    <path class="accent-line" d="M -88,-6 L -116,-16 M -90,8 L -120,8 M -84,22 L -112,34"/>
    <text x="0" y="102" text-anchor="middle" class="label">兔</text>
    <text x="0" y="118" text-anchor="middle" class="oc">hlās</text>
  </g>
"""
    return wrap_svg(600, 280, "耒耜、樹株與走兔", body)


def make_ch05() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">楚矛與盾</text>
  <!-- Shield (盾) -->
  <g transform="translate(185, 145)">
    <path class="wash" d="M -52,-68 C -20,-80 20,-80 52,-68 L 58,40 C 32,74 -32,74 -58,40 Z"/>
    <path class="ink-thin" d="M -38,-56 C -16,-64 16,-64 38,-56 L 42,32 C 22,56 -22,56 -42,32 Z"/>
    <circle class="accent" cx="0" cy="-4" r="16"/>
    <circle fill="#fbf7ef" stroke="#2c221e" stroke-width="1.5" cx="0" cy="-4" r="6"/>
    <path class="ink-thin" d="M -26,-34 L 26,-34 M -26,26 L 26,26"/>
    <text x="0" y="96" text-anchor="middle" class="label">盾</text>
    <text x="0" y="112" text-anchor="middle" class="oc">lūn'</text>
  </g>

  <!-- Spear (矛) pointing left toward shield -->
  <g transform="translate(425, 145)">
    <!-- long shaft -->
    <line class="ink" x1="-90" y1="0" x2="120" y2="0" stroke-width="4"/>
    <!-- socketed bronze spearhead -->
    <path class="wash" d="M -72,-14 L -108,-20 L -158,0 L -108,20 L -72,14 Z"/>
    <line class="ink-thin" x1="-154" y1="0" x2="-74" y2="0"/>
    <!-- tassel -->
    <path class="accent-line" d="M -68,14 C -64,34 -52,42 -42,38"/>
    <path class="accent-line" d="M -64,14 C -54,30 -44,32 -36,24"/>
    <text x="0" y="96" text-anchor="middle" class="label">矛</text>
    <text x="0" y="112" text-anchor="middle" class="oc">mru</text>
  </g>
"""
    return wrap_svg(600, 275, "楚矛與盾", body)


def make_ch06() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">湯熨、鍼石與疾之四層</text>
  <!-- Steaming herbal bowl (湯) & needles (鍼石) -->
  <g transform="translate(135, 130)">
    <path class="wash" d="M -56,-6 C -48,38 -30,52 0,52 C 30,52 48,38 56,-6 Z"/>
    <ellipse fill="#e0d3bf" stroke="#2c221e" stroke-width="2" cx="0" cy="-6" rx="56" ry="12"/>
    <!-- steam -->
    <path class="ink-thin" d="M -22,-24 C -30,-38 -14,-48 -22,-60"/>
    <path class="ink-thin" d="M 0,-26 C -8,-40 8,-52 0,-64"/>
    <path class="ink-thin" d="M 22,-24 C 14,-38 30,-48 22,-60"/>
    <!-- needles -->
    <line class="accent-line" x1="-58" y1="74" x2="36" y2="74"/>
    <polygon fill="#2c221e" points="36,71 54,74 36,77"/>
    <line class="ink-thin" x1="-58" y1="88" x2="28" y2="88"/>
    <polygon fill="#2c221e" points="28,85 44,88 28,91"/>
    <text x="0" y="118" text-anchor="middle" class="label">湯熨・鍼石</text>
    <text x="0" y="134" text-anchor="middle" class="oc">hlāng 'uts・tkəm dak</text>
  </g>

  <!-- Four depth layers -->
  <g transform="translate(415, 142)">
    <rect class="wash" x="-148" y="-74" width="296" height="32" rx="4"/>
    <text x="0" y="-52" text-anchor="middle" class="label">一、腠理　<tspan class="oc">tshōks rə'</tspan>（湯熨之所及）</text>

    <rect class="wash" x="-134" y="-34" width="268" height="32" rx="4"/>
    <text x="0" y="-12" text-anchor="middle" class="label">二、肌膚　<tspan class="oc">krəj pra</tspan>（鍼石之所及）</text>

    <rect class="wash" x="-120" y="6" width="240" height="32" rx="4"/>
    <text x="0" y="28" text-anchor="middle" class="label">三、腸胃　<tspan class="oc">lrang Gwəts</tspan>（火齊之所及）</text>

    <rect class="accent" x="-106" y="46" width="212" height="34" rx="4"/>
    <text x="0" y="69" text-anchor="middle" font-family="Noto Serif CJK TC, serif" font-size="15" fill="#fbf7ef" font-weight="bold">四、骨髓（司命之所屬）</text>
  </g>
"""
    return wrap_svg(600, 280, "湯熨、鍼石與疾之四層", body)


def make_ch07_du_zhu() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">木蘭之櫝與明珠</text>
  <!-- Ornate casket (櫝) -->
  <g transform="translate(205, 150)">
    <rect class="wash" x="-108" y="-34" width="216" height="86" rx="4"/>
    <path class="wash" d="M -116,-34 L 116,-34 L 98,-72 L -98,-72 Z"/>
    <!-- decorative jade/feather bands -->
    <rect fill="none" stroke="#8c3a2b" stroke-width="2" x="-92" y="-20" width="184" height="58" rx="2"/>
    <circle class="accent" cx="0" cy="-34" r="10"/>
    <circle class="accent" cx="-56" cy="9" r="9"/>
    <circle class="accent" cx="56" cy="9" r="9"/>
    <polygon class="accent" points="0,-6 12,9 0,24 -12,9"/>
    <path class="ink-thin" d="M -80,-53 L 80,-53"/>
    <text x="0" y="84" text-anchor="middle" class="label">木蘭之櫝</text>
    <text x="0" y="101" text-anchor="middle" class="oc">lōk（← 𧶠 luk）</text>
  </g>

  <!-- Simple luminous pearl (珠) -->
  <g transform="translate(468, 150)">
    <circle fill="#fbf7ef" stroke="#2c221e" stroke-width="2.6" cx="0" cy="-2" r="36"/>
    <path class="ink-thin" d="M -16,-16 A 20,20 0 0,1 6,-22"/>
    <!-- light rays -->
    <line class="accent-line" x1="0" y1="-56" x2="0" y2="-45"/>
    <line class="accent-line" x1="-42" y1="-34" x2="-34" y2="-28"/>
    <line class="accent-line" x1="42" y1="-34" x2="34" y2="-28"/>
    <line class="accent-line" x1="-52" y1="0" x2="-42" y2="0"/>
    <line class="accent-line" x1="52" y1="0" x2="42" y2="0"/>
    <text x="0" y="84" text-anchor="middle" class="label">明珠</text>
    <text x="0" y="101" text-anchor="middle" class="oc">to（← 朱 to）</text>
  </g>
"""
    return wrap_svg(600, 275, "木蘭之櫝與明珠", body)


def make_ch07_jiu() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">酒幟、壺甕與猛狗</text>
  <!-- Wine banner (幟) -->
  <g transform="translate(110, 145)">
    <line class="ink" x1="-22" y1="-82" x2="-22" y2="74" stroke-width="3"/>
    <line class="ink" x1="-22" y1="-72" x2="38" y2="-72"/>
    <rect class="accent" x="-10" y="-68" width="44" height="72" rx="2"/>
    <text x="12" y="-24" text-anchor="middle" font-family="Noto Serif CJK TC, serif" font-size="24" fill="#fbf7ef" font-weight="bold">酒</text>
    <text x="0" y="96" text-anchor="middle" class="label">酒幟</text>
    <text x="0" y="112" text-anchor="middle" class="oc">thəks</text>
  </g>

  <!-- Wine jar (壺甕) -->
  <g transform="translate(268, 148)">
    <path class="wash" d="M -22,-54 L 22,-54 L 18,-36 C 56,-20 62,36 32,68 L -32,68 C -62,36 -56,-20 -18,-36 Z"/>
    <ellipse fill="#fbf7ef" stroke="#2c221e" stroke-width="2" cx="0" cy="-54" rx="22" ry="6"/>
    <path class="ink-thin" d="M -42,-4 Q 0,8 42,-4"/>
    <path class="ink-thin" d="M -46,20 Q 0,32 46,20"/>
    <text x="0" y="94" text-anchor="middle" class="label">壺甕</text>
    <text x="0" y="110" text-anchor="middle" class="oc">gwā  qōngs</text>
  </g>

  <!-- Fierce dog silhouette (猛狗) -->
  <g transform="translate(462, 152)">
    <path class="wash" d="M -78,-12 L -56,-26 L -50,-46 L -38,-32 L -14,-30 L 34,-18 L 62,-32 L 56,-12 L 48,14 L 56,56 L 40,56 L 32,20 L -22,22 L -32,56 L -48,56 L -42,16 L -60,8 L -80,8 Z"/>
    <!-- open snarling jaws -->
    <path class="accent-line" d="M -78,-4 L -62,2"/>
    <circle fill="#2c221e" cx="-54" cy="-20" r="2.6"/>
    <path class="accent-line" d="M -92,-16 L -108,-24 M -94,0 L -112,0 M -90,14 L -106,24"/>
    <text x="0" y="90" text-anchor="middle" class="label">猛狗</text>
    <text x="0" y="106" text-anchor="middle" class="oc">mrāng'  krō'</text>
  </g>
"""
    return wrap_svg(600, 278, "酒幟、壺甕與猛狗", body)


def make_cover_variant(vol_label: str, sub_label: str, seal_line1: str = "新鄭", seal_line2: str = "韓邑") -> str:
    body = f"""
  <rect fill="none" stroke="#8c3a2b" stroke-width="3" x="48" y="48" width="704" height="1004" rx="4"/>
  <rect fill="none" stroke="#2c221e" stroke-width="1.5" x="62" y="62" width="676" height="976" rx="2"/>
  <text x="400" y="155" text-anchor="middle" font-family="Noto Serif CJK TC, Songti TC, serif" font-size="24" fill="#5a3e2b" letter-spacing="8">先秦雅言直讀讀本</text>
  <line class="accent-line" x1="220" y1="185" x2="580" y2="185"/>
  <text x="400" y="295" text-anchor="middle" font-family="Noto Serif CJK TC, Songti TC, serif" font-size="78" fill="#2c221e" font-weight="bold" letter-spacing="18">雅言自通</text>
  <text x="400" y="348" text-anchor="middle" class="oc-lg" font-size="24" letter-spacing="3">Grā'  ngan  sbits  hlōng</text>

  <g transform="translate(400, 560)">
    <path class="wash" d="M -98,-88 C -106,-142 -66,-142 -72,-88 Z"/>
    <path class="wash" d="M 98,-88 C 106,-142 66,-142 72,-88 Z"/>
    <path fill="#fbf7ef" stroke="#2c221e" stroke-width="2" d="M -89,-96 C -94,-126 -76,-126 -79,-96 Z"/>
    <path fill="#fbf7ef" stroke="#2c221e" stroke-width="2" d="M 89,-96 C 94,-126 76,-126 79,-96 Z"/>
    <ellipse class="wash" cx="0" cy="-78" rx="126" ry="18"/>
    <path class="wash" d="M -116,-78 C -126,28 -78,94 0,94 C 78,94 126,28 116,-78 Z"/>
    <path class="ink-thin" d="M -114,-44 L 114,-44"/>
    <path class="ink-thin" d="M -110,-6 L 110,-6"/>
    <path class="ink-thin" d="M -92,-25 L -78,-25 L -78,-37 L -62,-37 L -62,-13 L -46,-13 L -46,-25 L -32,-25 L -32,-37 L -16,-37 L -16,-13 L 0,-13 L 0,-25 L 16,-25 L 16,-37 L 32,-37 L 32,-13 L 48,-13 L 48,-25 L 62,-25 L 62,-37 L 78,-37 L 78,-13 L 94,-13"/>
    <rect fill="#8c3a2b" x="-30" y="16" width="60" height="58" rx="5"/>
    <text x="0" y="42" text-anchor="middle" font-family="Noto Serif CJK TC, Songti TC, serif" font-size="22" fill="#fbf7ef" font-weight="bold">{seal_line1}</text>
    <text x="0" y="65" text-anchor="middle" font-family="Noto Serif CJK TC, Songti TC, serif" font-size="16" fill="#fbf7ef">{seal_line2}</text>
    <path class="wash" d="M -76,78 L -98,218 C -98,230 -68,230 -66,218 L -48,88 Z"/>
    <path class="wash" d="M 76,78 L 98,218 C 98,230 68,230 66,218 L 48,88 Z"/>
    <path class="wash" d="M -18,93 L -16,226 C -16,238 16,238 16,226 L 18,93 Z"/>
    <path class="ink-thin" d="M -175,238 Q 0,245 175,238"/>
  </g>

  <line class="accent-line" x1="250" y1="860" x2="550" y2="860"/>
  <text x="400" y="910" text-anchor="middle" font-family="Noto Serif CJK TC, Songti TC, serif" font-size="30" fill="#2c221e" font-weight="bold" letter-spacing="4">{vol_label}</text>
  <text x="400" y="952" text-anchor="middle" font-family="Noto Serif CJK TC, Songti TC, serif" font-size="21" fill="#5a3e2b" letter-spacing="3">{sub_label}</text>
  <text x="400" y="998" text-anchor="middle" class="oc" font-size="15">白一平・沙加爾上古音系校訂本</text>
"""
    return wrap_svg(800, 1100, f"雅言自通 {vol_label} 封面", body)


def make_ch08() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">二柄：典衣典冠與商鞅徙木</text>
  <!-- Left: Official Cap (冠) and Garment (衣) -->
  <g transform="translate(150, 142)">
    <path class="wash" d="M -42,-42 C -34,-74 34,-74 42,-42 L 48,-24 L -48,-24 Z"/>
    <line class="accent-line" x1="-56" y1="-34" x2="56" y2="-34"/>
    <path class="wash" d="M -52,6 L -22,-8 L 0,10 L 22,-8 L 52,6 L 44,34 L 28,28 L 28,62 L -28,62 L -28,28 L -44,34 Z"/>
    <path class="ink-thin" d="M -14,-2 L 10,34 M 14,-2 L 0,18"/>
    <text x="0" y="92" text-anchor="middle" class="label">冠與衣</text>
    <text x="0" y="109" text-anchor="middle" class="oc">k'ōr ・ 'rəj</text>
  </g>
  <!-- Center: Twin Handles (柄) -->
  <g transform="translate(310, 142)">
    <rect class="accent" x="-26" y="-58" width="14" height="106" rx="3"/>
    <rect class="wash" x="12" y="-58" width="14" height="106" rx="3"/>
    <path class="ink" d="M -40,-52 L -6,-52 L -12,-28 L -40,-34 Z"/>
    <path class="ink" d="M 40,-52 L 6,-52 L 12,-28 L 40,-34 Z"/>
    <text x="0" y="76" text-anchor="middle" class="label-sm">賞／刑</text>
    <text x="0" y="92" text-anchor="middle" class="label">二柄</text>
    <text x="0" y="109" text-anchor="middle" class="oc">prangs</text>
  </g>
  <!-- Right: Three-zhang timber pole (徙木) -->
  <g transform="translate(475, 142)">
    <rect class="wash" x="-10" y="-66" width="20" height="122" rx="2"/>
    <path class="ink-thin" d="M -42,56 L 42,56"/>
    <path class="accent-line" d="M -60,-10 L -22,-10 M -30,-18 L -22,-10 L -30,-2"/>
    <circle class="accent" cx="38" cy="-36" r="16"/>
    <text x="38" y="-31" text-anchor="middle" font-family="Noto Serif CJK TC, serif" font-size="13" fill="#fbf7ef" font-weight="bold">五十</text>
    <text x="0" y="92" text-anchor="middle" class="label">徙木予金</text>
    <text x="0" y="109" text-anchor="middle" class="oc">saj' mōk ・ la' krəm</text>
  </g>
"""
    return wrap_svg(600, 275, "韓昭侯典衣典冠與商鞅徙木", body)


def make_ch09() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">齊竽、棘刺削鋒與桃夭</text>
  <!-- Left: Yu reed organ (竽) -->
  <g transform="translate(135, 148)">
    <path class="wash" d="M -32,12 C -46,16 -46,56 0,56 C 46,56 46,16 32,12 Z"/>
    <path class="ink" d="M 30,36 L 64,22"/>
    <rect class="wash" x="-26" y="-66" width="8" height="80" rx="2"/>
    <rect class="wash" x="-15" y="-82" width="8" height="96" rx="2"/>
    <rect class="wash" x="-4" y="-72" width="8" height="86" rx="2"/>
    <rect class="wash" x="7" y="-86" width="8" height="100" rx="2"/>
    <rect class="wash" x="18" y="-60" width="8" height="74" rx="2"/>
    <text x="0" y="88" text-anchor="middle" class="label">竽</text>
    <text x="0" y="105" text-anchor="middle" class="oc">Gwra</text>
  </g>
  <!-- Center: Thorn tip & carving knife (棘刺・削) -->
  <g transform="translate(310, 148)">
    <path class="ink" d="M -52,44 Q -10,16 24,-42"/>
    <path class="accent-line" d="M 24,-42 L 42,-28"/>
    <path class="wash" d="M -18,-62 L 6,-44 L -2,-36 L -26,-54 Z"/>
    <path class="ink-thin" d="M -26,-54 L -54,-62 L -20,-42"/>
    <circle class="accent" cx="24" cy="-42" r="5"/>
    <text x="0" y="88" text-anchor="middle" class="label">棘刺與削</text>
    <text x="0" y="105" text-anchor="middle" class="oc">krək tsheks ・ sewk</text>
  </g>
  <!-- Right: Peach blossom branch (桃夭) -->
  <g transform="translate(480, 148)">
    <path class="ink" d="M -56,50 C -26,18 14,-8 52,-46"/>
    <path class="ink" d="M -10,10 C 8,16 28,22 46,16"/>
    <g transform="translate(-8,-10)">
      <circle class="accent" cx="0" cy="-10" r="7"/>
      <circle class="accent" cx="9" cy="-3" r="7"/>
      <circle class="accent" cx="6" cy="8" r="7"/>
      <circle class="accent" cx="-6" cy="8" r="7"/>
      <circle class="accent" cx="-9" cy="-3" r="7"/>
      <circle fill="#fbf7ef" cx="0" cy="0" r="4"/>
    </g>
    <g transform="translate(32,-26) scale(0.8)">
      <circle class="accent" cx="0" cy="-10" r="7"/>
      <circle class="accent" cx="9" cy="-3" r="7"/>
      <circle class="accent" cx="6" cy="8" r="7"/>
      <circle class="accent" cx="-6" cy="8" r="7"/>
      <circle class="accent" cx="-9" cy="-3" r="7"/>
      <circle fill="#fbf7ef" cx="0" cy="0" r="4"/>
    </g>
    <text x="0" y="88" text-anchor="middle" class="label">桃夭灼華</text>
    <text x="0" y="105" text-anchor="middle" class="oc">lāw 'raw ・ tak qwhrā</text>
  </g>
"""
    return wrap_svg(600, 275, "齊竽、棘刺削鋒與桃夭", body)


def make_ch10() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">曾子烹彘與五素一紫</text>
  <!-- Left: Cooking ding/pot & pig silhouette (彘) -->
  <g transform="translate(175, 148)">
    <path class="wash" d="M -62,-6 C -66,-34 -32,-48 16,-42 C 48,-38 66,-18 62,6 C 58,28 32,36 -18,34 C -48,32 -60,18 -62,-6 Z"/>
    <path class="wash" d="M -62,-8 L -80,0 L -64,14 Z"/>
    <path class="ink" d="M -42,30 L -46,56 M -18,34 L -18,56 M 24,32 L 26,56 M 44,24 L 48,54"/>
    <path class="ink-thin" d="M 62,-4 C 72,-14 78,2 68,6"/>
    <circle fill="#2c221e" cx="-46" cy="-14" r="3"/>
    <text x="0" y="88" text-anchor="middle" class="label">彘（信教之具）</text>
    <text x="0" y="105" text-anchor="middle" class="oc">lrats</text>
  </g>
  <!-- Right: Five bolts of plain silk vs one bolt of purple silk (五素一紫) -->
  <g transform="translate(430, 148)">
    <rect class="wash" x="-102" y="-42" width="24" height="76" rx="4"/>
    <rect class="wash" x="-72" y="-42" width="24" height="76" rx="4"/>
    <rect class="wash" x="-42" y="-42" width="24" height="76" rx="4"/>
    <rect class="wash" x="-12" y="-42" width="24" height="76" rx="4"/>
    <rect class="wash" x="18" y="-42" width="24" height="76" rx="4"/>
    <text x="-30" y="54" text-anchor="middle" class="label-sm">五素</text>
    <text x="58" y="-2" text-anchor="middle" class="title">=</text>
    <rect fill="#5d3f6a" stroke="#2c221e" stroke-width="2" x="76" y="-46" width="32" height="84" rx="4"/>
    <text x="92" y="54" text-anchor="middle" class="label-sm">一紫</text>
    <text x="4" y="88" text-anchor="middle" class="label">五素不得一紫</text>
    <text x="4" y="105" text-anchor="middle" class="oc">sāks ・ sdzej</text>
  </g>
"""
    return wrap_svg(600, 275, "曾子烹彘與五素一紫", body)


def make_ch11() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">衛國餘桃與社木社鼠</text>
  <!-- Left: Half-eaten peach (餘桃) -->
  <g transform="translate(160, 146)">
    <path class="wash" d="M 0,-46 C -42,-46 -62,-4 -40,34 C -24,60 0,62 0,62 C 0,62 24,60 40,34 C 62,-4 42,-46 0,-46 Z"/>
    <path fill="#fbf7ef" stroke="#8c3a2b" stroke-width="2.2" d="M 0,-46 C 42,-46 62,-4 40,34 C 24,60 0,62 0,62 C 12,38 4,14 14,-6 C 22,-22 10,-38 0,-46 Z"/>
    <path class="ink-thin" d="M 0,-46 C -4,-62 12,-70 24,-62"/>
    <text x="0" y="92" text-anchor="middle" class="label">餘桃</text>
    <text x="0" y="109" text-anchor="middle" class="oc">la  lāw</text>
  </g>
  <!-- Right: Earthen shrine tree with rat hole (社鼠) -->
  <g transform="translate(420, 148)">
    <!-- Altar mound (社) -->
    <path class="wash" d="M -92,62 L -74,10 L 74,10 L 92,62 Z"/>
    <!-- Sacred timber post -->
    <rect class="wash" x="-26" y="-68" width="52" height="82" rx="4"/>
    <path class="ink-thin" d="M -10,-52 L -10,4 M 10,-46 L 10,6"/>
    <!-- Rat hole and rat -->
    <ellipse fill="#2c221e" cx="0" cy="36" rx="20" ry="14"/>
    <path fill="#e9dfd0" stroke="#2c221e" stroke-width="1.6" d="M 8,40 C 26,34 40,26 48,36 C 54,44 38,50 18,46 Z"/>
    <path class="ink-thin" d="M 48,38 C 66,34 74,48 64,54"/>
    <!-- Smoke & water icons -->
    <path class="accent-line" d="M -60,-18 C -68,-34 -50,-42 -58,-58"/>
    <path class="ink-thin" d="M 56,-46 L 64,-26 M 68,-40 L 74,-20"/>
    <text x="0" y="90" text-anchor="middle" class="label">社木與社鼠</text>
    <text x="0" y="107" text-anchor="middle" class="oc">da' mōk ・ hla'</text>
  </g>
"""
    return wrap_svg(600, 275, "衛國餘桃與社木社鼠", body)


def make_ch12() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">吳起織組與碩鼠黍麥</text>
  <!-- Left: Woven silk band narrower than measure (織組・度) -->
  <g transform="translate(165, 146)">
    <rect class="wash" x="-88" y="-34" width="176" height="44" rx="2"/>
    <path class="ink-thin" d="M -88,-20 L 88,-20 M -88,-4 L 88,-4 M -64,-34 L -64,10 M -32,-34 L -32,10 M 0,-34 L 0,10 M 32,-34 L 32,10 M 64,-34 L 64,10"/>
    <!-- Ruler showing gap -->
    <line class="accent-line" x1="-88" y1="26" x2="88" y2="26"/>
    <line class="accent-line" x1="-88" y1="18" x2="-88" y2="34"/>
    <line class="accent-line" x1="88" y1="18" x2="88" y2="34"/>
    <text x="0" y="52" text-anchor="middle" class="label-sm">幅狹於度</text>
    <text x="0" y="90" text-anchor="middle" class="label">織組與度</text>
    <text x="0" y="107" text-anchor="middle" class="oc">tək tsā' ・ dāks</text>
  </g>
  <!-- Right: Large rat with millet/wheat stalks (碩鼠・黍麥) -->
  <g transform="translate(435, 146)">
    <!-- Wheat stalks -->
    <path class="ink" d="M -72,56 C -66,12 -52,-32 -40,-58"/>
    <path class="ink" d="M -52,56 C -48,16 -38,-22 -28,-48"/>
    <ellipse class="wash" cx="-46" cy="-36" rx="7" ry="12" transform="rotate(-20 -46 -36)"/>
    <ellipse class="wash" cx="-36" cy="-50" rx="6" ry="11" transform="rotate(15 -36 -50)"/>
    <!-- Big rat -->
    <path class="wash" d="M -18,22 C -12,-24 38,-26 62,4 C 78,24 68,48 40,52 C 12,56 -18,46 -18,22 Z"/>
    <circle class="wash" cx="4" cy="-8" r="10"/>
    <circle fill="#2c221e" cx="-6" cy="14" r="2.8"/>
    <path class="ink-thin" d="M 68,30 C 86,26 98,42 84,54"/>
    <text x="12" y="90" text-anchor="middle" class="label">碩鼠食麥</text>
    <text x="12" y="107" text-anchor="middle" class="oc">dak hla' ・ lək mrə̄k</text>
  </g>
"""
    return wrap_svg(600, 275, "吳起織組與碩鼠黍麥", body)


def make_ch13() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">《外儲說左上》竹簡原典</text>
  <!-- Wide unrolled bamboo scroll -->
  <g transform="translate(300, 144)">
    <rect class="wash" x="-210" y="-66" width="38" height="132" rx="3"/>
    <rect class="wash" x="-166" y="-66" width="38" height="132" rx="3"/>
    <rect class="wash" x="-122" y="-66" width="38" height="132" rx="3"/>
    <rect class="wash" x="-78" y="-66" width="38" height="132" rx="3"/>
    <rect class="wash" x="-34" y="-66" width="38" height="132" rx="3"/>
    <rect class="wash" x="10" y="-66" width="38" height="132" rx="3"/>
    <rect class="wash" x="54" y="-66" width="38" height="132" rx="3"/>
    <rect class="wash" x="98" y="-66" width="38" height="132" rx="3"/>
    <rect class="wash" x="142" y="-66" width="38" height="132" rx="3"/>
    <path class="accent-line" d="M -220,-42 L 190,-42"/>
    <path class="accent-line" d="M -220,42 L 190,42"/>
    <text x="-191" y="6" text-anchor="middle" class="label">經</text>
    <text x="-147" y="6" text-anchor="middle" class="label">履</text>
    <text x="-103" y="6" text-anchor="middle" class="label">櫝</text>
    <text x="-59" y="6" text-anchor="middle" class="label">珠</text>
    <text x="-15" y="6" text-anchor="middle" class="label">彘</text>
    <text x="29" y="6" text-anchor="middle" class="label">棘</text>
    <text x="73" y="6" text-anchor="middle" class="label">削</text>
    <text x="117" y="6" text-anchor="middle" class="label">傳</text>
    <text x="161" y="6" text-anchor="middle" class="label">信</text>
    <text x="0" y="96" text-anchor="middle" class="label">原典合讀：經與傳</text>
    <text x="0" y="113" text-anchor="middle" class="oc">klēng  ・  drons</text>
  </g>
"""
    return wrap_svg(600, 275, "《外儲說左上》竹簡原典圖", body)


def make_ch14() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">石邑百仞深澗與齊宣王強弓</text>
  <!-- Left: Steep deep ravine (深澗) -->
  <g transform="translate(165, 148)">
    <path class="wash" d="M -112,-58 L -34,-58 L -18,62 L -112,62 Z"/>
    <path class="wash" d="M 112,-58 L 34,-58 L 18,62 L 112,62 Z"/>
    <path class="accent-line" d="M 0,-50 L 0,52"/>
    <path class="accent-line" d="M -8,-40 L 0,-50 L 8,-40 M -8,42 L 0,52 L 8,42"/>
    <text x="0" y="88" text-anchor="middle" class="label">百仞深澗</text>
    <text x="0" y="105" text-anchor="middle" class="oc">prāk nəns hləm krāns</text>
  </g>
  <!-- Right: Recurve bow & arrow (強弓・射) -->
  <g transform="translate(435, 148)">
    <path class="ink" stroke-width="3.5" d="M -38,-68 C -22,-32 14,-18 18,0 C 14,18 -22,32 -38,68"/>
    <line class="ink-thin" x1="-38" y1="-68" x2="-38" y2="68"/>
    <line class="accent-line" x1="-68" y1="0" x2="62" y2="0"/>
    <polygon fill="#8c3a2b" points="62,-5 78,0 62,5"/>
    <text x="0" y="88" text-anchor="middle" class="label">強弓與射</text>
    <text x="0" y="105" text-anchor="middle" class="oc">gang kwəng ・ laks</text>
  </g>
"""
    return wrap_svg(600, 275, "石邑百仞深澗與齊宣王強弓", body)


def make_ch02_tang_shi() -> str:
    body = """
  <text x="300" y="36" text-anchor="middle" class="title">外堂與內室</text>
  <!-- Courtyard perimeter -->
  <rect class="ink" x="78" y="64" width="444" height="178" rx="4"/>
  <!-- Inner Room (室) - North / Top -->
  <rect class="wash" x="150" y="72" width="300" height="58" rx="2"/>
  <text x="300" y="99" text-anchor="middle" class="label">內室（臥房）</text>
  <text x="300" y="118" text-anchor="middle" class="oc">stit</text>
  <!-- Outer Hall (堂) - Middle -->
  <rect class="wash" x="120" y="130" width="360" height="52" rx="2"/>
  <line class="accent-line" x1="120" y1="182" x2="270" y2="182"/>
  <line class="accent-line" x1="330" y1="182" x2="480" y2="182"/>
  <!-- Steps down to courtyard -->
  <rect class="ink-thin" x="274" y="182" width="52" height="6"/>
  <rect class="ink-thin" x="274" y="188" width="52" height="6"/>
  <text x="300" y="155" text-anchor="middle" class="label">外堂（議事）</text>
  <text x="300" y="172" text-anchor="middle" class="oc">dāng</text>
  <!-- Courtyard (庭) -->
  <text x="300" y="218" text-anchor="middle" class="label">庭</text>
  <text x="300" y="233" text-anchor="middle" class="oc">dēng</text>
  <!-- Gate (門) - South / Bottom -->
  <rect fill="#fbf7ef" stroke="#fbf7ef" stroke-width="4" x="268" y="236" width="64" height="12"/>
  <line class="accent-line" x1="268" y1="242" x2="288" y2="242"/>
  <line class="accent-line" x1="312" y1="242" x2="332" y2="242"/>
  <text x="300" y="264" text-anchor="middle" class="label-sm">門　mə̄r</text>
"""
    return wrap_svg(600, 278, "外堂與內室平面圖", body)


def make_ch03_family_dialogue() -> str:
    body = """
  <text x="300" y="36" text-anchor="middle" class="title">堂上論學：吾汝與此彼</text>
  <!-- Left: Bamboo slips (此書) -->
  <g transform="translate(148, 146)">
    <rect class="wash" x="-52" y="-44" width="16" height="88" rx="2"/>
    <rect class="wash" x="-32" y="-44" width="16" height="88" rx="2"/>
    <rect class="wash" x="-12" y="-44" width="16" height="88" rx="2"/>
    <rect class="wash" x="8" y="-44" width="16" height="88" rx="2"/>
    <rect class="wash" x="28" y="-44" width="16" height="88" rx="2"/>
    <path class="accent-line" d="M -56,-22 L 48,-22 M -56,22 L 48,22"/>
    <text x="-4" y="72" text-anchor="middle" class="label">此（書）</text>
    <text x="-4" y="89" text-anchor="middle" class="oc">tshej'  sta</text>
  </g>
  <!-- Center: Scholar's low desk & mat (吾 / 汝) -->
  <g transform="translate(300, 146)">
    <rect class="wash" x="-56" y="4" width="112" height="14" rx="2"/>
    <path class="ink-thin" d="M -42,18 L -42,46 M 42,18 L 42,46"/>
    <line class="ink" x1="-58" y1="46" x2="58" y2="46"/>
    <text x="-42" y="-44" text-anchor="middle" class="label-sm">吾</text>
    <text x="-42" y="-28" text-anchor="middle" class="oc">ngā</text>
    <text x="42" y="-44" text-anchor="middle" class="label-sm">汝</text>
    <text x="42" y="-28" text-anchor="middle" class="oc">na'</text>
    <path class="accent-line" d="M -26,-38 L 26,-38"/>
    <text x="0" y="72" text-anchor="middle" class="label">堂案</text>
    <text x="0" y="89" text-anchor="middle" class="oc">dāng  ・  'āns</text>
  </g>
  <!-- Right: Second bamboo slip scroll (彼書) -->
  <g transform="translate(456, 146)">
    <rect class="wash" x="-52" y="-40" width="15" height="80" rx="2"/>
    <rect class="wash" x="-33" y="-40" width="15" height="80" rx="2"/>
    <rect class="wash" x="-14" y="-40" width="15" height="80" rx="2"/>
    <rect class="wash" x="5" y="-40" width="15" height="80" rx="2"/>
    <rect class="wash" x="24" y="-40" width="15" height="80" rx="2"/>
    <path class="ink-thin" d="M -56,-20 L 44,-20 M -56,20 L 44,20"/>
    <text x="-6" y="72" text-anchor="middle" class="label">彼（書）</text>
    <text x="-6" y="89" text-anchor="middle" class="oc">paj'  sta</text>
  </g>
"""
    return wrap_svg(600, 268, "堂上論學：吾汝與此彼", body)


def make_ch04_taopen_kuzhi() -> str:
    body = """
  <text x="300" y="38" text-anchor="middle" class="title">陶盆與枯枝</text>
  <!-- Left: Cracked clay basin (陶盆, NO xiesheng arrow) -->
  <g transform="translate(175, 148)">
    <path class="wash" d="M -96,-24 C -86,46 -56,70 0,70 C 56,70 86,46 96,-24 Z"/>
    <ellipse fill="#fbf7ef" stroke="#2c221e" stroke-width="2.2" cx="0" cy="-24" rx="96" ry="18"/>
    <path class="accent-line" d="M -18,-8 L -8,14 L -22,34 L -10,56 L -16,69"/>
    <path class="accent-line" d="M -8,14 L 18,28 L 28,48"/>
    <path class="wash" d="M 74,56 L 110,48 L 102,74 L 76,70 Z"/>
    <text x="0" y="98" text-anchor="middle" class="label">陶盆（盆折 det）</text>
    <text x="0" y="115" text-anchor="middle" class="oc">lū  bə̄n</text>
  </g>
  <!-- Right: Snapped dry twig (枯枝) -->
  <g transform="translate(445, 148)">
    <!-- Left twig half -->
    <path class="ink" stroke-width="4" d="M -94,28 L -10,-6"/>
    <path class="ink-thin" d="M -62,15 L -74,-12 M -44,8 L -32,-18"/>
    <!-- Right twig half angled downward after snapping -->
    <path class="ink" stroke-width="4" d="M 10,-6 L 94,30"/>
    <path class="ink-thin" d="M 42,8 L 58,-14 M 66,18 L 80,6"/>
    <!-- Snap accent lines -->
    <path class="accent-line" d="M -4,-28 L 0,-12 L 8,-24"/>
    <path class="accent-line" d="M -6,12 L 0,2 L 6,14"/>
    <text x="0" y="98" text-anchor="middle" class="label">枯枝（手折 tet）</text>
    <text x="0" y="115" text-anchor="middle" class="oc">khā  ke</text>
  </g>
"""
    return wrap_svg(600, 280, "陶盆與枯枝", body)


def make_ch05_city_wall_rope() -> str:
    body = """
  <text x="300" y="36" text-anchor="middle" class="title">繩度城郭</text>
  <!-- City gate tower -->
  <g transform="translate(220, 148)">
    <!-- Wall blocks -->
    <rect class="wash" x="-132" y="-12" width="264" height="72" rx="2"/>
    <!-- Gate arch -->
    <path fill="#fbf7ef" stroke="#2c221e" stroke-width="2" d="M -26,60 L -26,18 C -26,-2 26,-2 26,18 L 26,60 Z"/>
    <!-- Battlements -->
    <path class="wash" d="M -132,-12 L -132,-26 L -108,-26 L -108,-12 L -84,-12 L -84,-26 L -60,-26 L -60,-12 L -36,-12 L -36,-26 L 36,-26 L 36,-12 L 60,-12 L 60,-26 L 84,-26 L 84,-12 L 108,-12 L 108,-26 L 132,-26 L 132,-12 Z"/>
    <!-- Watchtower roof -->
    <path class="wash" d="M -48,-26 L -40,-58 L 40,-58 L 48,-26 Z"/>
    <path class="accent-line" d="M -66,-58 Q 0,-78 66,-58"/>
    <text x="0" y="86" text-anchor="middle" class="label">新鄭城郭</text>
    <text x="0" y="103" text-anchor="middle" class="oc">deng  ・  kwāk</text>
  </g>
  <!-- Measuring cord & stakes -->
  <g transform="translate(465, 148)">
    <line class="ink" x1="-58" y1="-26" x2="-58" y2="54"/>
    <line class="ink" x1="58" y1="-26" x2="58" y2="54"/>
    <path class="accent-line" stroke-width="2.6" d="M -58,0 C -26,14 26,-12 58,0"/>
    <line class="ink-thin" x1="-28" y1="-4" x2="-28" y2="12"/>
    <line class="ink-thin" x1="0" y1="-8" x2="0" y2="8"/>
    <line class="ink-thin" x1="28" y1="-8" x2="28" y2="8"/>
    <text x="0" y="86" text-anchor="middle" class="label">以繩度之</text>
    <text x="0" y="103" text-anchor="middle" class="oc">mrəng  ・  dāk / dāks</text>
  </g>
"""
    return wrap_svg(600, 276, "以繩度新鄭城郭圖", body)


def make_ch06_hall_debate() -> str:
    body = """
  <text x="300" y="36" text-anchor="middle" class="title">外堂辨政：禮與法</text>
  <!-- Left: Ritual tripod & bamboo slips (禮) -->
  <g transform="translate(165, 148)">
    <path class="wash" d="M -48,-24 L 48,-24 C 52,18 32,36 0,36 C -32,36 -52,18 -48,-24 Z"/>
    <ellipse fill="#fbf7ef" stroke="#2c221e" stroke-width="2" cx="0" cy="-24" rx="48" ry="10"/>
    <path class="ink" d="M -28,32 L -36,64 M 28,32 L 36,64 M 0,36 L 0,66"/>
    <path class="ink-thin" d="M -40,-34 C -44,-54 -24,-54 -28,-34 M 40,-34 C 44,-54 24,-54 28,-34"/>
    <text x="0" y="90" text-anchor="middle" class="label">禮（伯明）</text>
    <text x="0" y="107" text-anchor="middle" class="oc">rīj'</text>
  </g>
  <!-- Center divider & tokens 夫 / 然 -->
  <g transform="translate(300, 148)">
    <line class="ink-thin" stroke-dasharray="4,4" x1="0" y1="-64" x2="0" y2="62"/>
    <rect class="bg" x="-34" y="-36" width="68" height="28" rx="4"/>
    <text x="0" y="-17" text-anchor="middle" class="label-sm">夫 ba</text>
    <rect class="bg" x="-34" y="8" width="68" height="28" rx="4"/>
    <text x="0" y="27" text-anchor="middle" class="label-sm">然 nan</text>
  </g>
  <!-- Right: Measuring square & tally slips (法) -->
  <g transform="translate(435, 148)">
    <path class="wash" d="M -52,-38 L 48,-38 L 48,-18 L -32,-18 L -32,56 L -52,56 Z"/>
    <line class="ink-thin" x1="-12" y1="-38" x2="-12" y2="-28"/>
    <line class="ink-thin" x1="8" y1="-38" x2="8" y2="-28"/>
    <line class="ink-thin" x1="28" y1="-38" x2="28" y2="-28"/>
    <rect class="wash" x="-4" y="0" width="54" height="54" rx="2"/>
    <line class="accent-line" x1="6" y1="16" x2="40" y2="16"/>
    <line class="accent-line" x1="6" y1="28" x2="40" y2="28"/>
    <line class="accent-line" x1="6" y1="40" x2="40" y2="40"/>
    <text x="0" y="90" text-anchor="middle" class="label">法（仲游）</text>
    <text x="0" y="107" text-anchor="middle" class="oc">pkap</text>
  </g>
"""
    return wrap_svg(600, 280, "外堂辨政：禮與法", body)


def make_ch07_xishi_taopen() -> str:
    body = """
  <text x="300" y="36" text-anchor="middle" class="title">新鄭西市：陶肆與錢幣</text>
  <!-- Left: Market banner & stacked pottery basins (市肆・陶盆) -->
  <g transform="translate(175, 150)">
    <!-- Market pole & pennant -->
    <line class="ink" x1="-108" y1="-64" x2="-108" y2="62"/>
    <path class="wash" d="M -108,-60 L -54,-52 L -62,-22 L -108,-26 Z"/>
    <text x="-84" y="-36" text-anchor="middle" class="label-sm">市</text>
    <!-- Two stacked clay basins -->
    <path class="wash" d="M -38,14 C -32,54 -14,66 26,66 C 66,66 84,54 90,14 Z"/>
    <ellipse fill="#fbf7ef" stroke="#2c221e" stroke-width="2" cx="26" cy="14" rx="64" ry="12"/>
    <path class="wash" d="M -26,-24 C -20,8 -4,18 26,18 C 56,18 72,8 78,-24 Z"/>
    <ellipse fill="#fbf7ef" stroke="#2c221e" stroke-width="2" cx="26" cy="-24" rx="52" ry="10"/>
    <text x="10" y="92" text-anchor="middle" class="label">西市陶盆</text>
    <text x="10" y="109" text-anchor="middle" class="oc">də'  ・  bə̄n</text>
  </g>
  <!-- Right: Warring States bronze spade coins on cord (錢) & hemp sandals (履) -->
  <g transform="translate(442, 150)">
    <!-- Cord -->
    <path class="accent-line" d="M -90,-36 Q 0,-56 90,-36"/>
    <!-- Three Warring States spade coins (布幣/錢) -->
    <g transform="translate(-52, -16)">
      <path class="wash" d="M -6,-26 L 6,-26 L 8,-10 L 18,-6 L 16,28 L 4,28 L 2,12 L -2,12 L -4,28 L -16,28 L -18,-6 L -8,-10 Z"/>
      <circle fill="#fbf7ef" stroke="#2c221e" stroke-width="1.4" cx="0" cy="-18" r="2.6"/>
    </g>
    <g transform="translate(0, -20)">
      <path class="wash" d="M -6,-26 L 6,-26 L 8,-10 L 18,-6 L 16,28 L 4,28 L 2,12 L -2,12 L -4,28 L -16,28 L -18,-6 L -8,-10 Z"/>
      <circle fill="#fbf7ef" stroke="#2c221e" stroke-width="1.4" cx="0" cy="-18" r="2.6"/>
    </g>
    <g transform="translate(52, -16)">
      <path class="wash" d="M -6,-26 L 6,-26 L 8,-10 L 18,-6 L 16,28 L 4,28 L 2,12 L -2,12 L -4,28 L -16,28 L -18,-6 L -8,-10 Z"/>
      <circle fill="#fbf7ef" stroke="#2c221e" stroke-width="1.4" cx="0" cy="-18" r="2.6"/>
    </g>
    <!-- Small hemp sandal below -->
    <path class="ink" d="M -54,48 C -36,64 34,64 56,48 C 46,36 16,38 -12,40 C -34,42 -48,38 -54,48 Z"/>
    <path class="ink-thin" d="M -32,44 C -22,26 8,24 22,42"/>
    <text x="0" y="92" text-anchor="middle" class="label">銅錢與麻履</text>
    <text x="0" y="109" text-anchor="middle" class="oc">dzan  ・  rij'</text>
  </g>
"""
    return wrap_svg(600, 278, "新鄭西市陶肆與銅錢麻履", body)


def make_ch10_suoyi_shiyi() -> str:
    body = """
  <text x="300" y="36" text-anchor="middle" class="title">因果與時移：所以・是以</text>
  <!-- Left box: Cause / Reason (所以) -->
  <g transform="translate(155, 146)">
    <rect class="wash" x="-112" y="-62" width="224" height="118" rx="6"/>
    <text x="0" y="-32" text-anchor="middle" class="label">所以（原由／憑藉）</text>
    <text x="0" y="-12" text-anchor="middle" class="oc">sqhra'  lə'</text>
    <line class="ink-thin" x1="-88" y1="2" x2="88" y2="2"/>
    <text x="0" y="24" text-anchor="middle" class="label-sm">釋耒守株・信死度</text>
    <text x="0" y="44" text-anchor="middle" class="label-sm">知民情・因時而變</text>
  </g>
  <!-- Center connecting arrow (時移勢異) -->
  <g transform="translate(300, 146)">
    <line class="accent-line" stroke-width="3" x1="-26" y1="-4" x2="20" y2="-4"/>
    <polygon fill="#8c3a2b" points="18,-11 32,-4 18,3"/>
    <text x="0" y="-22" text-anchor="middle" class="label-sm">時移</text>
    <text x="0" y="24" text-anchor="middle" class="oc">də</text>
  </g>
  <!-- Right box: Consequence (是以) -->
  <g transform="translate(445, 146)">
    <rect class="wash" x="-112" y="-62" width="224" height="118" rx="6"/>
    <text x="0" y="-32" text-anchor="middle" class="label">是以（因此／結果）</text>
    <text x="0" y="-12" text-anchor="middle" class="oc">de'  lə'</text>
    <line class="ink-thin" x1="-88" y1="2" x2="88" y2="2"/>
    <text x="0" y="24" text-anchor="middle" class="label-sm">田荒見笑・不得履</text>
    <text x="0" y="44" text-anchor="middle" class="label-sm">天下歸之・邦國安</text>
  </g>
  <!-- Bottom caption -->
  <text x="300" y="242" text-anchor="middle" class="label-sm">先言「所以」明其本因，後承「是以」斷其所終</text>
"""
    return wrap_svg(600, 270, "所以與是以因果對照圖", body)


def make_ch12_baigong_gugou() -> str:
    body = """
  <text x="300" y="36" text-anchor="middle" class="title">百工鼓橐與鑄金</text>
  <!-- Left: Bellows (橐) & bronze furnace (爐火) -->
  <g transform="translate(175, 150)">
    <!-- Leather bellows (橐) -->
    <path class="wash" d="M -112,26 C -112,-14 -72,-28 -44,-14 L -44,34 C -72,44 -112,40 -112,26 Z"/>
    <path class="ink-thin" d="M -92,-10 L -92,34 M -72,-14 L -72,36"/>
    <!-- Air pipe -->
    <rect class="wash" x="-44" y="6" width="38" height="12"/>
    <!-- Clay melting furnace -->
    <path class="wash" d="M -6,58 L -6,-18 C 12,-28 66,-28 84,-18 L 84,58 Z"/>
    <!-- Flames -->
    <path class="accent" d="M 18,-22 C 14,-48 30,-56 38,-72 C 48,-54 64,-44 58,-22 C 48,-30 30,-30 18,-22 Z"/>
    <text x="-4" y="92" text-anchor="middle" class="label">鼓橐鎔金</text>
    <text x="-4" y="109" text-anchor="middle" class="oc">kā'  ・  thāk  ・  Grong  ・  krəm</text>
  </g>
  <!-- Right: Cast bronze bell (鐘) & hammer (錘) -->
  <g transform="translate(442, 150)">
    <!-- Hanging bronze bell (編鐘) -->
    <line class="ink" x1="-68" y1="-58" x2="68" y2="-58"/>
    <line class="ink" x1="-18" y1="-58" x2="-18" y2="-34"/>
    <path class="wash" d="M -42,-34 L 6,-34 L 20,44 C 2,36 -38,36 -56,44 Z"/>
    <circle fill="#2c221e" cx="-30" cy="-14" r="3"/>
    <circle fill="#2c221e" cx="-18" cy="-14" r="3"/>
    <circle fill="#2c221e" cx="-6" cy="-14" r="3"/>
    <circle fill="#2c221e" cx="-30" cy="4" r="3"/>
    <circle fill="#2c221e" cx="-18" cy="4" r="3"/>
    <circle fill="#2c221e" cx="-6" cy="4" r="3"/>
    <!-- Hammer -->
    <line class="ink" stroke-width="3" x1="36" y1="50" x2="72" y2="-16"/>
    <rect class="accent" x="56" y="-26" width="32" height="16" rx="2" transform="rotate(28 72 -18)"/>
    <text x="10" y="92" text-anchor="middle" class="label">鑄鐘成音</text>
    <text x="10" y="109" text-anchor="middle" class="oc">tus  ・  tong  ・  deng  ・  qrəm</text>
  </g>
"""
    return wrap_svg(600, 278, "百工鼓橐鎔金與鑄鐘圖", body)


def main():
    assets = {
        "cover.svg": make_cover(),
        "cover_ch1-6.svg": make_cover_variant("卷一・試讀本", "第一至六課　虛詞築基・直讀雅言", "試讀", "一至六"),
        "cover_ch1-12.svg": make_cover_variant("卷一・第一至十二課", "虛詞築基・諧聲入門・先秦寓言", "卷一", "十二課"),
        "cover_ch1-14.svg": make_cover_variant("卷一・新鄭篇", "第一至十四課　直讀雅言・無注自通"),
        "cover_ch1-30.svg": make_cover_variant("卷一・新鄭篇（全三十課）", "第一至三十課　虛詞築基・諧聲先秦・原典直讀", "新鄭", "三十課"),
        "cover_ch8-14.svg": make_cover_variant("卷一・續篇", "第八至十四課　韓非寓言與詩經原典", "雅言", "卷一"),
        "ch01_seven_states_ding.svg": make_ch01(),
        "ch02_tang_shi.svg": make_ch02_tang_shi(),
        "ch03_family_dialogue.svg": make_ch03_family_dialogue(),
        "ch04_taopen_kuzhi.svg": make_ch04_taopen_kuzhi(),
        "ch05_city_wall_rope.svg": make_ch05_city_wall_rope(),
        "ch06_hall_debate.svg": make_ch06_hall_debate(),
        "ch07_xishi_taopen.svg": make_ch07_xishi_taopen(),
        "ch10_suoyi_shiyi.svg": make_ch10_suoyi_shiyi(),
        "ch12_baigong_gugou.svg": make_ch12_baigong_gugou(),
        "ch02_taopen_jiance.svg": make_ch02(),
        "ch03_lv_duchi.svg": make_ch03(),
        "ch04_lei_zhu_tu.svg": make_ch04(),
        "ch05_mao_dun.svg": make_ch05(),
        "ch06_tangyu_zhenshi.svg": make_ch06(),
        "ch07_du_zhu.svg": make_ch07_du_zhu(),
        "ch07_jiuzhi_huweng.svg": make_ch07_jiu(),
        "ch08_erbing_ximu.svg": make_ch08(),
        "ch09_yu_jici_taoyao.svg": make_ch09(),
        "ch10_zhi_zibo.svg": make_ch10(),
        "ch11_yutao_sheshu.svg": make_ch11(),
        "ch12_zhizu_shuoshu.svg": make_ch12(),
        "ch13_waichushuo_jian.svg": make_ch13(),
        "ch14_shenjian_qiangong.svg": make_ch14(),
    }
    for name, content in assets.items():
        (IMG_DIR / name).write_text(content, encoding="utf-8")
        print(f"Generated {IMG_DIR / name} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
