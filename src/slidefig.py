import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch

B, O, GY = '#257de0', '#f47230', '#b0b0b0'
INK, SEC, GRID, AX = '#191919', '#666666', '#e7e7e7', '#c2c2c2'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8, 'text.color': INK, 'axes.edgecolor': AX,
                     'xtick.color': SEC, 'ytick.color': INK, 'axes.labelcolor': SEC, 'figure.dpi': 300})
ld = lambda m: json.load(open(f'report/{m}.json'))['T']


def bar(ax, y, v, h, c):
    if v <= 0:
        return
    px = ax.transData.transform((1, 1)) - ax.transData.transform((0, 0))
    rx, ry = min(3 / abs(px[0]), v), min(3 / abs(px[1]), h / 2)
    a, b = y - h / 2, y + h / 2
    p = Path([(0, a), (v - rx, a), (v, a), (v, a + ry), (v, b - ry), (v, b), (v - rx, b), (0, b), (0, a)],
             [1, 2, 3, 3, 2, 3, 3, 2, 79])
    ax.add_patch(PathPatch(p, fc=c, ec='none', zorder=3))


def panel(ax, rows, title):
    n = len(rows)
    ax.set_xlim(0, 128)
    ax.set_ylim(n - .5, -.5)
    ax.set_yticks(range(n))
    ax.set_yticklabels([r[0] for r in rows])
    ax.set_xticks([0, 50, 100])
    ax.tick_params(length=0)
    ax.xaxis.grid(True, color=GRID, lw=.6, zorder=0)
    ax.set_axisbelow(True)
    for s in ('top', 'right', 'bottom'):
        ax.spines[s].set_visible(False)
    ax.set_title(title, loc='left', fontsize=8, color=INK, pad=5, weight='bold')
    ax.figure.canvas.draw()
    for i, (_, o, c) in enumerate(rows):
        v, ci = 100 * o['hard'], o['ci_hard']
        bar(ax, i, v, .58, c)
        ax.plot([100 * ci[0], 100 * ci[1]], [i, i], color=INK, lw=.8, zorder=4, solid_capstyle='butt')
        ax.text(max(v, 100 * ci[1]) + 2, i, f'{v:.0f}', va='center', ha='left', fontsize=8, color=INK, weight='bold' if c == O else 'normal')


def fin(fig, f, l):
    fig.subplots_adjust(left=l, right=.99, top=.88, bottom=.25, wspace=.14)
    fig.text((l + .99) / 2, .02, 'Accuracy on the two hard conditions (%), 95% interval', ha='center', color=SEC, fontsize=7.5)
    fig.savefig(f'slides/{f}.png')
    plt.close(fig)


fig, ax = plt.subplots(1, 3, figsize=(5.9, 1.55), sharey=True)
for x, (m, n, t) in zip(ax, (('qwen3-8b', 'Qwen3-8B', 'on'), ('qwen3.5-9b', 'Qwen3.5-9B', 'on'), ('llama3.1-8b', 'Llama-3.1-8B', 'off'))):
    T = ld(m)
    panel(x, [('Full conversation', T[f'test|j_direct_{t}'], GY), ('Full conversation + 3 examples', T['test|j_shot'], GY),
              ('80-word memory + 3 examples', T['test|r_plain_shot'], B)], n)
fin(fig, 's_models', .345)

fig, ax = plt.subplots(1, 3, figsize=(5.9, 1.75), sharey=True)
for x, (s, n, sf) in zip(ax, (('test', 'Test (ours)', ''), ('testlong', 'Test + distractors', '_long'), ('peer', "Classmate's data", '_peer'))):
    b, w, l = ld('qwen3-8b' if s == 'test' else 'qwen3-8b_all'), ld('qwen3-8b_woff' + sf), ld('qwen3-8b_lora' + sf)
    panel(x, [('Full conversation', l[f'{s}|j_shot'], GY), ('Memory: base writer, thinking', b[f'{s}|r_plain_shot'], B),
              ('Memory: base writer, no thinking', w[f'{s}|r_plain_shot'], B), ('Memory: fine-tuned writer', l[f'{s}|r_plain_shot'], O)], n)
fin(fig, 's_lora', .345)
