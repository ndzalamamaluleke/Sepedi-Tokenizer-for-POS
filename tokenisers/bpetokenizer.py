from tokenizers import Tokenizer
from tokenizers.models import BPE
from tokenizers.trainers import BpeTrainer
from tokenizers.pre_tokenizers import Whitespace

class BPE_Tokenizer:

    def __init__(self, vocab_size=10000):
        self.vocab_size = vocab_size
        self.tokenizer = None

    def train(self, corpus, save_path="models/sepedi_bpe.json"):

        self.tokenizer = Tokenizer(BPE(unk_token="<UNK>"))
        self.tokenizer.pre_tokenizer = Whitespace()

        trainer = BpeTrainer(vocab_size=self.vocab_size, min_frequency=3, special_tokens=["<PAD", "<UNK>", "<BOS>", "<EOS>"], show_progress=True)

        self.tokenizer.train_from_iterator(corpus, trainer=trainer)
        self.tokenizer.save(save_path)

    def load(self, path):
        self.tokenizer = Tokenizer.from_file(path)

    def tokenize(self, text):
        return self.tokenizer.encode(text).tokens

    def decode(self, tokens):
        return self.tokenizer.decode(tokens)