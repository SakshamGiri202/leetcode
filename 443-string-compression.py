class Solution:
    def compress(self, chars: list[str]) -> int:

        # idx, count = 0, 0
        # n = len(chars)

        # curr_char = chars[0]

        # for i in range(n):
        #     if curr_char == chars[i]:
        #         count += 1
        #     else:
        #         chars[idx] = curr_char
        #         idx += 1

        #         if count > 1:
        #             for c in str(count):
        #                 chars[idx] = c
        #                 idx += 1

        #         curr_char = chars[i]
        #         count = 1

        # chars[idx] = curr_char
        # idx += 1

        # if count > 1:
        #     for c in str(count):
        #         chars[idx] = c
        #         idx += 1

        # return idx

        i, res = 0, 0

        while i < len(chars):
            group_length = 1

            while (i+group_length < len(chars) and chars[i+group_length] == chars[i]):
                group_length += 1

            chars[res] = chars[i]
            res +=1
            if group_length > 1:
                str_repr = str(group_length)
                chars[res:res+len(str_repr)] = list(str_repr)
                res += len(str_repr)
            i += group_length
        
        return res