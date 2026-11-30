class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList or beginWord == endWord:
            return 0
        res = 0
        q = deque([beginWord])
        words = set(wordList)
        while q:
            res += 1
            qLen = len(q)
            for i in range(qLen):
                word = q.popleft()
                # find all neighbors
                for i in range(len(word)):
                    for c in range(97,123):
                        if chr(c) == word[i]:
                            continue
                        candidate = word[0:i] + chr(c) + word[i+1:]
                        # add neighbor to queue and mark visited
                        if candidate in words:
                            if candidate == endWord:
                                return res + 1
                            q.append(candidate)
                            words.remove(candidate)
        return 0
                    
