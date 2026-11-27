fName = "Uzair"
lName = "Alam"
print(fName + " " + lName)

for letter in (fName + lName):
    if(letter == " "): continue
    print(letter, end= " ")
print()


def isPalindrome(strInput):
    reverseStr = strInput[::-1]
    if reverseStr == strInput:
        print("is Palindrome")
    else:
        print("is not Palindrome")


print(fName[1:])

newWord = "j" + fName[1:]
print(newWord)
print(f"age: {+20}")