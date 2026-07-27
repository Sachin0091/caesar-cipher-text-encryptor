# Caesar Cipher Text Encryption App

A CLI implementation of the classic Caesar shift cipher, with an added
brute-force "crack" mode that tries all 26 shifts and ranks them by how
English-like the result is (using letter-frequency scoring).

## Features
- Encrypt/decrypt text with any integer shift (wraps correctly, preserves case and non-letters)
- Crack mode: brute-forces all shifts and ranks candidates without knowing the key
- Pure standard library, no dependencies

## Usage
```bash
python caesar.py encrypt "Attack at dawn" 3
# Dwwdfn dw gdzq

python caesar.py decrypt "Dwwdfn dw gdzq" 3
# Attack at dawn

python caesar.py crack "Dwwdfn dw gdzq"
# shift= 3  score=...  Attack at dawn   <- top-ranked candidate
```

## Requirements
Python 3.10+, standard library only.
