import sys
sys.path.insert(0, '/home/zedo/595project/lib')
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml import parse_xml
from PIL import Image, ImageDraw, ImageFont

INK, SEC, BLU, ORA, GRN, PAN, LIN, WHT, DRK, ICE = '191919', '666666', '257DE0', 'D9541A', '1E8E5A', 'EAF0F7', 'D5DAE1', 'FFFFFF', '14213D', 'B9C7DC'
K = 96
FD = '/usr/share/fonts/urw-base35/NimbusSans-'
NS = 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
PV = sys.argv[1] if len(sys.argv) > 1 else None
N = 7
P = Presentation()
P.slide_width, P.slide_height = Inches(13.333), Inches(7.5)
rgb = lambda c: RGBColor.from_string(c)
px = lambda c: tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
fc = {}
AL = []


def fnt(z, b):
    if (z, b) not in fc:
        fc[(z, b)] = ImageFont.truetype(FD + ('Bold' if b else 'Regular') + '.otf', round(z / 72 * K))
    return fc[(z, b)]


class S:
    def __init__(s, lay, bg=WHT):
        s.s = P.slides.add_slide(P.slide_layouts[lay])
        s.i = Image.new('RGB', (round(13.333 * K), round(7.5 * K)), px(bg))
        s.d = ImageDraw.Draw(s.i)
        s.n = len(P.slides)
        AL.append(s)
        if bg != WHT:
            f = s.s.background.fill
            f.solid()
            f.fore_color.rgb = rgb(bg)

    def r(s, x, y, w, h, fill, line=None, rad=False, nm=None):
        o = s.s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if rad else MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
        if rad:
            o.adjustments[0] = .08
        o.fill.solid()
        o.fill.fore_color.rgb = rgb(fill)
        if line:
            o.line.color.rgb = rgb(line)
            o.line.width = Pt(1.25)
        else:
            o.line.fill.background()
        o.shadow.inherit = False
        if nm:
            o.name = nm
        s.d.rectangle([x * K, y * K, (x + w) * K, (y + h) * K], fill=px(fill), outline=px(line) if line else None)
        return o

    def ln(s, x1, y1, x2, y2, c=LIN, wd=1, ar=False):
        o = s.s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
        o.line.color.rgb = rgb(c)
        o.line.width = Pt(wd)
        if ar:
            o.line._get_or_add_ln().append(parse_xml(f'<a:tailEnd {NS} type="triangle" w="med" len="med"/>'))
        s.d.line([x1 * K, y1 * K, x2 * K, y2 * K], fill=px(c), width=max(1, round(wd)))

    def im(s, f, x, y, w, alt):
        o = s.s.shapes.add_picture(f, Inches(x), Inches(y), width=Inches(w))
        o._element.nvPicPr.cNvPr.set('descr', alt)
        g = Image.open(f).convert('RGB')
        h = w * g.height / g.width
        s.i.paste(g.resize((round(w * K), round(h * K))), (round(x * K), round(y * K)))
        return h

    def t(s, x, y, w, h, ps, al='l', an='t', ph=None, nm=None):
        o = ph if ph is not None else s.s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        o.left, o.top, o.width, o.height = Inches(x), Inches(y), Inches(w), Inches(h)
        if nm:
            o.name = nm
        tf = o.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = {'t': MSO_ANCHOR.TOP, 'm': MSO_ANCHOR.MIDDLE}[an]
        L = []
        for j, q in enumerate(ps):
            sb, bu, runs = (q.get('sb', 0), q.get('bu', False), q['r']) if isinstance(q, dict) else (0, False, q)
            p = tf.paragraphs[0] if j == 0 else tf.add_paragraph()
            p.alignment = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT}[al]
            p.space_before = Pt(sb)
            ind = 0
            if bu:
                pp = p._p.get_or_add_pPr()
                pp.set('marL', str(Inches(.32)))
                pp.set('indent', str(-Inches(.32)))
                pp.append(parse_xml(f'<a:buClr {NS}><a:srgbClr val="{BLU}"/></a:buClr>'))
                pp.append(parse_xml(f'<a:buFont {NS} typeface="Arial"/>'))
                pp.append(parse_xml(f'<a:buChar {NS} char="&#8226;"/>'))
                ind = .32
            W = []
            for tx, z, b, c in runs:
                u = p.add_run()
                u.text = tx
                u.font.size, u.font.bold, u.font.name = Pt(z), b, 'Arial'
                u.font.color.rgb = rgb(c)
                for k, wd in enumerate(tx.split(' ')):
                    W.append((wd, z, b, c, k > 0))
            cur, cw = [], 0
            mw = (w - ind) * K
            first = True
            for wd, z, b, c, sp in W:
                f = fnt(z, b)
                a = f.getlength((' ' if sp and cur else '') + wd)
                if cur and sp and cw + a > mw:
                    L.append((cur, sb if first else 0, ind, bu and first))
                    first = False
                    cur, cw = [], 0
                    a = f.getlength(wd)
                    cur.append((wd, z, b, c))
                else:
                    cur.append(((' ' if sp and cur else '') + wd, z, b, c))
                cw += a
            L.append((cur, sb if first else 0, ind, bu and first))
        H = sum(1.2 * max(z for _, z, _, _ in c) / 72 + sb / 72 for c, sb, _, _ in L)
        y0 = y if an == 't' else y + (h - H) / 2
        for c, sb, ind, bu in L:
            lh = 1.2 * max(z for _, z, _, _ in c) / 72
            y0 += sb / 72
            lw = sum(fnt(z, b).getlength(tx) for tx, z, b, _ in c) / K
            x0 = x + ind + {'l': 0, 'c': (w - ind - lw) / 2, 'r': w - ind - lw}[al]
            if bu:
                s.d.text((x * K, y0 * K), '•', font=fnt(c[0][1], False), fill=px(BLU))
            for tx, z, b, col in c:
                s.d.text((x0 * K, (y0 + lh - 1.12 * z / 72) * K), tx, font=fnt(z, b), fill=px(col))
                x0 += fnt(z, b).getlength(tx) / K
            y0 += lh
        if H > h + .02:
            print(f'OVERFLOW slide {s.n}: {H:.2f} > {h:.2f}: {ps[0] if not isinstance(ps[0], dict) else ps[0]["r"]}'[:150])
        return H

    def head(s, lab, ti):
        s.t(.75, .5, 8, .3, [[(lab.upper(), 14, True, BLU)]], nm='Section label')
        s.t(.75, .84, 11.83, .62, [[(ti, 28, True, INK)]], ph=s.s.shapes.title)
        s.t(.75, 6.98, 6, .25, [[('Team 18  ·  Choice Is Not Preference', 11, False, SEC)]], nm='Footer')
        s.t(11.58, 6.98, 1, .25, [[(f'{s.n} / {N}', 11, False, SEC)]], al='r', nm='Slide number')

    def card(s, x, y, w, h, a, b, c=INK):
        s.r(x, y, w, h, PAN)
        s.t(x + .25, y + .22, w - .5, h - .44, [[(a, 20, True, c)], {'sb': 4, 'r': [(b, 15, False, INK)]}])

    def box(s, x, y, w, tx, mod=False):
        s.r(x, y, w, .62, WHT if mod else PAN, BLU if mod else LIN, rad=True)
        s.t(x, y, w, .62, [[(tx, 16, mod, BLU if mod else INK)]], al='c', an='m')


R = lambda tx, z=17, b=False, c=INK: (tx, z, b, c)

s = S(0, DRK)
s.t(.9, 1.75, 11.5, 1.0, [[('Choice Is Not Preference', 54, True, WHT)]], ph=s.s.shapes.title)
s.t(.9, 2.95, 11.5, 1.0, [[('Preserving Constraints and Preference Evidence in LLM Memory', 24, False, ICE)]], ph=s.s.placeholders[1])
s.t(.9, 4.75, 11.5, .45, [[('Team 18', 22, True, WHT)]], nm='Team')
s.t(.9, 5.22, 11.5, .45, [[('Yufeng Zeng      Hanyun Cui      Ze Dong', 22, False, WHT)]], nm='Members')
s.t(.9, 6.15, 11.5, .3, [[('CSE 595 Natural Language Processing, Fall 2026', 14, False, ICE)]], nm='Course')

s = S(5)
s.head('Introduction', 'A choice is not always a preference')
s.r(.75, 1.85, 5.6, 1.7, PAN)
s.t(1.0, 2.05, 5.1, 1.3, [[R('USER', 13, True, SEC)], {'sb': 4, 'r': [R('“The lab’s safety rules don’t allow tablets or laptops. I’ll keep my notes in a ', 18), R('paper notebook', 18, True), R('.”', 18)]}])
s.t(1.0, 3.85, 5.1, .75, [[R('Memory that goes wrong', 16, True, ORA)], {'sb': 3, 'r': [R('“User prefers paper notebooks.”', 18)]}])
s.t(1.0, 4.85, 5.1, .75, [[R('What the evidence supports', 16, True, GRN)], {'sb': 3, 'r': [R('“Chose paper because of a lab rule.”', 18)]}])
s.t(6.95, 1.85, 5.63, .7, [[R('Task: ', 18, True), R('which option does the user personally prefer?', 18)]])
s.t(6.95, 2.62, 5.63, .4, [[R('Option 1  /  Option 2  /  UNKNOWN', 20, True, BLU)]])
s.ln(6.95, 3.3, 12.58, 3.3, INK, 1.25)
s.t(6.95, 3.4, 3.45, .28, [[R('The user gives', 14, False, SEC)]])
s.t(10.55, 3.4, 2.03, .28, [[R('Correct answer', 14, False, SEC)]])
s.ln(6.95, 3.76, 12.58, 3.76, LIN, 1)
for y, h, a, b, bo in ((3.9, .36, 'An outside reason only', 'UNKNOWN', True),
                       (4.42, .72, 'A liking for the other option, then an outside reason', 'The other option', True),
                       (5.3, .36, 'A liking for the chosen option', 'The chosen option', False)):
    s.t(6.95, y, 3.45, h, [[R(a, 17, bo)]])
    s.t(10.55, y, 2.03, h, [[R(b, 17, bo)]])
s.ln(6.95, 5.82, 12.58, 5.82, INK, 1.25)

s = S(5)
s.head('Relation to previous work', 'Earlier work tests recall. We test if the reason survives')
s.r(8.25, 1.85, 4.33, 4.75, PAN)
s.t(4.3, 2.02, 3.7, .28, [[R('Previous work asks', 14, False, SEC)]])
s.t(8.5, 2.02, 3.85, .28, [[R('We ask', 14, True, BLU)]])
for y, a, f, b, c in ((2.55, 'Preference benchmarks', 'PrefEval, CUPID', 'Does the model follow a stated preference?',
                       [R('What if '), R('no preference', b=True), R(' was stated, only a constrained choice?')]),
                      (3.95, 'Memory systems', 'MemGPT, Mem0, LoCoMo', 'Is information stored and found again?',
                       [R('Is the stored note '), R('supported', b=True), R(' by the conversation?')]),
                      (5.35, 'Faithful summarization', 'Maynez et al., 2020', 'Summaries add unsupported content.',
                       [R('Same error in memory: we '), R('measure', b=True), R(' it and '), R('fix', b=True), R(' it.')])):
    s.t(.75, y, 3.3, .75, [[R(a, 18, True)], {'sb': 3, 'r': [R(f, 13, False, SEC)]}])
    s.t(4.3, y, 3.7, 1.0, [[R(b)]])
    s.t(8.5, y, 3.85, 1.05, [c])
    if y > 2.6:
        s.ln(.75, y - .2, 8.0, y - .2, LIN, 1)

s = S(5)
s.head('Methods', 'Ask from the conversation, then from a memory')
s.t(.75, 2.05, .75, .62, [[R('RQ1', 16, True, BLU)]], an='m')
s.box(1.55, 2.05, 1.9, 'Conversation')
s.box(4.05, 2.05, 1.7, 'Judge', True)
s.box(6.35, 2.05, 1.6, 'Label')
s.ln(3.5, 2.36, 4.0, 2.36, SEC, 1.25, True)
s.ln(5.8, 2.36, 6.3, 2.36, SEC, 1.25, True)
s.t(8.3, 2.05, 4.28, .62, [[R('6 prompts, from plain to 3 worked examples', 15, False, SEC)]], an='m')
s.t(.75, 3.3, .75, .62, [[R('RQ2', 16, True, BLU)]], an='m')
s.box(1.55, 3.3, 1.9, 'Conversation')
s.box(4.05, 3.3, 1.7, 'Writer', True)
s.box(6.35, 3.3, 2.1, '80-word memory')
s.box(9.05, 3.3, 1.7, 'Reader', True)
s.box(11.35, 3.3, 1.23, 'Label')
for a, b in ((3.5, 4.0), (5.8, 6.3), (8.5, 9.0), (10.8, 11.3)):
    s.ln(a, 3.61, b, 3.61, SEC, 1.25, True)
s.ln(4.9, 4.4, 4.9, 3.97, ORA, 1.25, True)
s.ln(7.4, 4.4, 7.4, 3.97, SEC, 1.25, True)
s.t(3.75, 4.45, 2.3, .6, [[R('RQ3: LoRA fine-tuning', 15, True, ORA)], [R('of the writer', 15, True, ORA)]], al='c')
s.t(6.25, 4.45, 2.3, .6, [[R('A larger model', 15, False, SEC)], [R('audits each note', 15, False, SEC)]], al='c')
s.t(8.75, 4.45, 2.3, .6, [[R('Reader never sees', 15, False, SEC)], [R('the conversation', 15, False, SEC)]], al='c')
s.ln(.75, 5.4, 12.58, 5.4, INK, 1.25)
s.t(.75, 5.55, 1.3, .36, [[R('Data', 17, True)]])
s.t(2.1, 5.55, 10.4, .36, [[R('150 test cases = 30 scenarios × 5 versions. Labels checked by two annotators.')]])
s.t(.75, 6.05, 1.3, .36, [[R('Models', 17, True)]])
s.t(2.1, 6.05, 10.4, .36, [[R('Qwen3-8B, Qwen3.5-9B, Llama-3.1-8B')]])
s.ln(.75, 6.55, 12.58, 6.55, INK, 1.25)

s = S(5)
s.head('Results 1 of 2', 'Constrained choices are read as preferences')
s.im('slides/s_models.png', 1.07, 1.7, 11.2, 'Bar chart, accuracy on the two hard conditions. Qwen3-8B: full conversation 11, with 3 examples 91, '
     '80-word memory with 3 examples 65. Qwen3.5-9B: 45, 100, 73. Llama-3.1-8B: 5, 45, 31.')
s.card(.75, 5.0, 3.7, 1.2, 'Default: 4%', 'outside reason only, Qwen3-8B')
s.card(4.82, 5.0, 3.7, 1.2, '+ 3 examples: 96%', 'overall, Qwen3-8B')
s.card(8.88, 5.0, 3.7, 1.2, 'From memory: 80–85%', 'same reader, same examples')

s = S(5)
s.head('Results 2 of 2', 'Memory adds an unstated preference. Fine-tuning removes it')
s.im('slides/s_lora.png', 1.47, 1.65, 10.4, 'Bar chart, accuracy on the two hard conditions with the 3-example reader. Test: full conversation 91, '
     'base writer with thinking 65, base writer without thinking 57, fine-tuned writer 90. Test with distractors: 81, 62, 57, 88. Classmate data: 99, 38, 8, 92.')
s.card(.75, 5.05, 3.7, 1.2, 'Base writer: 24–49%', 'of notes add a preference', BLU)
s.card(4.82, 5.05, 3.7, 1.2, 'Fine-tuned writer: 0%', 'one LoRA, 480 examples', ORA)
s.card(8.88, 5.05, 3.7, 1.2, 'Advice: 33% \u2192 0%', 'later answers that claim it')

s = S(5)
s.head('Plan', 'Experiments are done. What is left')
s.t(.75, 1.9, 5.6, .4, [[R('To do', 20, True)]])
s.t(.75, 2.5, 5.6, 2.2, [{'bu': True, 'r': [R('Answer the review questions in the report.', 20)]},
                         {'bu': True, 'sb': 12, 'r': [R('Package code and data so every table can be regenerated.', 20)]}])
s.r(6.95, 1.85, 5.63, 3.4, PAN)
s.t(7.2, 2.07, 5.13, 3.0, [[R('Done', 18, True)], {'sb': 5, 'r': [R('RQ1, RQ2 on three models; RQ3 on Qwen3-8B', 16)]},
                           {'sb': 3, 'r': [R('Distractor turns, a classmate’s dataset', 16)]}, {'sb': 3, 'r': [R('Labels checked by two annotators', 16)]},
                           {'sb': 16, 'r': [R('Limits', 18, True)]}, {'sb': 5, 'r': [R('Generated, short conversations', 16)]},
                           {'sb': 3, 'r': [R('Models of 8–9 billion parameters', 16)]}, {'sb': 3, 'r': [R('Memory audit done by a model', 16)]}])

P.core_properties.title = 'Choice Is Not Preference'
P.core_properties.author = 'Team 18'
P.save('slides/18-slides.pptx')
if PV:
    for x in AL:
        x.i.save(f'{PV}/p{x.n}.png')
print('saved', len(P.slides))
