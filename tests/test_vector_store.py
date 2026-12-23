import os
import sqlite3
import tempfile
import unittest
from contextlib import contextmanager
from types import SimpleNamespace
from unittest.mock import patch

from langchain_core.embeddings import DeterministicFakeEmbedding
from langchain_core.vectorstores import InMemoryVectorStore

from flask_utils import pdf_processing_utils as pdf


class VectorStoreTest(unittest.TestCase):
    def test_saved_index_can_be_searched(self):
        db = sqlite3.connect(':memory:')

        @contextmanager
        def connection():
            yield db

        fake = DeterministicFakeEmbedding(size=16)
        chunks = [SimpleNamespace(text='alpha'), SimpleNamespace(text='beta')]
        with tempfile.TemporaryDirectory() as tmp, patch.object(pdf, 'OpenAIEmbeddings', lambda: fake):
            pool = SimpleNamespace(get_connection=connection)
            self.assertTrue(pdf.store_document_embeddings(pool, 7, 'user', chunks, tmp))
            saved = db.execute('SELECT persist_directory FROM chroma_vectorstores').fetchone()[0]
            store = InMemoryVectorStore.load(os.path.join(saved, 'vectors.json'), fake)
            self.assertEqual(store.similarity_search('beta', k=1)[0].page_content, 'beta')


if __name__ == '__main__':
    unittest.main()
