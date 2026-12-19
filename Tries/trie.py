class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()
        self.size = 0

    # 1. Find a node (helper method)
    def _find_node(self, prefix):
        node = self.root

        for char in prefix:
            if char not in node.children:
                return None

            node = node.children[char]

        return node

    # 2. Insert a word
    def insert(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        if node.is_end:
            return False

        node.is_end = True
        self.size += 1

        return True

    # 3. Search for an exact word
    def search(self, word):
        node = self._find_node(word)

        return node is not None and node.is_end

    # 4. Search for a prefix
    def startsWith(self, prefix):
        return self._find_node(prefix) is not None

    # 5. Delete a word
    def delete(self, word):
        node = self.root
        path = []

        for char in word:
            if char not in node.children:
                return False

            path.append((node, char))
            node = node.children[char]

        if not node.is_end:
            return False

        node.is_end = False
        self.size -= 1

        for parent, char in reversed(path):
            child = parent.children[char]

            if child.children or child.is_end:
                break

            del parent.children[char]

        return True

    # 6. Autocomplete
    def autocomplete(self, prefix):
        node = self._find_node(prefix)

        if node is None:
            return []

        results = []
        path = list(prefix)

        def dfs(current_node):
            if current_node.is_end:
                results.append("".join(path))

            for char, child in current_node.children.items():
                path.append(char)
                dfs(child)
                path.pop()

        dfs(node)

        return results

    # 7. Count stored words
    def countWords(self):
        return self.size

    # 8. Wildcard search
    def searchWildcard(self, pattern):

        def dfs(node, i):
            if i == len(pattern):
                return node.is_end

            char = pattern[i]

            if char == ".":
                return any(
                    dfs(child, i + 1)
                    for child in node.children.values()
                )

            if char not in node.children:
                return False

            return dfs(node.children[char], i + 1)

        return dfs(self.root, 0)
