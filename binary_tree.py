from typing import Generic, TypeVar, Optional, Iterator

T = TypeVar("T")

class Node(Generic[T]):
    def __init__(self, data: T):
        self.data: T = data
        self.left: Optional['Node[T]'] = None
        self.right: Optional['Node[T]'] = None

class BinaryTree(Generic[T]):
    def __init__(self):
        self.root: Optional[Node[T]] = None

    def insert(self, value: T):
        """Додавання нового вузла"""
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, node: Node[T], value: T):
        if value < node.data:
            if node.left is None:
                node.left = Node(value)
            else:
                self._insert_recursive(node.left, value)
        else:
            if node.right is None:
                node.right = Node(value)
            else:
                self._insert_recursive(node.right, value)

    # === Ітератор для обходу дерева (inorder traversal) ===
    def __iter__(self) -> Iterator[T]:
        yield from self._inorder(self.root)

    def _inorder(self, node: Optional[Node[T]]):
        if node is not None:
            yield from self._inorder(node.left)
            yield node.data
            yield from self._inorder(node.right)
