from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_dist=defaultdict(list)
        result=[]
        for n in strs:
            sorted_s=tuple(sorted(n))
            anagram_dist[sorted_s].append(n)
        for value in anagram_dist.values():
            result.append(value)
        return result 
        