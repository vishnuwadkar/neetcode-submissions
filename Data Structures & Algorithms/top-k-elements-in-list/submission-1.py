class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # freq = {}

        # for num in nums:
        #     if num not in freq:
        #         freq[num] = 1
        #     else:
        #         freq[num] += 1
        
        # sorted_dict = sorted(freq.items(), key = lambda x: x[1], reverse = True )

        # return [num for num, freq in sorted_dict[:k]]

        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0)+1

        #creating buckets
        bucket = [[] for _ in range(len(nums)+1)]

        for num, fr in freq.items():
            bucket[fr].append(num)

        #extracting k elements
        result = []


        for i in range(len(bucket) - 1, 0, -1):
            for num in bucket[i]:
                result.append(num)

                if len(result) == k:
                    return result