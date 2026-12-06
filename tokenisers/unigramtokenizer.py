from encodings.utf_16 import encode

from tokenizers import Tokenizer
from tokenizers.models import Unigram
from tokenizers.trainers import UnigramTrainer
from tokenizers.pre_tokenizers import Whitespace
class UnigramTokenizer:

    def __init__(self, vocab_size=10000):
        self.vocab_size = vocab_size
        self.tokenizer = None

    def train(self, corpus, save_path="models/sepedi_unigram.json"):

        # initialize tokenizer with unigram model
        self.tokenizer = Tokenizer(Unigram())
        self.tokenizer.pre_tokenizer = Whitespace()

        # trainer
        trainer = UnigramTrainer(vocab_size=self.vocab_size, unk_token="<UNK>", special_tokens=["<PAD>", "<UNK>", "<BOS>", "<EOS>"],
                                 show_progress=True)

        # train
        self.tokenizer.train_from_iterator(corpus, trainer=trainer)

        # save
        self.tokenizer.save(save_path)

    def load(self, path: str):
        self.tokenizer = Tokenizer.from_file(path)

    def tokenize(self, text: str):

        if self.tokenizer is None:
            raise Exception("Tokenizer not loaded")

        return self.tokenizer.encode(text).tokens

    def decode(self, token_ids: str):

        if self.tokenizer is None:
            raise Exception("Tokenizer not loaded")
        return self.tokenizer.decode(token_ids)

    def get_vocabulary_size(self):
        return self.tokenizer.get_vocab_size() if self.tokenizer is not None else 0

