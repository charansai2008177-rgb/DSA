
import re

class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:

        paragraph = paragraph.lower()
        banned_set = set(banned)

        elements = re.findall(r"[a-z]+", paragraph)

        hm = {}

        for ele in elements:
            if ele not in banned_set:
                if ele in hm:
                    hm[ele] += 1
                else:
                    hm[ele] = 1

        return max(hm, key=hm.get)
