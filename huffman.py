
"""HuffmanNode
CPE202

Author:
    Put your name here
"""
class HuffmanNode:
    """Write docstring for this class
    Attributes:
        frequency(int): character's frequency
        char(int): a character
        left(HuffmanNode): storing a pointer for the left subtree
        right(HuffmanNode): right for the right subtree
    """
    def __init__(self, frequency, char=None, left=None, right=None):
        self.freq = frequency
        self.char = char
        self.left = left
        self.right = right

    def __eq__(self, other):
        return isinstance(other, HuffmanNode)\
             and self.freq == other.freq\
             and self.char == other.char\
             and self.left == other.left\
             and self.right == other.right

    def __repr__(self):
        #return "HuffmanNode({}, {}, {}, {})".format(self.freq, self.char, self.left, self.right)
        if self.left==None and self.right==None:
            return "HuffmanLeave({}/{})".format(self.char, ord(self.char))
        else:
            return "HuffmanNode({}, {})".format(self.left, self.right)

    def __lt__(self, other):
        """Implementing this function let you compare two HuffmanNode objects
         with < in your program
        Args:
            other (HuffmanNode): other HuffmanNode object to be compared with self
        Returns:
            True if self <= other, else return False
        """
        if self.freq < other.freq:
            return True
        if self.freq == other.freq:
            if ord(self.char) < ord(other.char):
                return True
        return False

    def __gt__(self, other):
        if self.freq > other.freq:
            return True
        if self.freq == other.freq:
            if ord(self.char) > ord(other.char):
                return True
        return False

    def __le__(self, other):
        if self.freq <= other.freq:
            return True
        return False

    def __ge__(self, other):
        if self.freq >= other.freq:
            return True
        return False

    def __ne__(self, other):
        if self.freq != other.freq:
            return True
        return False


