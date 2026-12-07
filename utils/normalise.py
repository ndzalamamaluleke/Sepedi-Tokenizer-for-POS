def normalize( text: str):
    #function for cleaning text
    #guard clause
    if not text:
        return text

    #common punctuations
    punctuations = "!`(){}[];:'\"\\/,.<>?-"

    # remove punctuations and replace with spaces
    for char in punctuations:
        text = text.replace(char, " ")

    #print(f"Here is the sentence: {text}")

    #special character
    text = text.replace('Š', 'š')
    #convert text to lower case
    text = text.lower()

    #print(f"Here is the sentence: {text}")

    #common punctuations
    punctuations = "!`(){}[];:'\"\\/,.<>?-"

    #remove punctuations and replace with spaces
    for char in punctuations:
        text = text.replace(char, " ")

    #replace multiple spaces with single spaces
    text = " ".join(text.split())

    #remove white space from the ends
    text = text.strip()

    return text