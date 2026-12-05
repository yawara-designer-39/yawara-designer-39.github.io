# 名言カードLPを作り直す: cards/番号2桁.jpg と thumbs/ を置き、CARDSに1行足して実行
from pathlib import Path
from html import escape
from PIL import Image

here = Path(__file__).parent
CARDS = [
    (1, "元気があれば元気"),
    (2, "運がいい人は、『運がいい』と言っている"),
    (3, "迷ったら楽しいほうへ"),
    (4, "できるかどうかより、やりたいかどうか"),
    (5, "夢は、口に出した瞬間から動き出す。"),
    (6, "人が集まる人は、人を集めようとしていない。"),
    (7, "応援されたいなら、まず応援する。"),
    (8, "ご縁は、探すものじゃなく育てるもの。"),
    (9, "失敗したらネタがひとつ増えたと思えばいい"),
    (10, "うなく行かない日は、うまく行く途中"),
    (11, "素直さは、最強の天才"),
    (12, "行動した人にしか、次の景色は見えない"),
    (13, "完璧を待っていたら人生が終わっちゃう"),
    (14, "まずやる　考えるのは その後で"),
    (15, "自分が楽しめば周りも楽しくなる"),
    (16, "喜び上手は人生上手"),
    (17, "「ありがとう」が多い人ほど人生は豊かになる"),
    (19, "笑った数だけ運はよくなる"),
    (20, "運は動いてる人が大好き"),
]

TEMPLATE = """<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>まさみっちゃん名言カード</title>
<meta name="description" content="まさみっちゃんの名言カード集。タップすると大きく見られます。">
<meta property="og:title" content="まさみっちゃん名言カード">
<meta property="og:description" content="タップすると大きく見られます。今日の1枚も引けます。">
<meta property="og:type" content="website">
<meta property="og:url" content="https://yawara-designer-39.github.io/meigen/">
<meta property="og:image" content="https://yawara-designer-39.github.io/meigen/ogp.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../favicon.svg">
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Hiragino Kaku Gothic ProN","Hiragino Sans","Noto Sans JP",Meiryo,sans-serif;color:#fff8e6;background:#4a0810 radial-gradient(circle at 50% 0,#a8182a 0,#4a0810 620px) no-repeat;line-height:1.7}
header{text-align:center;padding:48px 16px 32px}
.small{color:#ffd96a;letter-spacing:.3em;font-size:13px}
h1{font-family:"Hiragino Mincho ProN","Yu Mincho",serif;font-size:clamp(30px,8.4vw,62px);line-height:1.35;margin:8px 0 12px;background:linear-gradient(#fff6cf,#ffd24a 55%,#d99a1b);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 3px 0 rgba(0,0,0,.45))}
h1 span{display:inline-block}
.btn{display:inline-block;border:0;cursor:pointer;font:inherit;font-weight:700;font-size:18px;color:#5a0d12;background:linear-gradient(#fff0b0,#f5bd2f);padding:15px 38px;border-radius:99px;box-shadow:0 5px 0 #9a6a0c,0 10px 24px rgba(0,0,0,.35);margin-top:22px}
.btn:active{transform:translateY(3px);box-shadow:0 2px 0 #9a6a0c}
main{max-width:1080px;margin:0 auto;padding:0 12px 40px}
ul{list-style:none;display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
@media(min-width:720px){ul{grid-template-columns:repeat(3,1fr);gap:20px}}
@media(min-width:1000px){ul{grid-template-columns:repeat(4,1fr)}}
.card{width:100%;height:100%;display:flex;flex-direction:column;cursor:pointer;font:inherit;color:inherit;text-align:left;background:#2c050a;border:2px solid #e5b33c;border-radius:12px;overflow:hidden;transition:transform .2s}
.card:hover{transform:translateY(-4px)}
.card img{width:100%;height:auto;aspect-ratio:4/5;object-fit:contain;background:#1b0306;display:block}
.card span{display:block;padding:9px 10px 12px;font-size:13px;font-weight:700;line-height:1.55}
.card b{display:block;color:#ffd24a;font-size:12px}
footer{text-align:center;font-size:12px;opacity:.75;padding:0 16px 40px}
dialog{border:0;padding:0;background:transparent;width:100vw;height:100vh;height:100dvh;max-width:none;max-height:none;color:#fff;margin:0}
dialog[open]{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}
dialog::backdrop{background:rgba(20,2,5,.94)}
dialog img{max-width:94vw;max-height:calc(100vh - 130px);max-height:calc(100dvh - 130px);border-radius:10px}
.nav{display:flex;gap:12px}
.nav button{font:inherit;font-weight:700;color:#fff;background:rgba(255,255,255,.14);border:1px solid #e5b33c;border-radius:99px;padding:10px 20px;cursor:pointer}
</style>
</head>
<body>
<header>
<p class="small">MASAMICCHAN</p>
<h1><span>まさみっちゃん</span><span>名言カード</span></h1>
<p>タップすると大きく見られます</p>
<button class="btn" id="draw">今日の1枚を引く</button>
</header>
<main><ul>
__ITEMS__
</ul></main>
<footer>デザイン：YAWARA智泉</footer>
<dialog id="view" aria-label="名言カード">
<img id="big" alt="">
<div class="nav"><button id="prev">← 前へ</button><button id="close">とじる</button><button id="next">次へ →</button></div>
</dialog>
<script>
const cards=[...document.querySelectorAll('.card')],view=document.getElementById('view'),big=document.getElementById('big');
let cur=0;
function show(i){cur=(i+cards.length)%cards.length;big.src=cards[cur].dataset.full;big.alt=cards[cur].querySelector('img').alt;if(!view.open)view.showModal()}
cards.forEach(c=>c.onclick=()=>show(+c.dataset.i));
document.getElementById('draw').onclick=()=>show(Math.floor(Math.random()*cards.length));
document.getElementById('prev').onclick=()=>show(cur-1);
document.getElementById('next').onclick=()=>show(cur+1);
document.getElementById('close').onclick=()=>view.close();
view.onclick=e=>{if(e.target===view)view.close()};
document.addEventListener('keydown',e=>{if(!view.open)return;if(e.key==='ArrowLeft')show(cur-1);if(e.key==='ArrowRight')show(cur+1)});
let x=null;
view.addEventListener('touchstart',e=>x=e.touches[0].clientX,{passive:true});
view.addEventListener('touchend',e=>{if(x===null)return;const d=e.changedTouches[0].clientX-x;x=null;if(Math.abs(d)>50)show(cur+(d<0?1:-1))});
</script>
</body>
</html>
"""

items = []
for i, (n, t) in enumerate(CARDS):
    w, h = Image.open(here / f"thumbs/{n:02d}.jpg").size
    items.append(
        f'<li><button class="card" data-i="{i}" data-full="cards/{n:02d}.jpg">'
        f'<img src="thumbs/{n:02d}.jpg" width="{w}" height="{h}" loading="lazy" alt="No.{n} {escape(t)}">'
        f'<span><b>No.{n}</b>{escape(t)}</span></button></li>'
    )
(here / "index.html").write_text(TEMPLATE.replace("__ITEMS__", "\n".join(items)), encoding="utf-8")
print(len(items), "枚")
