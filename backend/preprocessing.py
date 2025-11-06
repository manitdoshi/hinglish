import re
import yaml
from typing import List, Tuple
from symspellpy import SymSpell, Verbosity
import os

class Preprocessor:
    def __init__(self, rules_path: str):
        with open(rules_path, 'r', encoding='utf-8') as f:
            self.rules = yaml.safe_load(f)

        self.config = self.rules.get('normalization', {})
        self.slang_map = self.rules.get('slang_map', {})
        self.hinglish_var = self.rules.get('hinglish_variants', {})
        self.sym = None

        if self.config.get('spell_correct_english', True):
            self.sym = SymSpell(max_dictionary_edit_distance=2, prefix_length=7)
            # Optional freq dict: backend/frequency_en_82k.txt (term<TAB>count)
            freq_file = os.path.join(os.path.dirname(__file__), 'frequency_en_82k.txt')
            if os.path.exists(freq_file):
                self.sym.load_dictionary(freq_file, term_index=0, count_index=1, separator='\t')

    def clean_text(self, text: str) -> str:
        text = text.replace('\u200d', '')  # zero-width joiner
        text = re.sub(r'<[^>]+>', ' ', text)  # strip HTML
        text = re.sub(r'\s+', ' ', text).strip()
        if self.config.get('lowercase', True):
            text = text.lower()
        return text

    def reduce_elongation(self, token: str, max_repeat: int) -> str:
        if max_repeat < 1:
            return token
        pattern = re.compile(r'(.)\1{' + str(max_repeat) + r',}', re.IGNORECASE)
        def repl(m):
            ch = m.group(1)
            return ch * max_repeat
        return pattern.sub(repl, token)

    def apply_slang(self, token: str):
        if token in self.slang_map:
            return self.slang_map[token], True
        return token, False

    def apply_hinglish_variants(self, token: str):
        for canonical, variants in self.hinglish_var.items():
            if token == canonical or token in variants:
                return canonical, token != canonical
        return token, False

    def symspell(self, token: str):
        if not self.sym or not token.isalpha():
            return token, False
        sugs = self.sym.lookup(token, Verbosity.TOP, max_edit_distance=2)
        if sugs:
            top = sugs[0].term
            if top != token:
                return top, True
        return token, False

    def tokenize(self, text: str) -> List[str]:
        return text.split()

    def detokenize(self, tokens: List[str]) -> str:
        return ' '.join(tokens)

    def normalize_tokens(self, tokens: List[str]):
        applied = []
        out = []
        max_rep = int(self.config.get('max_repeat', 2))

        for tok in tokens:
            # elongation
            red = self.reduce_elongation(tok, max_rep)
            if red != tok:
                tok = red; applied.append('elongation_trim')

            # slang
            tok2, ch1 = self.apply_slang(tok)
            if ch1: tok = tok2; applied.append('slang_map')

            # variants
            tok3, ch2 = self.apply_hinglish_variants(tok)
            if ch2: tok = tok3; applied.append('hinglish_variants')

            # symspell
            tok4, ch3 = self.symspell(tok)
            if ch3: tok = tok4; applied.append('symspell')

            out.append(tok)

        return out, applied

    def normalize(self, text: str):
        cleaned = self.clean_text(text)
        toks = self.tokenize(cleaned)
        out, applied = self.normalize_tokens(toks)
        return self.detokenize(out), toks, out, applied