class Solution:
    def decryptMessage(self, s: str) -> str:
        tokens = s.split(" ")
        decrypted_words = []

        for token in tokens:
            word, key_str = token.split("#")
            key = int(key_str) % 26

            decrypted_chars = []
            for ch in word:
                shifted = (ord(ch)- ord('a') - key) % 26
                decrypted_chars.append(chr(shifted + ord('a')))

            decrypted_words.append("".join(decrypted_chars))

        return " ".join(decrypted_words)