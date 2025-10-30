# Định nghĩa lớp Node (nút trong cây)
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Hàm chèn phần tử vào cây (Insert)
def insert(root, data):
    if root is None:
        return Node(data)
    if data < root.data:
        root.left = insert(root.left, data)
    elif data > root.data:
        root.right = insert(root.right, data)
    return root


# Hàm tìm kiếm phần tử (Search)
def search(root, key):
    if root is None:
        return False
    if root.data == key:
        return True
    elif key < root.data:
        return search(root.left, key)
    else:
        return search(root.right, key)


# Hàm tìm giá trị nhỏ nhất trong cây con bên phải (dùng cho hàm xóa)
def minValueNode(node):
    current = node
    while current.left is not None:
        current = current.left
    return current


# Hàm xóa phần tử khỏi cây (Delete)
def deleteNode(root, key):
    # 1️⃣ Nếu cây rỗng
    if root is None:
        return root

    # 2️⃣ Tìm phần tử cần xóa
    if key < root.data:
        root.left = deleteNode(root.left, key)
    elif key > root.data:
        root.right = deleteNode(root.right, key)
    else:
        # 3️⃣ Đã tìm thấy nút cần xóa
        # Trường hợp 1: Không có con
        if root.left is None and root.right is None:
            return None
        # Trường hợp 2: Chỉ có 1 con
        elif root.left is None:
            return root.right
        elif root.right is None:
            return root.left
        # Trường hợp 3: Có 2 con
        else:
            temp = minValueNode(root.right)  # tìm giá trị nhỏ nhất bên phải
            root.data = temp.data            # thay giá trị vào nút hiện tại
            root.right = deleteNode(root.right, temp.data)  # xóa nút trùng
    return root


# Hàm duyệt trung thứ tự (Inorder)
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


# ----------------------------
# DEMO
root = None
for value in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, value)

print("Cây sau khi chèn:")
inorder(root)
print("\n")

# XÓA 1 PHẦN TỬ
print("Xóa nút 20 (lá):")
root = deleteNode(root, 20)
inorder(root)
print("\n")

print("Xóa nút 30 (có 1 con):")
root = deleteNode(root, 30)
inorder(root)
print("\n")

print("Xóa nút 50 (có 2 con):")
root = deleteNode(root, 50)
inorder(root)
print("\n")
