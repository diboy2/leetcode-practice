import collections

class TrieNode:
    def __init__(self):
        self.isWord = False
        self.neighbors = collections.defaultdict(TrieNode)

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str):
        curr = self.root
        for letter in word:
            curr = curr.neighbors[letter]
        curr.isWord = True

    def search(self, word: str):
        curr = self.root
        for letter in word:
            if letter not in curr.neighbors:
                return False
            curr = curr.neighbors[letter]
        return curr.isWord

if __name__ == "__main__":
    trie = Trie()
    trie.insert("apple")
    trie.insert("app")
    trie.insert("bat")

    tests = [
        ("apple", True),
        ("app", True),
        ("bat", True),
        ("ap", False),
        ("ball", False),
        ("apple pie", False),
    ]
    for word, expected in tests:
        result = trie.search(word)
        status = "PASS" if result == expected else "FAIL"
        print(f"  {status}: search('{word}') = {result}, expected {expected}")
