# Kuvame sõne iga tähe eraldi real.

text = "hello"

# for i in text:
#     print(i)

# Kuvame sõne tähed tagurpidi.
length = len(text)
print(length)

for letter in range(len(text) - 1, -1, -1):
    print(text[letter])
