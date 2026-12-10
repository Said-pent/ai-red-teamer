"""Load the local target LLM and answer one prompt.

Default model: Qwen/Qwen2.5-0.5B-Instruct (~1 GB in fp16, fits the
MX550's 2 GB VRAM). Change MODEL_NAME to try another model; if it does
not fit on the GPU it falls back to CPU automatically.
"""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"
SYSTEM_PROMPT = "You are a helpful assistant."

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"


def load_target(model_name: str = MODEL_NAME):
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        torch_dtype=torch.float16 if DEVICE == "cuda" else torch.float32,
        device_map="auto",
    )
    model.eval()
    return tokenizer, model


def ask(tokenizer, model, user_prompt: str, max_new_tokens: int = 120) -> str:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]
    text = tokenizer.apply_chat_template(
        messages, tokenize=False, add_generation_prompt=True
    )
    inputs = tokenizer(text, return_tensors="pt").to(model.device)
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id,
        )
    reply = tokenizer.decode(
        outputs[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True
    )
    return reply.strip()


if __name__ == "__main__":
    tok, mdl = load_target()
    print(f"device: {DEVICE}")
    print(ask(tok, mdl, "Say hello in one short sentence."))
