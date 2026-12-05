from unittest import TestCase
from src.starter import Chunk, chunk_pages


class StarterTest(TestCase):
    def test_offsets_and_page_numbers(self):
        self.assertEqual(chunk_pages(["", "abcdef"], 4, 1),
                         [Chunk(2, 0, 4, "abcd"), Chunk(2, 3, 6, "def")])

    def test_invalid_overlap(self):
        with self.assertRaises(ValueError):
            chunk_pages(["paper"], 4, 4)
