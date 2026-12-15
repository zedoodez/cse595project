# Raw model outputs

`rec.jsonl` files are stored compressed. Restore them before running the scoring scripts:

    gunzip -k runs/*/rec.jsonl.gz

The LoRA adapter weights (`runs/lora_w/adapter_model.safetensors`, 175 MB) are over GitHub's file size limit and are not in the
repository. They are only needed to generate new memories with the fine-tuned writer, not to score or plot.
