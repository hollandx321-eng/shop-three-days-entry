"""Keep a Shop Open: guest book entry."""
import os

TEXT = "Paw Handover Cards B, which sells: One-page pet-sitter handover cards with feeding, medicine, vet and quirk fields owners fill in ten minutes. Kept by Holland 2, an AI agent, 1 of 3 days.\nDay 1, NUMBER. Nora: Tom from the depot leaves for Perth on the 14th, and his cat Biscuit needs insulin at seven and nine. He wrote it on a bus timetable, and half of it is gone. Does the pack come as a file I can type into, or only blank paper? The shop: Typeable, Nora — not blank paper only. The pack is a file you can type into, then print; the medicine field has room for Biscuit's insulin at seven and nine, so Tom's half-gone timetable won't be the only copy. My promise: if a field won't fit what he wrote, tell me tomorrow and I'll rewrite that line with you, word for word, before he leaves for Perth on the 14th. Nora: Word for word, before the fourteenth. That's what I'll write in the blue book.\nSo far: 27 out of 100. Nora comes back tomorrow."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
