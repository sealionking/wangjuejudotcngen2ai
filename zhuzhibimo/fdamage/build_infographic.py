# -*- coding: utf-8 -*-
"""Build a single-file, self-contained HTML long-image infographic."""
import base64
import html
from io import BytesIO
from pathlib import Path

from PIL import Image

ROOT = Path("Y:/jueju-portal/wangjuejudotcngen2ai/zhuzhibimo/fdamage")
IMG_DIR = ROOT / "generated-images"
OUT_HTML = Path("C:/Users/wangj/.workbuddy/Fdamage_golden_quotes.html")

QUOTES = [
    {
        "theme": "关于缘起",
        "quote": "我们的价格是被扭曲了的，被故意压低了的，这导致我们的产品出口有竞争力，同时它其实也意味着是我们在补贴外国消费者呀，拿我们的劳动时间，我们的资源，我们的环境。",
        "interpret": "作者从外媒用购买力平价算出人民币汇率“应为 4.2”谈起，直觉意识到中国国内价格本身已被系统性压低，于是提出 Fdamage，用来度量这种“被损害”的程度。",
        "img": IMG_DIR / "Minimalist_fine_art_pencil_ske_2026-08-01T08-41-02.png",
    },
    {
        "theme": "关于定义",
        "quote": "所谓价格损益 Fdamage，最受损的是经济体里最没有议价能力的人和群体。",
        "interpret": "Fdamage 不是抽象公式，它最终落在具体的人身上：谁最缺乏议价权，谁就承担最大的价格损害。",
        "img": IMG_DIR / "Minimalist_fine_art_pencil_ske_2026-08-01T08-56-28.png",
    },
    {
        "theme": "关于公平与效率",
        "quote": "Economy 研究的是效率问题，而 Fdamage 研究的是公平问题。",
        "interpret": "作者把 Fdamage 定位为对经典经济学的补充与升级：经济学解释“怎么把饼做大”，Fdamage 解释“饼怎么分、谁吃了亏”。",
        "img": IMG_DIR / "q03tree" / "Minimalist_fine_art_pencil_ske_2026-08-01T09-11-10.png",
    },
    {
        "theme": "关于“中国模式”",
        "quote": "这个世界从来不存在中国模式，只是剥削（这一模式）的转移。",
        "interpret": "作者认为“中国模式”并非特殊的制度创新，而是全球范围内剥削关系在地理与制度结构上的重新配置。",
        "img": IMG_DIR / "q03" / "Minimalist_fine_art_pencil_ske_2026-08-01T09-06-14.png",
    },
    {
        "theme": "关于工具中性",
        "quote": "工具总是通过人起作用。技术进步本身不自动带来福祉。",
        "interpret": "T（工具水平）没有道德立场：在刚性结构中技术放大 Fdamage，在柔性结构中才可能降低 Fdamage；AI 亦不例外。",
        "img": IMG_DIR / "Minimalist_fine_art_pencil_ske_2026-08-01T08-56-29.png",
    },
    {
        "theme": "关于吃苦耐劳",
        "quote": "吃苦耐劳就是 Fdamage 的一种成因。",
        "interpret": "常被褒扬的“吃苦耐劳”在 Fdamage 框架下是一种退行性生存策略，它让劳动者成为系统低成本的燃料。",
        "img": IMG_DIR / "Minimalist_fine_art_pencil_ske_2026-08-01T09-18-34.png",
    },
    {
        "theme": "关于补贴外国",
        "quote": "中国的劳动者，是全球廉价商品的最初能量供应者。",
        "interpret": "中国制造低价横扫全球，代价由国内劳动者以低工资、长工时、缺福利预先支付，本质是用国内损害补贴国外消费者。",
        "img": IMG_DIR / "Minimalist_fine_art_pencil_ske_2026-08-01T09-19-06.png",
    },
    {
        "theme": "关于算法囚笼",
        "quote": "系统不再需要强制你干活，它只需要利用你的生活压力，通过算法给你推送一个你“不得不接”的价格。",
        "interpret": "算法时代的一级价格歧视精准识别个体的“保留价格”，让剥削看似“自由接单”，实则是生活压力的计算性提取。",
        "img": IMG_DIR / "Minimalist_fine_art_pencil_ske_2026-08-01T09-19-36.png",
    },
    {
        "theme": "关于生产率幻觉",
        "quote": "全要素生产率（TFP）增长了，但福祉没有增长，增量被结构截留。这就是“全要素生产率幻觉”。",
        "interpret": "工具进步未必改善个体处境；若种内结构刚性，技术进步的红利会被结构截留，只表现为统计指标上升。",
        "img": IMG_DIR / "q09" / "Minimalist_fine_art_pencil_ske_2026-08-01T09-15-20.png",
    },
    {
        "theme": "关于应然汇率",
        "quote": "引入 Fdamage 是看清中国价格真相的唯一路径。",
        "interpret": "传统 PPP 用“受损价格”计算汇率会夸大人民币实力；只有还原 Fdamage，才能找到应然汇率与资产定价的真实锚点。",
        "img": IMG_DIR / "Minimalist_fine_art_pencil_ske_2026-08-01T09-20-05.png",
    },
    {
        "theme": "关于全球化",
        "quote": "成也 Fdamage，败也 Fdamage。",
        "interpret": "全球化本质是低 Fdamage 区域向高 Fdamage 区域套利；当高 Fdamage 区域达到生物极限，这套套利机制必然物理性断裂。",
        "img": IMG_DIR / "Minimalist_fine_art_pencil_ske_2026-08-01T09-20-35.png",
    },
    {
        "theme": "关于躺平与奇点态",
        "quote": "价格信号彻底断裂，给任何价格都无法达成交易。给多少钱都不干。",
        "interpret": "当个体留存逼近生存红线，生物体进入节能模式，价格机制失效；这不是懒惰，而是负收益环境下的生物物理学反应。",
        "img": IMG_DIR / "Minimalist_fine_art_pencil_ske_2026-08-01T09-21-05.png",
    },
    {
        "theme": "关于历史周期律",
        "quote": "古代的违约叫“造反”，现代的违约叫“躺平”或“断供”。",
        "interpret": "王朝更替与当代“躺平”在 Fdamage 框架下是同一现象：当劳动产出低于生存成本加结构扣除，理性选择就是违约。",
        "img": IMG_DIR / "Minimalist_fine_art_pencil_ske_2026-08-01T09-21-32.png",
    },
    {
        "theme": "关于国家元结构",
        "quote": "国家是 Fdamage 的“总阀门”。",
        "interpret": "国家体制设定微观结构的硬度上限；在刚性元结构下，任何企业、个体的柔性努力都难以突破系统性的损价能力。",
        "img": IMG_DIR / "Minimalist_fine_art_pencil_ske_2026-08-01T09-21-58.png",
    },
    {
        "theme": "关于AI陷阱",
        "quote": "在刚性结构中，AI 只会带来“极限的内卷”。",
        "interpret": "AI 作为超强工具，若分配结构不变，只会放大对个体的捕获与管控，加速系统脆性断裂而非普遍富裕。",
        "img": IMG_DIR / "Minimalist_fine_art_pencil_ske_2026-08-01T09-22-55.png",
    },
    {
        "theme": "关于福利与选择",
        "quote": "既然可以廉价倾销去补贴外国消费者，为什么不能提高本国劳动人民的福利待遇呢？",
        "interpret": "这是对政策选择的直接反问：同样的资源既可用于补贴国外，也可用于抬高国内劳动者留存 W，降低 Fdamage。",
        "img": IMG_DIR / "Minimalist_fine_art_pencil_ske_2026-08-01T09-23-21.png",
    },
]


def img_to_jpeg_datauri(path: Path, quality: int = 82) -> str:
    im = Image.open(path)
    if im.mode in ("RGBA", "P"):
        im = im.convert("RGB")
    buf = BytesIO()
    im.save(buf, format="JPEG", quality=quality, optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/jpeg;base64,{b64}"


def build_html() -> str:
    parts = []
    parts.append("<!DOCTYPE html>")
    parts.append('<html lang="zh-CN">')
    parts.append("<head>")
    parts.append('  <meta charset="UTF-8">')
    parts.append('  <meta name="viewport" content="width=device-width, initial-scale=1.0">')
    parts.append("  <title>Fdamage · 金句长图</title>")
    parts.append("  <style>")
    parts.append(
        """
        * { margin: 0; padding: 0; box-sizing: border-box; }
        html { scroll-behavior: smooth; }
        body {
            font-family: "Songti SC", "STSong", "SimSun", "Noto Serif SC", "Source Han Serif SC", Georgia, serif;
            background: #faf9f7;
            color: #1a1a1a;
            line-height: 1.85;
            letter-spacing: 0.02em;
        }
        .wrap {
            max-width: 720px;
            margin: 0 auto;
            padding: 0 24px 120px;
        }
        .cover {
            padding: 120px 0 100px;
            text-align: center;
            border-bottom: 1px solid #e0ddd6;
            margin-bottom: 80px;
        }
        .cover-kicker {
            font-size: 14px;
            color: #8c8376;
            text-transform: uppercase;
            letter-spacing: 0.18em;
            margin-bottom: 28px;
        }
        .cover h1 {
            font-size: 56px;
            font-weight: 700;
            line-height: 1.15;
            margin-bottom: 18px;
            letter-spacing: 0.04em;
        }
        .cover-sub {
            font-size: 22px;
            color: #4a4a4a;
            font-weight: 400;
            margin-bottom: 60px;
        }
        .cover-meta {
            font-size: 14px;
            color: #8c8376;
            line-height: 1.8;
        }
        .card {
            margin-bottom: 110px;
        }
        .card-img {
            display: block;
            width: 100%;
            height: auto;
            margin-bottom: 36px;
            background: #fff;
            border: 1px solid #eceae5;
        }
        .card-header {
            display: flex;
            align-items: baseline;
            gap: 14px;
            margin-bottom: 18px;
        }
        .card-num {
            font-size: 14px;
            font-weight: 600;
            color: #8c8376;
            letter-spacing: 0.1em;
        }
        .card-theme {
            font-size: 14px;
            color: #6b6359;
            letter-spacing: 0.08em;
        }
        .card-quote {
            font-size: 29px;
            font-weight: 700;
            line-height: 1.55;
            margin-bottom: 26px;
            color: #111;
        }
        .card-note {
            font-size: 16px;
            color: #5a5a5a;
            line-height: 1.95;
            padding-left: 2px;
        }
        .footer {
            text-align: center;
            padding-top: 40px;
            color: #9a9186;
            font-size: 13px;
            letter-spacing: 0.06em;
        }
        @media (max-width: 640px) {
            .wrap { padding: 0 18px 80px; }
            .cover { padding: 80px 0 70px; margin-bottom: 60px; }
            .cover h1 { font-size: 40px; }
            .cover-sub { font-size: 18px; }
            .card { margin-bottom: 80px; }
            .card-quote { font-size: 23px; }
            .card-note { font-size: 15px; }
        }
        """
    )
    parts.append("  </style>")
    parts.append("</head>")
    parts.append("<body>")
    parts.append('  <div class="wrap">')

    # Cover
    parts.append('    <header class="cover">')
    parts.append('      <div class="cover-kicker">Golden Quotes</div>')
    parts.append('      <h1>Fdamage</h1>')
    parts.append('      <div class="cover-sub">价格损益因子 · 金句手绘长图</div>')
    parts.append('      <div class="cover-meta">')
    parts.append('        来源 · 《Fdamage 价格损益因子理论导读》<br>')
    parts.append('        作者 · 王觉菊 · 2026 年 1 月<br>')
    parts.append('        绘制 · 2026 年 8 月 1 日')
    parts.append('      </div>')
    parts.append('    </header>')

    for i, q in enumerate(QUOTES, 1):
        data_uri = img_to_jpeg_datauri(q["img"])
        parts.append('    <article class="card">')
        parts.append(f'      <img class="card-img" src="{data_uri}" alt="配图：{html.escape(q["theme"])}">')
        parts.append('      <div class="card-header">')
        parts.append(f'        <span class="card-num">NO.{i:02d}</span>')
        parts.append(f'        <span class="card-theme">{html.escape(q["theme"])}</span>')
        parts.append('      </div>')
        parts.append(f'      <blockquote class="card-quote">{html.escape(q["quote"])}</blockquote>')
        parts.append(f'      <p class="card-note">{html.escape(q["interpret"])}</p>')
        parts.append('    </article>')

    parts.append('    <footer class="footer">')
    parts.append('      手绘配图由 AI 生成 · 文字来自原书语境 · 单文件离线可阅')
    parts.append('    </footer>')
    parts.append('  </div>')
    parts.append("</body>")
    parts.append("</html>")

    return "\n".join(parts)


if __name__ == "__main__":
    html_content = build_html()
    OUT_HTML.write_text(html_content, encoding="utf-8")
    size_mb = len(html_content.encode("utf-8")) / (1024 * 1024)
    print(f"Wrote {OUT_HTML}")
    print(f"HTML size: {size_mb:.2f} MB")
