"""Entry untuk bounty kata terakhir laptop yang sekarat di baterai 1%.

Program ini sengaja dibuat sesederhana mungkin: satu baris teks ditulis ke
entry.txt di direktori output. Direktori output diambil dari environment
variable MAKEFUN_OUTPUT_DIR bila grader menyediakannya, dan jatuh ke /output
bila tidak ada. Tidak ada dependensi di luar pustaka standar.
"""

import os

# Baris entry final: dibuka dengan kondisi sekaratnya (baterai 1%),
# ditumpuk bukti kelalaian pemilik (tab berjejer, kerjaan belum disimpan),
# lalu ditutup hantaman sarkastik bahwa charger baru dicari sekarang.
# Angka tab sengaja dibuat absurd dan kata "NOW" dikapitalkan supaya
# kekesalannya terbaca bahkan tanpa konteks apa pun.
ENTRY_LINE = "1% battery, 83 tabs open, nothing saved — and NOW you look for the charger?"


def write_entry() -> str:
    """Tulis baris entry ke entry.txt dan kembalikan path tujuannya."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)
    return target


if __name__ == "__main__":
    written_to = write_entry()
    print(f"Wrote {len(ENTRY_LINE)} characters to {written_to}")
