class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        
        return node.is_end
    
    def remove(self, word):
        self._remove(self.root, word, 0)

    def _remove(self, node, word, index):
        if index == len(word):
            if not node.is_end:
                return False

            node.is_end = False

            return len(node.children) == 0

        char = word[index]

        if char not in node.children:
            return False

        should_delete = self._remove(node.children[char],word,index + 1)

        if should_delete:
            del node.children[char]

            return (len(node.children) == 0 and not node.is_end)

        return False

    def list_words(self):
        words = []
        self._dfs(self.root, "", words)
        return words
    
    def _dfs(self, node, current_word, words):
        if node.is_end:
            words.append(current_word)

        for char in node.children:
            self._dfs(node.children[char], current_word + char, words)

    def autocomplete(self, prefix):
        node = self.root

        for char in prefix:
            if char not in node.children:
                return []
            
            node = node.children[char]

        suggestions = []
        self._dfs(node, prefix, suggestions)

        return suggestions
    
    def autocorrect(self, word):
        for i in range(len(word), 0, -1):
            prefix = word[:i]

            suggestions = self.autocomplete(prefix)

            if suggestions:
                return suggestions[0]

trie = Trie()
data = [
    "de", "a", "o", "que", "e", "do", "da", "em", "um", "para",
    "é", "com", "não", "uma", "os", "no", "se", "na", "por", "mais",
    "as", "dos", "como", "mas", "foi", "ao", "ele", "das", "tem", "à",
    "seu", "sua", "ou", "ser", "quando", "muito", "há", "nos", "já", "está",
    "eu", "também", "só", "pelo", "pela", "até", "isso", "ela", "entre", "era",
    "depois", "sem", "mesmo", "aos", "ter", "seus", "quem", "nas", "me", "esse",
    "eles", "estão", "você", "tinha", "foram", "essa", "num", "nem", "suas", "meu",
    "às", "minha", "têm", "numa", "pelos", "elas", "havia", "seja", "qual", "será",
    "nós", "tenho", "lhe", "deles", "essas", "esses", "pelas", "este", "fosse", "dele",
    "tu", "te", "vocês", "vos", "lhes", "aquela", "aquele", "aqui", "onde", "porque"
]

for word in data:
    trie.insert(word)

def search_test(word):
    has_word = trie.search(word)
    print(f"Possui a palvra '{word}'?", has_word)

#search_test('seja')
#search_test('ola')

def list_words_test():
    words = trie.list_words()
    print(words)

#list_words_test()

def autocomplete_test(prefix):
    suggestions = trie.autocomplete(prefix)
    print(f"Sugestões para '{prefix}': ", suggestions)

autocomplete_test('se')
autocomplete_test('a')

def autocorrect_test(word):
    suggestion = trie.autocorrect(word)
    print(f"Palavra: {word}")
    print(f"Sugestão: {suggestion}")

autocorrect_test("asdas")
autocorrect_test('sia')