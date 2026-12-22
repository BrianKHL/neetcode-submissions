class Solution:
    def firstUniqChar(self, s: str) -> int:
        checked = {}

        for char in s:
            if char in checked:
                checked[char] += 1
            else:
                checked[char] = 1

        for index, char in enumerate(s):
            if checked[char] == 1:
                return index

        return -1
        