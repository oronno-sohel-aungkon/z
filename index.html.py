def match_words(words):
    ctr = 0
    matched_words = []   

    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            matched_words.append(word)

    print("List of words with first and last character same:")
    print(matched_words if matched_words else "No words found")  
    return ctr


words_list = ['abc', 'cfc', 'xyz', 'aba', '1221']
count = match_words(words_list)

print("Number of words having first and last character same:", count)