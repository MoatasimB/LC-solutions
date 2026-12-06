# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findDistance(self, root: TreeNode | None, p: int, q: int) -> int:
        
        #find LCA

        #dist from LCA to each node
        lca_node = None
        def LCA(node, p, q):
            nonlocal lca_node
            if not node:
                return False

            left = LCA(node.left, p, q)
            right = LCA(node.right, p, q)
            curr = (node.val == p) or (node.val == q)

            if curr:
                if left or right or p == q:
                    lca_node = node
                
            else:
                if left and right:
                    lca_node = node
            
            return curr or left or right
        
        LCA(root, p, q)
        print(lca_node.val)

        def dist(node, v):
            if not node:
                return float("inf")
            if node.val == v:
                return 0
            left = dist(node.left, v)
            right = dist(node.right, v)

            return min(left, right) +  1

        return dist(lca_node, p) + dist(lca_node, q)
