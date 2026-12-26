class WordDictionary:

    def __init__(self):
        self.children = {}
        

    def addWord(self, word: str) -> None:
        curr_node_level = self.children
        for char in word:
            if char in curr_node_level:
                curr_node_level = curr_node_level[char]
            else:
                curr_node_level[char] = {}
                curr_node_level = curr_node_level[char]
        curr_node_level["#"] = 1


    def search_hashmap(self, root, word: str) -> bool:
        curr_node_level = root

        for index, char in enumerate(word):
            if char != ".":
                if char in curr_node_level:
                    curr_node_level = curr_node_level[char]
                else:
                    return False

            else:
                for key, child in curr_node_level.items():
                    if key == "#":
                        continue
                    if self.search_hashmap(child, word[index + 1:]):
                        return True
                return False

        return "#" in curr_node_level
    def search(self, word: str) -> bool:
        return self.search_hashmap(self.children,word)
        
        
        

        
        

        
        
