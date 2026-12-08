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

        #common sepedi suffixes
        self.suffixes = [
            #finals/terminals
            "a", "e", "ê", "i", "o",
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
        #self.terminals = ["ere", "mne", "nne"]
        #self.extensions = ["eng", "ang", "ong", "ohle", "atsan", "nyeng", "sana", "eg", "itsa", "etsa"
        #                   "anwe", "elwa", "elana", "elane", "elanwa","elanwe", "itša"]

        #sort by length to process the longest first
        self.prefixes = sorted(self.prefixes, key=len, reverse=True)
        self.suffixes = sorted(self.suffixes, key=len, reverse=True)

    def _split_into_morphemes(self, word: str):

        #guard clause
        if not word or len(word) <= 2:
            return [word]

        prefixes = []
        suffixes = []
        remaining = word

        # get the prefixes
        found_affix = True
        while found_affix and remaining:
            for prefix in self.prefixes:
                found_affix = False
                if remaining.startswith(prefix) and len(remaining) > len(prefix) + 2:
                    found_affix = True
                    prefixes.append(prefix)
                    remaining = remaining[len(prefix):]
                    break

        #get suffixes
        found_affix = True
        while found_affix and remaining:
            for suffix in self.suffixes:
                found_affix = False
                if remaining.endswith(suffix) and len(remaining) > len(suffix) + 2:
                    found_affix = True
                    suffixes.insert(0,suffix)
                    remaining = remaining[:-len(suffix)]
                    break





        prefixes.append(remaining)
        tokens = prefixes + suffixes

        print(f"tokens are {tokens}")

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
