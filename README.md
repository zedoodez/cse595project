# Choice Is Not Preference

CSE 595 (Fall 2026), Team 18: Yufeng Zeng, Hanyun Cui, Ze Dong.

[Final report (PDF)](report/acl/report.pdf) · [LaTeX source](report/acl/report.tex) · [Slides](slides/18-slides.pdf) · [Detailed results](report/report.md)

Assistants that keep a memory can mistake what a user chose for what the user likes. We build controlled conversations
in which the final choice is the same but the reason differs, test whether models keep that difference when they judge
the full conversation (RQ1) and after writing an 80-word memory (RQ2), and fine-tune the memory writer with LoRA (RQ3).

## Layout

```text
data/      test.jsonl (150) · testlong.jsonl (test + distractor turns) · peer.jsonl (100, classmate) · dev.jsonl (100, pilot)
           train.jsonl (480)
src/       spec_test.py, spec_train.py   scenario specifications
           build.py, build_train.py      -> data/test*.jsonl, data/train.jsonl
           data.py                       -> data/dev.jsonl, data/peer.jsonl (from the pilot folder, env PILOT)
           prompts.py                    all prompts
           run.py                        judgments, memories, reader answers, recommendation answers (vLLM)
           train.py                      LoRA adapter for the memory writer
           audit.py, rec.py              judge model on memories / on recommendation answers
           score.py, audit_score.py, rec_score.py, bow.py, agree.py, hcheck_score.py, fail.py   tables
           rec_ci.py                     Wilson intervals and McNemar tests for the recommendation answers
           fig.py, report.py             figures and report/report.md
           hcheck.py                     sample for checking the judge model
annot/     GUIDE.md, labels_*.csv, key.json      human label check of the test set
           hcheck/                               check of the memory audit and the recommendation scoring
report/    acl/ (final report and LaTeX source), report.md, per-model tables (*.md, *.json), fig/
slurm/     job scripts used on Great Lakes (one A40)
runs/      raw model outputs and judge answers (rec.jsonl gzipped, see below)
```

## Raw outputs (`runs/`)

`runs/<model><tag>/rec.jsonl` has every prompt and output (thinking included), `audit.jsonl` and `recj.jsonl` the judge
answers, and `runs/lora_w/` the LoRA adapter config and training loss. The large `rec.jsonl` files are over GitHub's
100 MB limit, so they are stored gzipped. Restore them after cloning:

```bash
gunzip -k runs/*/rec.jsonl.gz
```

Everything in `report/` can be rebuilt from `runs/` on a CPU. The adapter weights
(`runs/lora_w/adapter_model.safetensors`, 175 MB) are not in git; they are only needed to write new memories with the
fine-tuned writer. Retrain them with `src/train.py` or copy them from Great Lakes.

## Reproduce

GPU steps need one 48 GB GPU (A40) and model weights in `$WEIGHTS/<name>` (Qwen3-8B, Qwen3.5-9B, Llama-3.1-8B-Instruct,
and the judge Qwen3.8-27B-FP8). About 17 GPU hours in total.

```bash
pip install -r requirements.txt
export WEIGHTS=/path/to/weights                          # default: the course turbo folder
python src/build.py && python src/build_train.py         # data (already in data/)

# GPU, in this order (slurm/*.sbatch run the same commands; submit from the project folder)
python src/run.py --model qwen3-8b --sets dev peer test             # RQ1 + RQ2, 3 seeds
python src/run.py --model qwen3-8b --sets testlong --lite
python src/run.py --model qwen3.5-9b --sets test ...                # submitted through slurm/run.sbatch; Qwen3.5-9B
python src/run.py --model llama3.1-8b --sets test ...               #   used the reduced setting list (report, Section 6)
python src/train.py --out runs/lora_w                               # RQ3
python src/run.py --model qwen3-8b --tag _woff --wthink off --lite --ans --sets test peer testlong
python src/run.py --model qwen3-8b --tag _lora --wthink off --lora runs/lora_w --lite --ans --sets test peer testlong
python src/audit.py --model qwen3-8b --sets test peer dev           # also for qwen3-8b_woff, qwen3-8b_lora, qwen3.5-9b, llama3.1-8b
python src/rec.py

# CPU
python src/score.py --model qwen3-8b --sets test                    # one call per model / tag / set, see report/
python src/audit_score.py qwen3-8b test
python src/rec_score.py
python src/rec_ci.py                                                # intervals and paired tests for report Section 5.5
python src/bow.py test peer dev
python src/agree.py                                                 # human label check
python src/hcheck.py                                                # sample for the judge check (once)
python src/hcheck_score.py                                          # after annot/hcheck/*.csv are filled in
python src/fail.py test && python src/fail.py peer                  # errors left after fine-tuning
python src/fig.py && python src/report.py
# report/acl/report.tex is now edited by hand; rerunning report_tex.py overwrites it
(cd report/acl && pdflatex report.tex && bibtex report && pdflatex report.tex && pdflatex report.tex)   # ACL-format PDF
```

All GPU scripts skip work that is already in `runs/`, so a cut-off job continues when it is submitted again.
Sampling seeds are fixed per case (`crc32(id|exp|seed)`), so a rerun gives the same outputs up to vLLM nondeterminism.

## What is model-generated

All conversations and labels were generated with AI assistance. Two annotators checked the test labels
(`report/agree.md`). The memory audit and the recommendation scoring use a judge model; Yufeng Zeng manually reviewed
60 memories and 60 recommendation answers, providing 360 judgments
(`annot/hcheck/`, `report/hcheck.md`, report Section 5.7).
