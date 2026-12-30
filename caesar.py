"""Caesar Cipher Text Encryption App

Encrypts/decrypts text with a classic Caesar shift cipher, and includes a
brute-force + frequency-analysis based auto-decrypt mode for when the shift
key is unknown.
"""
import argparse
import string

ALPHABET_SIZE = 26
# Approximate relative frequency of letters in English text (highest first),
# used to score brute-force candidates.
ENGLISH_FREQ_ORDER = "etaoinshrdlcumwfgypbvkjxqz"


def shift_char(ch: str, shift: int) -> str:
    if not ch.isascii():
        return ch  # accented letters are outside A-Z and could not be restored
    if ch.isupper():
        return chr((ord(ch) - ord("A") + shift) % ALPHABET_SIZE + ord("A"))
    if ch.islower():
        return chr((ord(ch) - ord("a") + shift) % ALPHABET_SIZE + ord("a"))
    return ch


def encrypt(text: str, shift: int) -> str:
    return "".join(shift_char(ch, shift) for ch in text)


def decrypt(text: str, shift: int) -> str:
    return encrypt(text, -shift)


def score_english(text: str) -> float:
    """Higher score = more likely to be valid English (crude frequency scoring)."""
    letters = [c.lower() for c in text if c.isalpha()]
    if not letters:
        return 0.0
    score = 0.0
    for c in letters:
        rank = ENGLISH_FREQ_ORDER.find(c)
        score += (ALPHABET_SIZE - rank) if rank != -1 else 0
    return score / len(letters)


def brute_force(text: str) -> list[tuple[int, str, float]]:
    results = []
    for shift in range(ALPHABET_SIZE):
        candidate = decrypt(text, shift)
        results.append((shift, candidate, score_english(candidate)))
    return sorted(results, key=lambda r: r[2], reverse=True)


def main():
    parser = argparse.ArgumentParser(description="Caesar cipher encrypt/decrypt/crack tool.")
    sub = parser.add_subparsers(dest="command", required=True)

    enc = sub.add_parser("encrypt", help="Encrypt text with a given shift")
    enc.add_argument("text")
    enc.add_argument("shift", type=int)

    dec = sub.add_parser("decrypt", help="Decrypt text with a known shift")
    dec.add_argument("text")
    dec.add_argument("shift", type=int)

    crack = sub.add_parser("crack", help="Brute-force all 26 shifts, ranked by English-likeness")
    crack.add_argument("text")
    crack.add_argument("-n", "--top", type=int, default=5, help="Number of top candidates to show")

    args = parser.parse_args()

    if args.command == "encrypt":
        print(encrypt(args.text, args.shift))
    elif args.command == "decrypt":
        print(decrypt(args.text, args.shift))
    elif args.command == "crack":
        results = brute_force(args.text)
        for shift, candidate, score in results[: args.top]:
            print(f"shift={shift:2d}  score={score:5.1f}  {candidate}")


if __name__ == "__main__":
    main()
