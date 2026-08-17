# Codificador FEA

This is a small command-line text encoder/decoder written in Python I built back in 2021 while learning Python. I built it as a personal project to practice string manipulation, file I/O, and proper code design. I became interested in cryptography and ciphers, so this was the perfect project. I called it Adansonia because at the time I really liked Baobabs (Adansonia Grandidieri).

**FEA** stands for *"Factor de Encriptación Aleatorio"*.

## Overview

`codificador` scrambles text using a rotating set of substitution keys shared between two parties. Anyone with the same `keys.txt` file can decode a message; without it, the ciphertext is just noise. There's no password beyond possessing that key file.

## How It Works

1. **Alphabet.** `funciones.py` defines a `base` alphabet covering every ASCII letter (upper and lower case), digit, punctuation mark, and space (`string.ascii_letters + string.digits + string.punctuation + ' '`).
2. **Keys.** `keys.txt` stores several lines, each a random permutation of `base`. Each line is one substitution key: the character at position *n* in `base` maps to the character at position *n* in that key.
3. **Encoding.**
   - Accents are stripped (`á → a`, `ñ → n`, …) and any character outside the alphabet is replaced with `x`.
   - The text is split into small chunks (1–3 characters, chosen at random).
   - Each chunk is substituted using a *randomly chosen* key from `keys.txt` — so a single message can use several different keys.
   - A short "splitter" plus an encrypted trailer (recording which keys and chunk size were used) is appended to the ciphertext, encrypted with a fixed internal key (`numbers_key`). This lets the decoder reconstruct the exact sequence of keys used, without exchanging anything beyond the ciphertext itself.
4. **Decoding** reverses the process: it locates the splitter, decrypts the trailer to recover the keys/chunk size, and substitutes each chunk back to plaintext.

## Requirements

- Python 3.8+
- No external dependencies — only the standard library (`string`, `random`) is used.

## Usage

Run the main script from the project folder (it needs `keys.txt` next to it):

```bash
python codificador.py
```

You'll be prompted for text, then asked whether to encode or decode it:

```
BIENVENIDO AL ENCRIPTADOR DE TEXTOS FEA (FACTOR DE ENCRIPTACIÓN ALEATORIO)
  *introduce 'new keys' para generar nuevas claves de (de)codificación*

    Texto: Hola Mundo, esto es una prueba!
    Codificar (1) o decodificar (2)?>>> 1
 ncw:T?0.I{^4}0qOW3bu>qGmIudFea ncw:V-_KKrVlVv-K
```

Feeding that output back in and choosing option `2` recovers the original text.

### Generating new keys

Type `new keys` at the text prompt to regenerate `keys.txt` in place (this **overwrites the existing file**). Both parties need to be using the same `keys.txt` to communicate — share the regenerated file out of band.

## Project Structure

| File | Purpose |
|---|---|
| `codificador.py` | Entry point. Prompts for text, then encodes or decodes it. |
| `funciones.py` | Core logic: alphabet definition, accent stripping, chunked substitution encrypt/decrypt, and key generation. |
| `keys.txt` | The shared substitution keys, one permutation of the alphabet per line. |
| `random_key_generator.py` | Standalone script for regenerating `keys.txt` outside of the main app. |
| `real_word_checker.py`, `words_database.txt`, `cool_letters.txt` | Leftovers from earlier experiments (an unused heuristic for guessing plaintext vs. ciphertext, and an ASCII-art banner). Not used by the current program. |

## Known Limitations

- `random_key_generator.py` generates each key with `random.choices()`, which samples *with replacement*. A proper substitution key must be a full permutation of the alphabet (no repeats); a key with duplicate characters can make some inputs undecodable. The key-generation logic reachable from inside `codificador.py` (`funciones.generate_key`, triggered by typing `new keys`) does not have this issue — it produces a proper permutation.
- Accent stripping and the `x` fallback for unsupported characters are lossy: the original text isn't always fully recoverable if it contained characters outside the supported alphabet.
