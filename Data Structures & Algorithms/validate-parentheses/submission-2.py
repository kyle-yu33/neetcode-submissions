class Solution:
    def isValid(self, s: str) -> bool:
        st=[]
        mp={"[":"]","{":"}","(":")"}
        for n in s:
            if n in mp:
                st.append(n)
            else:
                if not st or mp[st.pop()]!=n:
                    return False
        return not st