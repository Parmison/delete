class Tree ():
    def __init__(self,data):
        self.data = data
        self.leftNode = None
        self.rightNode = None

def inorder(Root):
    if Root != None:
        if Root.leftNode != None:
            inorder(Root.leftNode)
        print(Root.data)
        if Root.rightNode !=None:
            inorder(Root.rightNode)

def insert(Root, n):
    if Root == None:
        return Tree(n)
    if Root.data > n:
        Root.leftNode = insert(Root.leftNode, n)
    else:
        Root.rightNode = insert(Root.rightNode, n)
    return Root

def inorderS(Root):
    current = Root
    while current.leftNode is not None:
        current = current.leftNode
    return current

def delete(Root, d):
    if Root == None:
        return Tree(d)
    if Root.data > d:
        Root.leftNode = delete(Root.leftNode, d)
    elif Root.data < d:
        Root.rightNode = delete(Root.rightNode, d)
    else:
        #Root has only 1 child 
        if Root.leftNode is None:
            temp = Root.rightNode
            Root = None
            return temp
        #Root hass only 1 child
        elif Root.rightNode is None:
            temp = Root.leftNode
            Root = None
            return temp
        #Root has 2 child
        else:
            temp = inorderS(Root)
            print("Hello", temp.data)
            t = Root.data
            Root.data = temp.data
            temp.data = t
            Root.rightNode = delete(Root.rightNode, temp.data)
    return Root

imp = int(input("hello, how many elements do you want?"))
Root = None

for i in range(imp):
    value = int(input("enter the elememt value-"))
    Root = insert(Root, value)

inorder(Root)

imp2 = int(input("wich value would you like to delete?"))
Root = delete(Root, imp2)
print(inorder(Root))