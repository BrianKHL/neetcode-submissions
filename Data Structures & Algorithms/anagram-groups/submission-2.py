class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # first sort each characters into single character
        # group it with all the same chars only
        #Hash map -> key(each character set): value (corresponding)

        # 1. Create Hash Map
        groups = {}

        # 2. Loop through each word
        for word in strs:
        # 3. Create sorted key
        	key = "".join(sorted(word))
        	
        	if key not in groups:
        		groups[key] = [word]
        	else:
        		groups[key].append(word)
        	
        return list(groups.values())
                

