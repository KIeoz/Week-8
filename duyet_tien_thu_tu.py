class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# Tạo cây mẫu
root = Node("A")
root.left = Node("B")
root.right = Node("C")
root.left.left = Node("D")
root.left.right = Node("E")

# Duyệt hậu thứ tự (Postorder)
def postorder(node):
    if node:
        postorder(node.left)   # Trái
        postorder(node.right)  # Phải
        print(node.data, end=" ")  # Gốc

print("Kết quả duyệt hậu thứ tự (Trái → Phải → Gốc):")
postorder(root)
