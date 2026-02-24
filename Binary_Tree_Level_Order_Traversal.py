#给定一个二叉树，返回其节点值的层序遍历结果。
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def level_order(root):
    if not root:
        return []
    result = []
    queue = deque([root])
    while queue:
        level_size = len(queue)
        current_level = []
        for _ in range(level_size):
            node = queue.popleft()
            current_level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(current_level)
    return result

# 测试
# 构建二叉树
root = TreeNode(3)
root.left = TreeNode(9)
root.right = TreeNode(20)
root.right.left = TreeNode(15)
root.right.right = TreeNode(7)

# 层序遍历
print(level_order(root))  # 输出 [[3], [9, 20], [15, 7]]

#输入：
#    3
#   / \
#  9  20
#    /  \
#   15   7
#输出：[[3], [9, 20], [15, 7]]