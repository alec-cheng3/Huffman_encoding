class MinPQ:
    """Minimum Priority Queue
    Attributes:
        capacity (int): the capacity of the queue. The default capacity is 2, but will be increased automatically.
        num_items (int): the number of items in the queue.
        arr (list): an array which contains the items in the queue.
    """
    def __init__(self, arr=None):
        if arr is None:
            self.capacity = 2
            self.num_items = 0
            self.arr = [None] * self.capacity
        else:
            self.heapify(arr)

    def __eq__(self, other):
        return isinstance(other, MinPQ)\
             and self.capacity == other.capacity\
             and self.num_items == other.num_items\
             and self.arr == other.arr

    def __repr__(self):
        return "MinpQ({}, {}, {})".format(self.capacity, self.num_items, self.arr)

    def heapify(self, arr):
        """initialize the queue with a given array and convert the array into a min heap
        Attributes:
            arr(list): an array
        Returns
            None : it returns nothing
        """
        if len(arr) == 0 or arr is None:
            self.capacity = 2
            self.num_items = 0
            self.arr = [None] * self.capacity
            return
        self.capacity = len(arr)
        self.num_items = len(arr)
        self.arr = arr
        length = len(arr)
        index = length-1
        while index >= 0:
            self.shift_up(index)
            index -= 1
        return

    def insert(self, item):
        """inserts an item to the queue
        If the capacity == the num_items before inserting an item, enlarge the array.
        Attributes:
            arr(list): a list of integers
            item (any): an item to be inserted to the queue. It is of any data type.
        Returns:
            None : it returns nothing
        """
        if self.capacity == self.num_items:
            self.enlarge()
        self.arr[self.num_items] = item
        self.num_items += 1
        self.shift_up(self.num_items - 1)
        return

    def del_min(self):
        """deletes the minimum item in the queue
        If the capacity > 2 and num_items > 0 and <= capacity // 4, shrink the array
        Attributes:
            arr(list): a list of integers
        Returns:
            any : it returns the minimum item, which has just been deleted
        Raises:
            IndexError : Raises IndexError when the queue is empty
        """

        if self.num_items == 0:
            raise IndexError
        min_item = self.arr[0]
        self.heapify(self.arr[1:self.num_items])
        if self.capacity > 2 and self.num_items and self.capacity >= self.num_items * 4:
            self.shrink()
        return min_item

    def min(self):
        """returns the minimum item in the queue without deleting the item
        Attributes:
            arr(list): a list of integers
        Returns:
            any : it returns the minimum item
        Raises:
            IndexError : Raises IndexError when the queue is empty
        """
        if self.num_items == 0:
            return IndexError
        return self.arr[0]

    def is_empty(self):
        """checks if the queue is empty
        Returns:
            bool : True if empty, False otherwise.
        """
        if self.num_items == 0:
            return True
        return False

    def size(self):
        """returns the number of items in the queue
        Returns:
            int : it returns the number of items in the queue
        """
        return self.num_items

    def enlarge(self):
        """enlarges the array.
        Attributes:
            arr(list): a list of integers
            capacity(int): the capacity of array
        Returns:
            MinPQ: object
        """
        if self is not None:
            self.arr += [None] * self.capacity
            self.capacity = 2 * self.capacity
        return self

    def shrink(self):
        """shrinks the array.
        Attributes:
            arr(list): a list of integers
            capacity(int): the capacity of array
        Returns:
            MinPQ: object
        """
        if self is not None and self.capacity > 2:
            self.capacity = int(self.capacity / 2)
            self.arr = self.arr[:self.capacity]
            if self.num_items > self.capacity:
                self.num_items = self.capacity
        return self

    def shift_down(self, index):
        """shifts down an item oin the list to keep the min heap order
        Attributes:
            arr(list): a list of integers
            index(int): the index of the item of interest
        """
        if index >= self.num_items:
            return
        new_left = self.index_left(index)
        new_right = self.index_right(index)
        imin = self.index_minchild(new_left, new_right, self.num_items - 1)
        if imin is None or self.arr[imin] >= self.arr[index]:
            return 0
        temp = self.arr[index]
        self.arr[index] = self.arr[imin]
        self.arr[imin] = temp
        return self.shift_down(imin)

    def shift_up(self, index):
        """shift up an item in the item to maintain the heap order
        Attributes:
            arr(list): a list of integers
            index(int): the index of the items of interest
        """
        if index >= self.num_items:
            return
        iparent = self.index_parent(index)
        if index == 0 or self.arr[iparent] < self.arr[index]:
            return 0
        temp = self.arr[index]
        self.arr[index] = self.arr[iparent]
        self.arr[iparent] = temp
        if iparent == 0:
            return 0
        return self.shift_up(iparent)

    def index_parent(self, index):
        """compute the index of the parent
        Attributes:
            index(int): index
        Returns:
            int: the index of the parent
        """
        if index >= self.num_items:
            return
        parent = (index - 1)//2
        return parent

    def index_left(self, index):
        """compute the index of the left child
        Attributes:
            index(int): index
        Returns;
            int: index of the left child
        """
        if index >= self.num_items:
            return
        left = 2 * index + 1
        return left

    def index_right(self, index):
        """compute the index of the right child
        Attributes:
            index(int): index
        Returns:
            int: the index of the right child
        """
        if index >= self.num_items:
            return
        right = 2 * index + 2
        return right

    def index_minchild(self, left, right, end):
        """compute the index of the child node with minimum key value
        Attributes:
            arr(list): a list of integers
            index(int): index of node
            end(int): the last index of the heap
        Returns:
            int: the index of the child node with minimum key value
        """
        if left > end:
            return None
        if right > end:
            return None
        if self.arr[left] <= self.arr[right]:
            return left
        return right
