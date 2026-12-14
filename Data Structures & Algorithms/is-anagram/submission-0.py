class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cha1 = []
        cha2 = []
        for letter in s:
            cha1.append(letter)
        for letter in t:
            cha2.append(letter)
        if sorted(cha1) == sorted(cha2):
            return True
        else:
            return False



        