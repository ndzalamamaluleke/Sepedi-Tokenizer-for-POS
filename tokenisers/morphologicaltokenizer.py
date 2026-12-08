from collections import defaultdict

from utils.normalise import normalize

class Morphological_Tokenizer:
    def __init__(self):
        #common sepedi prefixes morphemes
        self.prefixes = [
            #noun class prefixes and concords
            "mo", "mm", "ngw", "ba", "bo", "bj", "me", "le", "ma", "se", "di", "n", "m", "go", "fa",
            #subject concords
            "ke", "o", "a", "re", "le", "ba", "e", "se", "di", "bo", "go",
            #object concords
            "n", "go", "mo", "re", "le", "ba", "o", "e", "se", "di", "bo",
            #tense, aspect and negative markers
            "a", "sa", "ka", "tla", "tlo", "se", "ga", "go",
            #demonstratives and special spellings
            "še","w", "w", "y", "tš", "ts"]

        #self.concords = { "ba",  "di"}
        #self.object_concords = {"ng", "re", "ra", "ka", "go", "le", "mo", "ba", "e", "a", "se", "di", "o", "bo"}

        #self.tense_markers = {"a", "tla", "tlo", "yo", "ke", "ka", "sa"}

        #common sepedi suffixes
        self.suffixes = [
            #finals/terminals
            "a", "e", "ê", "i",
            "ile", "ilê", "itše", "itšê", "tše", "tšê", "ele", "elê", "ng",
            #verb extensions
            "el", "etš", "ed", "êl", "êtš", "êd", "ets"         #applied
            "iš", "is", "y", "tšh",                             #causative
            "an", "any",                                        #reciprocal
            "w", "iw", "ew",                                    #passive
            "eg", "êg", "al", "agal", "agets", "agêtš",         #neuter/stative
            "ol", "oll", "olol", "ots", "otš", "od",            #reversive transitive
            "og", "olog", "os",                                 #reversive intransitive
            "ar", "am",                                         #contactive/positional
            #diminutives
            "ana", "ane", "nyana", "nyane",
            #augmentative/feminine
            "gadi",
            #other
            "ago", "il"
        ]
        self.terminals = ["o",  "ere", "ele", "mne", "nne"]
        self.extensions = ["eng", "ang", "ong", "ohle", "atsan", "ing", "nyeng", "sana", "eg",
                           "itsa", "etsa", "anwa",
                           "anwe", "egile", "ela", "elwa", "elana", "elane", "elanwa",
                           "elanwe", "itša"]

    def _split_into_morphemes(self, word: str):

        #guard clause
        if not word or len(word) <= 2:
            return [word]

        tokens = []

        remaining = word

        for terminal in self.terminals:
            if remaining.endswith(terminal) and len(remaining) > len(terminal) + 2:
                extracted_terminal = terminal
                remaining = remaining[:-len(terminal)]
                break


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
        #extract extenstion
        for suffix in sorted(self.extensions, key=len, reverse=True):
            if remaining.endswith(suffix) and len(remaining) > len(suffix) + 2:
                extracted_suffix = suffix
                remaining = remaining[:-len(suffix)]
                #print(remaining)
                break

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
