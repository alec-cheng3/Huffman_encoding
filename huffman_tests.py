import unittest
import filecmp
from huffman_coding import *

class TestList(unittest.TestCase):
   
   def test1(self):
      huffman_encode_bin("test1.txt", "test1.bin")
      huffman_decode_bin("test1.bin", "test1.out")
      self.assertTrue(filecmp.cmp("test1.txt", "test1.out"))

   def test2(self):
      huffman_encode_bin("test2.txt", "test2.bin")
      huffman_decode_bin("test2.bin", "test2.out")
      self.assertTrue(filecmp.cmp("test2.txt", "test2.out"))

   
   def test3(self):
      huffman_encode_bin("test3.txt", "test3.bin")
      huffman_decode_bin("test3.bin", "test3.out")
      self.assertTrue(filecmp.cmp("test3.txt", "test3.out"))


if __name__ == '__main__': 
   unittest.main()
