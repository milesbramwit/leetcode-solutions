# Time complexity: O(total characters across all words)

class TrieNode(object):

    def __init__(self):
        self.children = {}
        self.size = 0
        self.end_values = []

    def append(self, index, word):
        curr_node = self
        for char in word:
            if char not in curr_node.children:
                curr_node.children[char] = TrieNode()
            curr_node = curr_node.children[char]
            curr_node.size += 1
        curr_node.end_values.append(index)

class Solution(object):
    def sumPrefixScores(self, words):
        """
        :type words: List[str]
        :rtype: List[int]
        """
        my_trie = TrieNode()
        n = len(words)
        ans = [0]*n

        for i, word in enumerate(words):
            my_trie.append(i, word)

        def recursive(running_total, curr_node):
            running_total += curr_node.size

            for index in curr_node.end_values:
                ans[index] = running_total

            for child in curr_node.children.values():
                recursive(running_total, child)
        
        recursive(0, my_trie)
        return ans
