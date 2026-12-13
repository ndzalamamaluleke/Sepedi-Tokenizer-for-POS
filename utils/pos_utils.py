from pathlib import Path
from typing import List, Tuple, Dict, Optional
import random

def load_single_file(path):
    sentences = []
    current = []

    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                if current:
                    #apprend sentence at the end of the line
                    sentences.append(current)
                    current = []
                continue

            if "\t" in line:
                #seperate by tab space
                #WORD   POS_TAG
                parts = line.split("\t")
            else:
                parts = line.split()

            if len(parts) >= 2:
                word, pos = parts[0], parts[-1]
                current.append((word, pos))

    #append the last sentence
    if current:
        sentences.append(current)

    return sentences

def load_all(path, pattern = "*.txt", keep_topic = False):

    path = Path(path)
    all_sentences = []

    files = sorted(path.glob(pattern))
    if not files:
        raise FileNotFoundError(f"Directory {path} does not contain any files")

    print(f"Found {len(files)} POS files:")

    for f in files:
        print(f"  - {f.name}")

    for file_path in files:
        topic = file_path.stem  # e.g. "news"
        sents = load_single_file(file_path)

        for sent in sents:
            item = {
                "tokens": sent,
                "source": file_path.name
            }
            if keep_topic:
                item["topic"] = topic
            all_sentences.append(item)

    print(f"Total sentences loaded: {len(all_sentences)}")

    return all_sentences

def split_data(data, train_ratio = 0.85, seed = 42, split_by_topic = False):
    random.seed(seed)

    if not split_by_topic:
        random.shuffle(data)
        split_idx = int(len(data) * train_ratio)
        return data[:split_idx], data[split_idx:]

    from collections import defaultdict
    by_topic = defaultdict(list)
    for item in data:
        by_topic[item.get("topic", "unknown")].append(item)

    train, test = [], []
    for topic, items in by_topic.items():
        random.shuffle(items)
        split_idx = int(len(items) * train_ratio)
        train.extend(items[:split_idx])
        test.extend(items[split_idx:])

    random.shuffle(train)
    random.shuffle(test)
    
    return train, test