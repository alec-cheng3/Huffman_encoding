"""Huffman Coding
CPE202

Author:
    Put your name here
"""
from huffman import HuffmanNode
from min_pq import MinPQ


def cnt_freq(filename):
    """returns a Python list of 256 integers the frequencies of characters in file
    Attributes:
        filename(str): input file
    Returns:
        list: a list of 256 containing the frequnecies of the characters
    """
    list_freq = [0] * 256
    fin = open(filename, "r")
    lines = fin.readlines()
    for line in lines:
        for char in line:
            list_freq[ord(char)] += 1
    fin.close()
    return list_freq

def create_huff_tree(list_of_freqs):
    """returns the root node of a Huffman Tree
    Attributes:
        list_of_freqs(list): the list of 256 integers from cnt_freq
    Returns:
        HuffmanNode: the head of the list
    """
    huffman_tree_list = []
    if len(list_of_freqs) == 0:
        return None
    for i in range(len(list_of_freqs)):
        if list_of_freqs[i] > 0:
            huffman_tree_list.append(HuffmanNode(list_of_freqs[i], chr(i)))

    heap = MinPQ(huffman_tree_list)

    while heap.num_items > 1:
        first_node = heap.del_min()
        second_node = heap.del_min()
        parent_freq = first_node.freq + second_node.freq

        if first_node.char < second_node.char:
            parent_char = first_node.char
        else:
            parent_char = second_node.char

        parent_node = HuffmanNode(parent_freq, parent_char)
        parent_node.left = first_node
        parent_node.right = second_node
        heap.insert(parent_node)
    return heap.arr[0]

def create_code(root_node):
    """returns a Python list of 256 strings representing the code
    Return an array of size 256 whose idex corresponds to ascii code of a letter.
    """
    huffman_code = [None] * 256
    create_code_helper(root_node, "", huffman_code)
    return huffman_code

def create_code_helper(root_node, code, huffman_code):
    """ helper for creating the huffman code
    Attributes:
        root_node(HuffmanNode):the root node of the tree
        code(list): the current code of the tree past in
        huffman_code(list): the ending code for the tree
    Returns:
        huffman_code(list):the ending code for the tree
    """
    if root_node is None:
        return None
    if root_node.left is None and root_node.right is None:
        huffman_code[ord(root_node.char)] = code
    else:
        create_code_helper(root_node.left, code + "0", huffman_code)
        create_code_helper(root_node.right, code + "1", huffman_code)


def huffman_encode(in_file, out_file=None):
    """encodes in_file and writes the it to out_file
    This function calls cnt_freq, create_huff_tree, and create_code functions.
    """
    tree = create_huff_tree(cnt_freq(in_file))
    code_list = create_code(tree)
    fin = open(in_file, "r")
    lines = fin.readlines()
    fout = open(out_file, "w")
    for line in lines:
        for char in line:
            fout.write(code_list[ord(char)])
    fin.close()
    fout.close()

def huffman_decode(list_of_freqs, encoded_file, decode_file):
    """decode encoded_file and write the decoded text to decode_file.
    This function calls create_huff_tree function.
    It is recommended to write a helper function which traverse the tree and
    find a character mapped to a code or None if the code does not map to any character.
    """
    fin = open(encoded_file, "r")
    lines = fin.readlines()
    tree = create_huff_tree(list_of_freqs)
    next_node = tree
    fout = open(decode_file, "w")
    for line in lines:
        for code in line:
            if next_node.left is None and next_node.right is None:
                fout.write(next_node.char)
                next_node = tree
            if code == "0":
                next_node = next_node.left
            elif code == "1":
                next_node = next_node.right
    fin.close()
    
    fout.close()

def tree_preord(hufftree):
    """ produce tree description given in a preorder traversal of huffman tree
    Attributes:
        hufftree:  HuffmanNode
    Returns:
        string of 0 and 1 and -<int>- which is the ord of the charactor
    """
    if not hufftree:
        return ''
    
    if hufftree.left == None and hufftree.right == None:
        # this is a leave node,
        return '1-{}-'.format( ord(hufftree.char) )
    
    return '0' + tree_preord(hufftree.left) + tree_preord(hufftree.right)


def binalize(serialized, omit_dash=False):
    """ convert each character from the string into bytes
    Attributes:
        serialized: string returned from tree_preord
    Returns:
        string of binary which represent the binary value of each character in the serialized
    """
    result = b''
    while serialized:
        v = int(serialized[0],10)
        serialized = serialized[1:]
        if v == 1:
            result += int(1).to_bytes(1,byteorder='big')
            if serialized[0] != '-': raise SyntaxError
            if not omit_dash:
                resut += int(ord('-')).to_bytes(1,byteorder='big')
            x,serialized = serialized[1:].split('-',1)
  
            result += int(x,10).to_bytes(1,byteorder='big')
            if not omit_dash:
                result += int(ord('-')).to_bytes(1,byteorder='big')
        else:
            result += int(0).to_bytes(1,byteorder='big')

    result += int(255).to_bytes(1,byteorder='big')
    return result

def to_byte_list(char_list):

    # append 0 until we have multiple of 8
    while (len(char_list) % 8):
        char_list += '0'

    result = b''
    # now split into bytes which is every 8 characters
    for i in range(0,len(char_list),8):
        result += int(char_list[i:i+8],2).to_bytes(1,byteorder='big')
    return result

def right_zfill(chars, size):
    format_str = '{:<0{}}'.format( size )
    return format_str.format(chars)

def huffman_encode_bin(in_file, out_file):
    """encodes in_file and 
    """

    freq_list = cnt_freq(in_file)
    # now add the EOT to the freq list
    freq_list[3] += 1
    #print ("freq", freq_list)
    tree = create_huff_tree(freq_list)
    #print ('\ntree', tree)

    preordstr = tree_preord(tree)
    #print ("preordstr", preordstr)

    header = binalize(preordstr, omit_dash=True)
    #print ("bstr", header)
    
    #now write out the encoded string
    code_list = create_code(tree)
    #print ("code_list", code_list)
    fin = open(in_file, "r")
    lines = fin.readlines()
    fin.close()

    body = ''
    for line in lines:
        for char in line:
            body += code_list[ord(char)]
    # now append the EOT at end of the list
    body += code_list[3]
    #print ("body", body)
    encoded_body = to_byte_list(body)
    #print (encoded_body, "\n", [ int(x) for x in encoded_body ])
   
    fout = open(out_file, 'wb')
    fout.write( header )
    fout.write( encoded_body )
    fout.close()

def restore_tree(preordstr, tree=None):
    """ update the tree with the data, return the next char not processed.
    Attribute: This is not recursive, it will process preordstr until it is all consummed.
    Returns: the restored huffman tree
    """

    nodeList = []

    while preordstr:
        #print ("process", len(nodeList), nodeList, "\n", preordstr )
        if preordstr[0] == '1':
            x, preordstr = preordstr[2:].split('-',1)
            node = HuffmanNode(1, chr(int(x)))
            if not tree:
                return node
            if tree.left == None:
                tree.left = node
            else:
                tree.right = node
                # we have completed both legs, we need to move up the stack now
                while nodeList:
                    tree = nodeList.pop()
                    if not tree.right:
                        break
            #print ("add leave", tree)
    
        else:
            preordstr = preordstr[1:]
            node = HuffmanNode(0, ' ')
            if tree:
                if not tree.left:
                    tree.left = node
                else:
                    tree.right = node
                nodeList.append(tree)
            tree = node
            #print ("add node", tree, nodeList)

    if nodeList:
        return nodeList[0]
    else:
        return tree
 


def convert_bin(num, b):
    return '{0:08b}'.format(num)

def get_header_encoded(in_file):
    """ read the in_file and return the header and the body """
    header = []
    fin = open(in_file, 'rb')
    header = []
    while True:
        byte = fin.read(1)
        if not byte:
            raise SyntaxError("missing header")
        int_char = int.from_bytes(byte, byteorder='big')
        if int_char == 255:
            break
        header.append( int_char )

    # now look for the body
    body = []
    while True:
        byte = fin.read(1)
        if not byte:
            break
        int_char = int.from_bytes(byte, byteorder='big')
        body.append( int_char )
    fin.close()
    return header, body


def huffman_decode_bin(in_file, out_file):
    header, body = get_header_encoded(in_file)
    #print ("\nheader", header)
    #print ("body", body)

    # take the header and convert to preordstr string with '-'
    preordstr = ''
    while header:
        c = header[0]
        header = header[1:]
        if c == 0:
            preordstr += '0'
        elif c == 1:
            preordstr += '1-{}-'.format(header[0])
            header = header[1:]
    #print ("preordstr", preordstr)

    tree = restore_tree(preordstr)
    #print ("tree", tree)

    code_list = create_code(tree)
    #print ("code_list", code_list)
    
    next_node = tree
    fout = open(out_file, "w")

    # now convert the body to binary bits
    encoded_str = ''
    for c in body:
        encoded_str += convert_bin(c, 8)
    #print ("encoded_str", encoded_str)
    for code in encoded_str:

        if next_node is None:
            raise Exception("undecoded code", code, code_list)

        if next_node.left is None and next_node.right is None:
            if next_node.char == chr(3):
                # this is EOT, we get out
                break
            fout.write(next_node.char)
            next_node = tree
        if code == "0":
            next_node = next_node.left
        elif code == "1":
            next_node = next_node.right
    fout.close()


        
        

