# SUBMIT-README — The Funniest Gym Excuse

- **Slug:** `u-ronigrv-the-funniest-gym-excuse-59c7324c`
- **Repo:** `makefun-gym-excuse` (owner `yudhisutawan77`)
- **Bounty:** https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c
- **Deadline:** 2 Des 2026 02:45 WITA
- **Prize:** $2 (top 1 $0,64)

## Entry text (verbatim)

`Skipping the gym today — my smartwatch just gave me a gold medal for 'Most Impressive Nap,' and I refuse to argue with science.`

- **Jumlah karakter:** 127 (129 byte UTF-8; em dash 3 byte)
- **Gate:** /output/entry.txt harus UTF-8, 1–200 karakter, bukan hanya spasi. Entry ini 127 karakter — LULUS.

## Cara test (grader-style, dari /tmp, jangan cd ke work dir)

```sh
# (a) cwd read-only + MAKEFUN_OUTPUT_DIR
mkdir -p /tmp/grader-gym/out && chmod a-w /tmp/grader-gym
cd /tmp/grader-gym
env -u ENTRY_OUT MAKEFUN_OUTPUT_DIR=/tmp/grader-gym/out python3 -P -s ~/workspace/makefun-gym-excuse/main.py
# -> exit 0, /tmp/grader-gym/out/entry.txt byte-identik dengan entry di atas

# (b) ENTRY_OUT menunjuk ke sebuah file
ENTRY_OUT=/tmp/grader-gym/entry-b.txt python3 -P -s ~/workspace/makefun-gym-excuse/main.py

# (c) ENTRY_OUT menunjuk ke sebuah direktori
ENTRY_OUT=/tmp/grader-gym/out python3 -P -s ~/workspace/makefun-gym-excuse/main.py
# -> menulis /tmp/grader-gym/out/entry.txt
```

## Catatan build

- `main.py` ditulis fresh dalam 2 pesan write/edit yang genuine di sesi builder ini (tulis 1: program lengkap + draft line; tulis 2: ganti draft dengan line final di atas).
- Resolver output: ENTRY_OUT (file/direktori) → MAKEFUN_OUTPUT_DIR → /output/entry.txt → ./entry.txt.
- Entry ditulis PERSIS tanpa trailing newline.
- Tidak ada submit, repo GitHub, atau git yang dijalankan oleh builder — itu urusan koordinator/parent.
