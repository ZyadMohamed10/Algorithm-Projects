import csv
import heapq
import math
import time
import matplotlib.pyplot as plt


def load_names(n):
    names = []
    with open("players.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            names.append(row["Name"])
    return names[:n]


def count_frequencies(text):
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1
    return freq


def build_tree(freq):
    heap = []
    counter = 0
    for ch, f in freq.items():
        heap.append((f, counter, ch))
        counter += 1
    heapq.heapify(heap)
    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)
        heapq.heappush(heap, (f1 + f2, counter, (left, right)))
        counter += 1
    return heap[0][2]


def make_codes(node, prefix="", table=None):
    if table is None:
        table = {}
    if isinstance(node, tuple):
        make_codes(node[0], prefix + "0", table)
        make_codes(node[1], prefix + "1", table)
    else:
        table[node] = prefix or "0"
    return table


def encode(text, table):
    return "".join(table[ch] for ch in text)


def decode(bits, root):
    if not isinstance(root, tuple):
        return root * len(bits)
    out = []
    node = root
    for b in bits:
        node = node[0] if b == "0" else node[1]
        if not isinstance(node, tuple):
            out.append(node)
            node = root
    return "".join(out)


def compress(text):
    freq = count_frequencies(text)
    root = build_tree(freq)
    table = make_codes(root)
    return encode(text, table), root, table, freq


if __name__ == "__main__":
    slide = {"L": 40, "B": 25, "S": 15, "Q": 12, "X": 8}
    slide_table = make_codes(build_tree(slide))
    slide_bits = sum(slide[c] * len(slide_table[c]) for c in slide)
    print("slide example:", slide_table, "->", slide_bits, "bits (fixed 3-bit code: 300)")

    sizes = [100, 500, 1000, 2000]
    rows = []
    print("\nn names, characters, distinct symbols, original bits, fixed bits, huffman bits, saved vs original, time ms")
    for n in sizes:
        text = "\n".join(load_names(n))
        start = time.perf_counter()
        bits, root, table, freq = compress(text)
        elapsed = (time.perf_counter() - start) * 1000
        assert decode(bits, root) == text

        original = len(text.encode("utf-8")) * 8
        fixed = len(text) * math.ceil(math.log2(len(freq)))
        saved = round(100 * (1 - len(bits) / original), 1)
        rows.append((n, original, fixed, len(bits)))
        print(n, len(text), len(freq), original, fixed, len(bits), str(saved) + "%", round(elapsed, 2))

    print("\nshortest and longest codes for", sizes[-1], "names:")
    ordered = sorted(table, key=lambda c: (len(table[c]), c))
    for ch in ordered[:6] + ordered[-3:]:
        print("  ", repr(ch), "freq", freq[ch], "code", table[ch])

    xs = [r[0] for r in rows]
    plt.plot(xs, [r[1] / 8000 for r in rows], marker="o", label="original (8 bits per character)")
    plt.plot(xs, [r[2] / 8000 for r in rows], marker="s", label="fixed-length code")
    plt.plot(xs, [r[3] / 8000 for r in rows], marker="^", label="Huffman")
    plt.title("Compressing FIFA 19 player names")
    plt.xlabel("number of names")
    plt.ylabel("size (kilobytes)")
    plt.legend()
    plt.grid(True)
    plt.savefig("result.png", dpi=120)
    plt.show()
