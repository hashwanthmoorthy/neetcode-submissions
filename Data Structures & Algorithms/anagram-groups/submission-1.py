class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams={}

        for words in strs:
            count=[0]*26
            for char in words:
                count[ord(char)-ord('a')]+=1
            key=tuple(count)

            if key not in anagrams:
                anagrams[key]=[words]
            else:
                anagrams[key].append(words)
        return list(anagrams.values())
                    
                
        