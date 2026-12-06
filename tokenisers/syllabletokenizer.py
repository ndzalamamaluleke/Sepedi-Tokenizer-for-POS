from util.normalise import normalize
from collections import defaultdict

class Syllable_Tokenizer:
    """
    Syllable Tokenizer tokenizes text by syllable
    """

    def __init__(self):
        self.vocab = {}

        #vowels to help us get the end of a syllable
        self.vowels = set(["a", "e", "i", "o", "u"])

        #sepedi has graphemes
        self.beg_bigraph = set(["bj", "ch", "hl", "kh", "nc", "nk", "ny", "ph", "qh", "sh", "th", "tj", "tl", "ts"])
        self.beg_trigraph = set(["nch", "tlh", "tsh", "tšh"])
        self.end_bigraph = set(["ng"])

    def is_vowel(self, char):
        return char in self.vowels

    def split_into_syllables(self, text):
        """
        Splits text into syllables
        :param text: the text that will be split into syllables
        :return: a list of syllables
        """

        #print(f"Here is the sentence: {text}")

        if not text:
            return []


        #list to store syllables
        syllables = []

        #keep track of where on the word we are
        i = 0

        while i < len(text):
            syllable = ""

            #check for sepedi graphemes
            if i+1 < len(text) and text[i:i+3] in self.beg_trigraph:
                syllable += text[i:i+3]
                i += 3
                #print(f"Here is the syllable: {syllable}")
            elif i+1 < len(text) and text[i:i+2] in self.beg_bigraph:
                syllable += text[i:i+2]
                i += 2
                #print(f"Here is the syllable: {syllable}")
            else:
                syllable += text[i]
                i += 1
                #print(f"Here is the syllable: {syllable}")

            #check for vowels
            if i < len(text) and text[i] in self.vowels:
                syllable += text[i]
                i += 1
                #print(f"Here is the syllable: {syllable}")

            #check for ending grapheme
            if i < len(text) and text[i:i+2] in self.end_bigraph:
                syllable += text[i:i+2]
                i += 2
                #print(f"Here is the syllable: {syllable}")

            #append syllable
            syllables.append(syllable)

        return syllables

    def tokenize(self, line:str):
        """
        tokenizes the text into syllables
        :param text: the line or sentence to be tokenized
        :return: a list of tokens
        """

        #print(f"Here is the sentence: {line}")

        #text preprocessing
        text = normalize(text=line)

        #print(f"Here is the sentence: {text}")

        #list for storing tokens
        tokens = []

        words = text.split()

        for word in words:
            syllables = self.split_into_syllables(word)
            tokens.extend(syllables)

        return tokens

    def encode(self, text):
        """
        Alias for syllable_tokenizer
        :param text: text to be encoded
        :return: list of tokens
        """
        return self.tokenize(text)

    def get_vocab(self, corpus):
        vocab = defaultdict(int)
        for text in corpus:
            syllables = self.tokenize(text)
            for syllable in syllables:
                vocab[syllable] += 1
        return dict(vocab)

