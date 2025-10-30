class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
root = Node("A")
root.left = Node("B")
root.right = Node("C")
def duyet_hau(node):
    if node:
        duyet_hau(node.left)
        duyet_hau(node.right)
        print(node.data, end=" ")
print("Kết quả duyệt hậu thứ tự (Trái → Phải → Gốc):")
duyet_hau(root)
