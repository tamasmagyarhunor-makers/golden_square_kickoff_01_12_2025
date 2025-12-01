def count_characters(text, char):
    if text == "":
        return "Empty string, nothing to count"
    count = 0

    for chr in text:
        if chr in char:
            count += 1
    
    return count