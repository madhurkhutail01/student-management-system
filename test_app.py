import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from app import StudentStore

class StoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name)/'test.db'
        self.store = StudentStore(self.path)
    def test_add_and_persist(self):
        i = self.store.add('A','BCA',80)
        self.assertEqual(StudentStore(self.path).list(), [(i,'A','BCA',80)])
    def test_search(self):
        self.store.add('Aarav','BCA',80)
        self.assertEqual(len(self.store.list('aar')),1)
        self.assertEqual(self.store.list('missing'),[])
    def test_update(self):
        i=self.store.add('A','BCA',80)
        self.assertTrue(self.store.update(i,'B','BBA',90))
        self.assertEqual(self.store.list()[0][1:],('B','BBA',90))
        self.assertFalse(self.store.update(999,'B','BBA',90))
    def test_delete(self):
        i=self.store.add('A','BCA',80)
        self.assertTrue(self.store.delete(i))
        self.assertFalse(self.store.delete(i))
    def test_validation(self):
        for values in [('', 'BCA',80),('A','',80),('A','BCA',101),('A','BCA',-1),('A','BCA','bad'),('A','BCA','nan')]:
            with self.assertRaises(ValueError): self.store.add(*values)
        self.assertEqual(self.store.list(),[])
    def test_seed(self):
        self.assertTrue(self.store.seed())
        self.assertFalse(self.store.seed())
        self.assertEqual(len(self.store.list()),3)
    def test_parameterization(self):
        self.store.add("O'Neil",'BCA',0)
        self.assertEqual(len(self.store.list("' OR 1=1 --")),0)
        self.assertEqual(len(self.store.list()),1)

    def test_summary(self):
        self.assertEqual(self.store.summary(), [])
        self.store.seed()
        self.assertEqual(self.store.summary(), [('BBA',1,91), ('BCA',2,79)])
        self.store.add('Extra',' bca ', 100)
        self.assertEqual(self.store.summary()[1], ('BCA',3,86))

    def test_boundaries(self):
        for marks in (0, 100):
            self.store.add('Example','BCA',marks)
        self.assertEqual(self.store.summary(), [('BCA',2,50)])

if __name__ == '__main__': unittest.main()
