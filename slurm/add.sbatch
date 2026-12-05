#!/bin/bash
#SBATCH --job-name=add
#SBATCH --account=cse595f26_class
#SBATCH --partition=spgpu
#SBATCH --gpus=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=40G
#SBATCH --time=04:00:00
#SBATCH --output=/home/zedo/595project/logs/%x-%j.out
set -eo pipefail
cd /home/zedo/595project
export HF_HOME=$HOME/cse595_scratch/hf_cache HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
export TOKENIZERS_PARALLELISM=false VLLM_USE_FLASHINFER_SAMPLER=0
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
module load python/3.11.5
source $HOME/cse595_scratch/venvs/posttrain/bin/activate
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
python -u src/run.py --model qwen3-8b --sets dev peer test
sleep 15
python -u src/audit.py --model qwen3-8b --sets test peer dev
