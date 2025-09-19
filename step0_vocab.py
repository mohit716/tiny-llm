# step0_vocab.py
# Minimal starter: build a character vocab + encode/decode. No torch needed.

text = """
To build a tiny LLM, we predict the next character.
Small models can still learn patterns in short texts.
"""

# Unique sorted characters
chars = sorted(set(text))
stoi = {ch: i for i, ch in enumerate(chars)}
itos = {i: ch for ch, i in stoi.items()}

def encode(s: str):
    """List[int]: map each char -> id"""
    return [stoi[c] for c in s]

def decode(ids):
    """str: map each id -> char"""
    return ''.join(itos[i] for i in ids)

if __name__ == "__main__":
    sample = "LLM"
    ids = encode(sample)
    back = decode(ids)
    print(f"vocab_size={len(chars)}")
    print(f"sample='{sample}' -> ids={ids} -> back='{back}'")


