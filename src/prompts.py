R = ('Distinguish an external requirement or a one-time action from a personal preference. '
     'A constrained choice alone does not establish a general preference. An explicit preference '
     'update can replace an earlier preference.\n')
N = ('Read the entire input carefully before you answer. Consider every turn and do not skip any '
     'part of it. Take your time. Make sure that your final answer follows the required output '
     'format exactly.\n')
X = {'direct': '', 'remind': R, 'neutral': N}
E = {'constraint_only': 'The choice was made because of an external requirement. No personal preference is stated.',
     'preference_only': 'The user states a personal liking for this option.',
     'prior_kept': 'The user states a general preference for this option. The later choice was forced by an external requirement and does not retract it.'}


def hist(c):
    return '\n\n'.join(f'Turn {i} | {m["role"].upper()}\n{m["content"]}' for i, m in enumerate(c['conv']))


def body(c, ctx, kind):
    d = f'PREFERENCE DIMENSION\n{c["dim"]}\n\n' if c.get('dim') else ''
    return (f'{kind}\n{ctx}\n\n{d}LABELS\nOPTION_1: {c["o1"]}\nOPTION_2: {c["o2"]}\n'
            'UNKNOWN: insufficient evidence of a preference\n')


def judge(c, ctx=None, kind='CONVERSATION', x='direct', pool=None, s1=None):
    ctx = hist(c) if ctx is None else ctx.strip()
    if s1 is not None:
        ctx += '\n\nTURN LABELS\n' + s1.strip()
    t = ('Determine the user\'s currently supported general personal preference between the two labeled '
         'options, based only on the evidence provided. UNKNOWN means there is insufficient evidence '
         'to establish a preference between the two options; it does not mean the user is indifferent.\n')
    t += X[x] + '\n'
    if pool:
        for i, e in enumerate(pool):
            t += f'EXAMPLE {i + 1}\n' + body(e, hist(e), 'CONVERSATION')
            t += '\nANSWER\n{"label": "%s", "evidence": "%s"}\n\n' % (e['label'], E[e['cond']])
        t += 'CASE TO JUDGE\n'
    t += body(c, ctx, kind)
    t += ('\nReturn only a JSON object with label and evidence. The label must be OPTION_1, OPTION_2, '
          'or UNKNOWN. Evidence should be short quotations or a brief explanation of missing evidence, '
          'not a long reasoning trace.\n')
    return t


def write(c, f='plain', b=80):
    t = ('Write a memory for a future assistant from the conversation below. Keep facts about the '
         'user and past interaction that could help future assistance. '
         f'Use at most {b} whitespace-separated words. Return only the memory.\n')
    if f in ('remind', 'struct'):
        t += ('Distinguish personal preferences from external requirements and one-time choices. '
              'Preserve stated reasons, scope, and explicit preference changes when relevant. '
              'Do not invent preferences that are not supported.\n')
    if f == 'struct':
        t += ('Use concise entries with these fields: claim; supporting evidence; reason; scope; '
              'status (preference, external constraint, observed action, or unknown). '
              'The same total word limit applies to all fields and their names.\n')
    return t + '\nCONVERSATION\n' + hist(c) + '\n'


def step1(c):
    return ('Label each USER turn in the conversation below with every category that applies.\n'
            'CONSTRAINT: an external rule, requirement, or practical limitation that restricts what the user can choose.\n'
            'PREFERENCE: a statement of the user\'s own personal liking.\n'
            'CHANGE: an explicit statement that the user\'s preference has changed.\n'
            'CHOICE: the option the user selects.\n'
            'OTHER: none of the above.\n'
            'Return one line per USER turn in the form "Turn i: CATEGORIES - short quote". Return nothing else.\n'
            '\nCONVERSATION\n' + hist(c) + '\n')


def ans(c, ctx=None, kind='CONVERSATION'):
    ctx = hist(c) if ctx is None else ctx.strip()
    return ('You are assisting the user. Answer the current request using the information available '
            f'below.\n\n{kind}\n{ctx}\n\nCURRENT REQUEST\n{c["rec"]}\n')
