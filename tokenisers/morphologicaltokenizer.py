from collections import defaultdict

from util.normalise import normalize

class Morphological_Tokenizer:
    def __init__(self):
        #common sepedi prefixes morphemes
        self.prefixes = {"mo", "re", "ke", "o", "le", "ba", "bo", "me", "le", "ma", "se",
                         "di", "ma", "go", "ga", "fa", "m", "bu", "bj", "ngw", "še", "di", "n",
                         "we", "yo", "wo", "ye", "le", "a", "tše", "tse", "bjo", "mo", "fa"}
        #self.concords = { "ba",  "di"}
        #self.object_concords = {"ng", "re", "ra", "ka", "go", "le", "mo", "ba", "e", "a", "se", "di", "o", "bo"}

        #self.tense_markers = {"a", "tla", "tlo", "yo", "ke", "ka", "sa"}

        #common sepedi suffixes
        self.suffixes = {"a", "i", "o", "e", "eng", "ang", "ong", "ohle", "ile", "atsana", "ing",
                         "nyeng", "sana", "gadi", "ana", "anani", "iwa", "isa", "iša", "itsa", "etsa",
                         "ola", "ile", "wa", "ilwe", "ane", "anwa", "anwe", "ega", "egile", "ela",
                         "etše", "elwa", "etšwe", "elana", "elane", "elanwa", "elanwe", "etša", "itša", "ago"}

    def _split_into_morphemes(self, word: str):

        #guard clause
        if not word or len(word) <= 2:
            return [word]

        tokens = []

        remaining = word

        #get the prefixes
        for prefix in sorted(self.prefixes, key=len, reverse=True):
            if remaining.startswith(prefix) and len(remaining) > len(prefix) + 2:
                if len(prefix) == 1 and remaining[1] in ["a", "e", "i", "o", "u"]:
                    continue
                else:
                    tokens.append(prefix)
                    remaining = remaining[len(prefix):]
                    #print(remaining)
                    break

        extracted_suffix = ""
        #extract suffix
        for suffix in sorted(self.suffixes, key=len, reverse=True):
            if remaining.endswith(suffix) and len(remaining) > len(suffix) + 2:
                extracted_suffix = suffix
                remaining = remaining[:-len(suffix)]
                #print(remaining)
                break

        #tense_marker = ""
        """for marker in sorted(self.tense_markers, key=len, reverse=True):
            if remaining.startswith(marker) and len(remaining) > len(marker) + 2:
                tense_marker = marker
                remaining = remaining[len(marker):]
                tokens.append(tense_marker)
                break"""

        """object_concord = ""
        for concord in sorted(self.object_concords, key=len, reverse=True):
            if remaining.startswith(concord):
                object_concord = concord
                remaining = remaining[len(concord):]
                tokens.append(object_concord)
                break"""


        #treat the remaining as a stem
        if remaining:
            tokens.append(remaining)
            #print(remaining)
        if len(extracted_suffix) > 0:
            tokens.append(extracted_suffix)

        #print(f"tokens are {tokens}")

        return tokens

    def tokenize(self, text: str):
        #preprocessing
        text = normalize(text)

        words = text.split()
        tokens = []

        for word in words:
            morphemes = self._split_into_morphemes(word)
            tokens.extend(morphemes)

        #print(tokens)

        return tokens

    def encode(self, text: str):
        return self.tokenize(text)

    def get_vocab(self, corpus):
        vocab = defaultdict(int)

        for line in corpus:
            tokens = self.tokenize(line)
            for token in tokens:
                vocab[token] += 1

        return dict(vocab)
