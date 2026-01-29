#Write a python function to remove a given word from a list and strip at the same time.
##solution1:
# def remove_and_split(string, word):
#     newStr = string.replace(word, "")
#     return newStr.strip()

# this = "     harsha is a good girl          "
# n = remove_and_split(this, "harsha")
# print(n)

##solution2:
def rem(l, word):
    n = []
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
    return n
l =["Harsha", "Trisha", "Isha","Sonali"]

print(rem(l, "an"))