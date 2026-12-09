#!/usr/bin/env python3
"""Pré-visualização de PPTX em PNG sem PowerPoint: converte formas, textos e imagens
para HTML absoluto e captura com o Chrome. Aproximação fiel de posição, fonte e quebra.
Uso: python3 preview.py arquivo.pptx pasta_saida"""
import sys, os, base64, io, subprocess, html
from pptx import Presentation
from pptx.util import Emu
from pptx.enum.shapes import MSO_SHAPE_TYPE

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PX = 96 / 914400  # EMU -> px


def cor_fundo(s):
    f = s.background.fill
    return "#" + str(f.fore_color.rgb)


def esc(t): return html.escape(t)


def render_slide(s, W, H):
    out = [f'<div class="s" style="width:{W}px;height:{H}px;background:{cor_fundo(s)}">']
    for sh in s.shapes:
        x, y, w, h = [round(v * PX, 2) for v in (sh.left, sh.top, sh.width, sh.height)]
        rot = getattr(sh, "rotation", 0) or 0
        st = f"left:{x}px;top:{y}px;width:{w}px;height:{h}px;"
        if rot: st += f"transform:rotate({rot}deg);"
        if sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
            blob = sh.image.blob
            from PIL import Image
            im = Image.open(io.BytesIO(blob)); iw, ih = im.size
            cl, cr, ct, cb = sh.crop_left, sh.crop_right, sh.crop_top, sh.crop_bottom
            vw, vh = iw * (1 - cl - cr), ih * (1 - ct - cb)
            sc = w / vw
            st2 = f"position:absolute;left:{-cl*iw*sc}px;top:{-ct*ih*sc}px;width:{iw*sc}px;height:{ih*sc}px;"
            b64 = base64.b64encode(blob).decode()
            borda = ""
            try:
                if sh.line.fill.type is not None: borda = f"outline:2px solid #{sh.line.color.rgb};outline-offset:-2px;"
            except Exception: pass
            out.append(f'<div class="p" style="{st}{borda}"><img style="{st2}" src="data:image/png;base64,{b64}"></div>')
            continue
        fill = ""
        try:
            if sh.fill.type == 1: fill = f"background:#{sh.fill.fore_color.rgb};"
        except Exception: pass
        txt = ""
        if sh.has_text_frame and sh.text_frame.text.strip():
            tf = sh.text_frame
            anc = {None: "flex-start", 1: "flex-start", 3: "center", 4: "flex-end"}.get(tf.vertical_anchor, "flex-start")
            ps = []
            for p in tf.paragraphs:
                al = {1: "left", 2: "center", 3: "right"}.get(p.alignment, "left")
                ls = p.line_spacing or 1.0
                runs = []
                for r in p.runs:
                    f = r.font; pt = f.size.pt
                    sp = r._r.rPr.get("spc") if r._r.rPr is not None else None
                    sty = (f"font-family:'{f.name}';font-size:{pt*96/72}px;color:#{f.color.rgb};"
                           f"font-weight:{700 if f.bold else 400};")
                    if sp: sty += f"letter-spacing:{int(sp)/100*96/72}px;"
                    runs.append(f'<span style="{sty}">{esc(r.text)}</span>')
                ps.append(f'<div style="text-align:{al};line-height:{ls*1.17};white-space:pre-wrap">{"".join(runs) or "&nbsp;"}</div>')
            nw = "white-space:nowrap;" if tf.word_wrap is False else ""
            pad = f"padding:0 {Emu(tf.margin_left).inches*96}px;"
            txt = f'<div class="t" style="justify-content:{anc};{pad}{nw}">{"".join(ps)}</div>'
        out.append(f'<div class="b" style="{st}{fill}">{txt}</div>')
    out.append("</div>")
    return "".join(out)


def main(pptx, pasta):
    os.makedirs(pasta, exist_ok=True)
    prs = Presentation(pptx)
    W, H = round(prs.slide_width * PX), round(prs.slide_height * PX)
    for i, s in enumerate(prs.slides, 1):
        doc = f"""<!DOCTYPE html><meta charset=utf-8><style>*{{margin:0;padding:0;box-sizing:border-box}}
        body{{width:{W}px;height:{H}px}}.s{{position:relative;overflow:hidden}}.b,.p{{position:absolute}}.p{{overflow:hidden}}
        .t{{width:100%;height:100%;display:flex;flex-direction:column;overflow:visible}}</style>{render_slide(s, W, H)}"""
        f = os.path.join(pasta, f"s{i:02d}.html"); open(f, "w").write(doc)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        f"--window-size={W},{H}", f"--screenshot={f[:-5]}.png", "file://" + f], capture_output=True)
    print(len(prs.slides), "slides")

main(sys.argv[1], sys.argv[2])
