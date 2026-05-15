# print("Created a new file for git learning in tamil...")
from collections import Counter

yourName = input("Please provide your name: ").lower()
partnerName = input("Please provide your partner's name: ").lower()



def merge_remaining_names(yourName, partnerName):
    # Count letters
    count1 = Counter(yourName)
    count2 = Counter(partnerName)

    # Find common letters
    common = {}
    for ch in count1:
        if ch in count2:
            common[ch] = min(count1[ch], count2[ch])

    # Remove common letters from yourName
    temp = common.copy()
    result1 = []

    for ch in yourName:
        if temp.get(ch, 0) > 0:
            temp[ch] -= 1
        else:
            result1.append(ch)

    # Remove common letters from partnerName
    temp = common.copy()
    result2 = []

    for ch in partnerName:
        if temp.get(ch, 0) > 0:
            temp[ch] -= 1
        else:
            result2.append(ch)

    # Merge both outputs
    merged_name = "".join(result1) + "".join(result2)

    return "".join(result1), "".join(result2), merged_name




print("Merged Name:")



print('Thanks your response has been added, will be creating the app soon')

