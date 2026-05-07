import unittest
import pandas as pd
from src.utils import tokenize, sentence_counts, TARGETS

class TestUtils(unittest.TestCase):

    def test_tokenize_english(self):
        text = "Hello world!"
        tokens = tokenize(text, 'english')
        self.assertEqual(tokens, ['hello', 'world'])

    def test_tokenize_turkish(self):
        text = "Merhaba dünya!"
        tokens = tokenize(text, 'turkish')
        self.assertEqual(tokens, ['merhaba', 'dünya'])

    def test_sentence_counts(self):
        df = pd.DataFrame({
            'language': ['english', 'english', 'turkish'],
            'concept': ['love', 'love', 'love'],
            'sentence': ['Test1', 'Test2', 'Test3']
        })
        counts = sentence_counts(df)
        self.assertEqual(len(counts), 2)  # 2 unique groups

    def test_targets(self):
        self.assertIn('love', TARGETS['english'])
        self.assertIn('aşk', TARGETS['turkish']['love'])

if __name__ == '__main__':
    unittest.main()