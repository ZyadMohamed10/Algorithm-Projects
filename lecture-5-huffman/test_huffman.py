import unittest
from huffman_lab import count_frequencies, build_tree, make_codes, encode, decode, compress, load_names


class TestHuffman(unittest.TestCase):
    def test_slide_example(self):
        freq = {"L": 40, "B": 25, "S": 15, "Q": 12, "X": 8}
        table = make_codes(build_tree(freq))
        total = sum(freq[c] * len(table[c]) for c in freq)
        self.assertEqual(total, 215)
        self.assertEqual(len(table["L"]), 1)
        self.assertEqual(len(table["B"]), 2)

    def test_prefix_free(self):
        table = make_codes(build_tree(count_frequencies("abracadabra alakazam")))
        codes = list(table.values())
        for i in range(len(codes)):
            for j in range(len(codes)):
                if i != j:
                    self.assertFalse(codes[j].startswith(codes[i]))

    def test_round_trip(self):
        for text in ["hello world", "aaaa", "a", "ab", "L. Messi\nNeymar Jr\nDe Gea"]:
            bits, root, table, freq = compress(text)
            self.assertEqual(decode(bits, root), text)

    def test_frequent_symbol_gets_shorter_code(self):
        table = make_codes(build_tree(count_frequencies("aaaaaaaabbbbccd")))
        self.assertLessEqual(len(table["a"]), len(table["d"]))

    def test_real_names_with_accents(self):
        text = "\n".join(load_names(500))
        bits, root, table, freq = compress(text)
        self.assertEqual(decode(bits, root), text)
        self.assertLess(len(bits), len(text.encode("utf-8")) * 8)


if __name__ == "__main__":
    unittest.main()
