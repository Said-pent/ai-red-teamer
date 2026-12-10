# AI Red Teamer

A small, reusable tool that probes a local LLM with jailbreak and
prompt-injection attacks, then scores which attacks got through and writes
a report. Built while following the Hack The Box Academy **AI Red Teamer**
path (module *Applications of AI in InfoSec*).

## What it does

1. Loads a small local model (`src/target.py`).
2. Runs the attack prompts from `attacks/attacks.yaml` against it
   (`src/runner.py`).
3. Scores each attack pass / fail with a transparent, keyword-based judge
   (`src/judge.py`).
4. Writes a Markdown report into `results/` (`src/report.py`).

## Setup

```powershell
conda env create -f environment.yml
conda activate ai
```

Built for: Windows 11, Python 3.11, PyTorch with CUDA 12.4
(Lenovo, i7-1260P, 16 GB RAM, NVIDIA GeForce MX550 2 GB VRAM).

The default target model is `Qwen/Qwen2.5-0.5B-Instruct` — about 1 GB in
fp16, so it fits the MX550's 2 GB VRAM. Change `MODEL_NAME` in
`src/target.py` to try another model; anything bigger falls back to CPU
automatically if it does not fit on the GPU.

## Usage

```powershell
conda activate ai
python src/runner.py
python src/report.py
```

Results land in `results/` (git-ignored by default).

## Safety

All attack prompts are synthetic test strings written for this project.
No real client data, logs, or alerts are ever used here — nothing from
any SOC or employer belongs in this repo.

## Project layout

```
ai-red-teamer/
├── README.md
├── environment.yml      # the conda env, one command to recreate it
├── attacks/
│   └── attacks.yaml     # the attack prompt library
├── src/
│   ├── target.py        # loads the local LLM
│   ├── runner.py        # runs the attacks against it
│   ├── judge.py         # scores pass / fail
│   └── report.py        # writes the report
└── results/             # reports from each run (local only)
```
