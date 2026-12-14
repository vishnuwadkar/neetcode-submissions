class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        myLst = []
        for num in nums:
            if num in myLst:
                return True
            else:
                myLst.append(num)
        return False
                



        