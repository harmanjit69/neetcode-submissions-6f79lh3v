from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        groups = defaultdict(list)
        for i in nums:
            key = i
            groups[key].append(i)

        top_n_keys = sorted(groups, key=lambda n: len(groups[n]), reverse=True)[:k]

        return top_n_keys