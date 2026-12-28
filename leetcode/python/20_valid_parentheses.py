class Solution:
    def isValid(self, s: str) -> bool:
        s_len = len(s)
        if s_len < 1 or s_len > pow(10, 4):
            return False
        if s_len % 2 != 0:
            return False
        lifo_open = []
        d = {
            "{": "}",
            "(": ")",
            "[": "]"
        }
        d_open_keys = "([{"
        d_close_value = ")]}"
        balance = 0
        for i in range(s_len):
            if s[i] in d_open_keys:
                lifo_open.append(s[i])
                balance += 1
            if s[i] in d_close_value:
                if balance == 0:
                    return False
                pop_open = lifo_open.pop()
                if d[pop_open] != s[i]:
                    return False
                balance -= 1
        if balance != 0:
            return False
        return True
            
            
def main():
    print("Doing valid parenthese")
    
if __name__ == "__main__":
    main()