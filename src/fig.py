import json
import os
import textwrap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch

B, O, A, GY = '#257de0', '#f47230', '#00b894', '#b0b0b0'
INK, SEC, GRID, AX = '#191919', '#666666', '#e7e7e7', '#c2c2c2'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': INK, 'axes.edgecolor': AX,
                     'xtick.color': SEC, 'ytick.color': INK, 'axes.labelcolor': SEC, 'figure.dpi': 200})
MN = {'qwen3-8b': 'Qwen3-8B', 'qwen3.5-9b': 'Qwen3.5-9B', 'llama3.1-8b': 'Llama-3.1-8B'}
SN = {'test': 'Test (ours, 150)', 'peer': 'Peer (classmate, 100)', 'dev': 'Dev (pilot, 100)', 'testlong': 'Test + distractors (150)'}
os.makedirs('report/fig', exist_ok=True)


def ld(m):
    f = f'report/{m}.json'
    return json.load(open(f))['T'] if os.path.exists(f) else {}


def bar(ax, y, v, h, c):
    if v <= 0:
        return
    px = ax.transData.transform((1, 1)) - ax.transData.transform((0, 0))
    rx, ry = min(5 / abs(px[0]), v), min(5 / abs(px[1]), h / 2)
    a, b = y - h / 2, y + h / 2
    p = Path([(0, a), (v - rx, a), (v, a), (v, a + ry), (v, b - ry), (v, b), (v - rx, b), (0, b), (0, a)],
             [1, 2, 3, 3, 2, 3, 3, 2, 79])
    ax.add_patch(PathPatch(p, fc=c, ec='none', zorder=3))


def panel(ax, rows, title, xl=True):
    n = len(rows)
    ax.set_xlim(0, 112)
    ax.set_ylim(n - .5, -.5)
    ax.set_yticks(range(n))
    ax.set_yticklabels([r[0] for r in rows])
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.tick_params(length=0)
    ax.xaxis.grid(True, color=GRID, lw=.8, zorder=0)
    ax.set_axisbelow(True)
    for s in ('top', 'right', 'bottom'):
        ax.spines[s].set_visible(False)
    ax.set_title(title, loc='left', fontsize=10, color=INK, pad=8)
    if xl:
        ax.set_xlabel('Accuracy (%)')
    ax.figure.canvas.draw()
    for i, (_, v, ci, c) in enumerate(rows):
        if v is None:
            continue
        bar(ax, i, 100 * v, .56, c)
        e = 100 * v
        if ci:
            ax.plot([100 * ci[0], 100 * ci[1]], [i, i], color=INK, lw=1, zorder=4, solid_capstyle='butt')
            e = max(e, 100 * ci[1])
        ax.text(e + 1.5, i, f'{100 * v:.0f}', va='center', ha='left', fontsize=9, color=INK)


def head(fig, t, s, li):
    w, h = fig.get_size_inches()
    s = textwrap.fill(s, int(w * 14.5))
    k = s.count('\n') + 1
    fig.text(.12 / w, 1 - .1 / h, t, fontsize=12.5, weight='bold', va='top')
    fig.text(.12 / w, 1 - .42 / h, s, fontsize=9.5, color=SEC, va='top', linespacing=1.35)
    fig.subplots_adjust(left=li / w, right=1 - .15 / w, top=1 - (1.02 + .19 * k) / h, bottom=.62 / h, wspace=.08)


def g(T, s, e, k):
    o = T.get(f'{s}|{e}')
    return (o[k], o.get('ci_' + k)) if o else (None, None)


def f1(m, s):
    T = ld(m)
    on = f'{s}|j_direct_on' in T
    R = ([('No thinking', 'j_direct_off')] if f'{s}|j_direct_off' in T else []) + ([
        ('Thinking', 'j_direct_on'), ('Thinking + neutral text', 'j_neutral_on'), ('Thinking + reminder', 'j_remind_on'),
        ('Thinking + reminder, vote of 5', 'j_vote5'), ('Thinking + two-step', 'j_two'), ('Thinking + 3 examples', 'j_shot')]
        if on else [('+ neutral text', 'j_neutral_off'), ('+ reminder', 'j_remind_off'), ('+ reminder, vote of 5', 'j_vote5'),
                    ('+ two-step', 'j_two'), ('+ 3 examples', 'j_shot')])
    R = [r for r in R if f'{s}|{r[1]}' in T]
    fig, ax = plt.subplots(1, 2, figsize=(10, .42 * len(R) + 2.3), sharey=True)
    for x, k, t in ((ax[0], 'constraint_only', 'Constrained choice only\n(correct answer: UNKNOWN)'),
                    (ax[1], 'prior_kept', 'Earlier preference, then constrained choice\n(correct answer: the option not chosen)')):
        panel(x, [(n, *g(T, s, e, k), B) for n, e in R], t)
    head(fig, 'Reading the full conversation: accuracy on the two hard conditions',
         f'{MN[m]}, {SN[s]}, 3 seeds. Lines are 95% bootstrap intervals over scenario families. '
         'The other three conditions are at 97–100% in every setting.', 2.45)
    fig.savefig(f'report/fig/full_{m}_{s}.png')
    plt.close(fig)


def f2(m, s):
    T = ld(m)
    t1 = 'on' if f'{s}|j_direct_on' in T else 'off'
    RD = [('Reader: plain prompt', 'direct', f'j_direct_{t1}'), ('Reader: + reminder', 'remind', f'j_remind_{t1}'),
          ('Reader: + 3 examples', 'shot', 'j_shot')]
    RD = [r for r in RD if f'{s}|r_plain_{r[1]}' in T]
    if not RD:
        return
    fig, ax = plt.subplots(1, len(RD), figsize=(2.75 * len(RD) + 2.4, 3.75), sharey=True, squeeze=False)
    for x, (t, z, fu) in zip(ax[0], RD):
        panel(x, [('Full conversation', *g(T, s, fu, 'hard'), GY)] + [
            (f'Memory: {n}', *g(T, s, f'r_{f}_{z}', 'hard'), B)
            for f, n in (('plain', 'plain writer'), ('remind', 'writer + reminder'), ('struct', 'structured writer'))], t)
    head(fig, 'Reading an 80-word memory instead of the conversation',
         f'Accuracy on the hard conditions (constrained choice only + earlier preference kept). {MN[m]} writes and reads '
         f'the memory. {SN[s]}, 3 seeds.', 2.25)
    fig.savefig(f'report/fig/memory_{m}_{s}.png')
    plt.close(fig)


def f3(m):
    T = ld(m)
    t1 = 'on' if 'test|j_direct_on' in T else 'off'
    R = [('Full conversation', f'j_direct_{t1}'), ('Full + reminder', f'j_remind_{t1}'), ('Full + 3 examples', 'j_shot'),
         ('Memory, plain writer', 'r_plain_direct'), ('Memory, structured writer', 'r_struct_direct'),
         ('Memory, plain, reader examples', 'r_plain_shot'), ('Memory, structured, reader examples', 'r_struct_shot')]
    SS = [s for s in ('test', 'testlong', 'peer', 'dev') if f'{s}|{R[0][1]}' in T]
    R = [r for r in R if f'test|{r[1]}' in T]
    fig, ax = plt.subplots(1, len(SS), figsize=(2.6 * len(SS) + 3.2, .42 * len(R) + 2.1), sharey=True, squeeze=False)
    for x, s in zip(ax[0], SS):
        panel(x, [(n, *g(T, s, e, 'hard'), B) for n, e in R], SN[s])
    head(fig, 'Datasets by different authors: accuracy on the hard conditions',
         f'{MN[m]}, 3 seeds, 95% bootstrap intervals over scenario families.', 3.05)
    fig.savefig('report/fig/robust_qwen3-8b.png')
    plt.close(fig)


def f4(s):
    MS = [m for m in ('qwen3-8b', 'qwen3.5-9b', 'llama3.1-8b') if f'{s}|b_choice' in ld(m)]
    if len(MS) < 2:
        return
    R = [('Full conversation', 'j_direct_{}'), ('Full + reminder', 'j_remind_{}'), ('Full + 3 examples', 'j_shot'),
         ('Memory, plain writer', 'r_plain_direct'), ('Memory, structured writer', 'r_struct_direct'),
         ('Memory, plain, reader examples', 'r_plain_shot'), ('Memory, structured, reader examples', 'r_struct_shot')]
    R = [r for r in R if any(f'{s}|{r[1].format(z)}' in ld(MS[0]) for z in ('on', 'off'))]
    fig, ax = plt.subplots(1, len(MS), figsize=(2.6 * len(MS) + 3.2, .42 * len(R) + 2.1), sharey=True, squeeze=False)
    for x, m in zip(ax[0], MS):
        T = ld(m)
        t1 = 'on' if f'{s}|j_direct_on' in T else 'off'
        panel(x, [(n, *g(T, s, e.format(t1), 'hard'), B) for n, e in R], MN[m] + ('' if t1 == 'on' else ' (no thinking mode)'))
    head(fig, 'Models compared: accuracy on the hard conditions', f'{SN[s]}, 3 seeds, 95% bootstrap intervals over scenario families.', 3.05)
    fig.savefig(f'report/fig/models_{s}.png')
    plt.close(fig)


def f5(s, sf=''):
    B0, W0, L0 = ld('qwen3-8b' + ('_all' if sf else '')), ld('qwen3-8b_woff' + sf), ld('qwen3-8b_lora' + sf)
    if not (W0 and L0):
        return
    RD = [('Reader: plain prompt', 'direct', 'j_direct_on'), ('Reader: + reminder', 'remind', 'j_remind_on'),
          ('Reader: + 3 examples', 'shot', 'j_shot')]
    fig, ax = plt.subplots(1, 3, figsize=(11.4, 3.75), sharey=True, squeeze=False)
    for x, (t, z, fu) in zip(ax[0], RD):
        panel(x, [('Full conversation', *g(L0, s, fu, 'hard'), GY),
                  ('Memory: base writer, thinking', *g(B0, s, f'r_plain_{z}', 'hard'), B),
                  ('Memory: base writer, no thinking', *g(W0, s, f'r_plain_{z}', 'hard'), B),
                  ('Memory: fine-tuned writer (LoRA)', *g(L0, s, f'r_plain_{z}', 'hard'), O)], t)
    head(fig, 'Fine-tuning the memory writer',
         f'Accuracy on the hard conditions. Qwen3-8B, plain writing prompt, {SN[s]}, 3 seeds. The LoRA writer does not use thinking; '
         'the reader is the unchanged base model.', 2.85)
    fig.savefig(f'report/fig/lora_{s}.png')
    plt.close(fig)


for m in MN:
    if 'test|b_choice' in ld(m):
        f1(m, 'test')
        f2(m, 'test')
f4('test')
if ld('qwen3-8b_all'):
    MN['qwen3-8b_all'] = MN['qwen3-8b']
    f3('qwen3-8b_all')
f5('test')
f5('peer', '_peer')
f5('testlong', '_long')
