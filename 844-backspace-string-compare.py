class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        
        def built(text: str)-> str:
            stack = []
            for ch in text:
                if ch != "#":
                    stack.append(ch)
                elif stack:
                    stack.pop()

            return "".join(stack)
    
        return built(s) == built(t)
