# 6. First Order Logic

# All humans are mortal

import re
class LogicalEngine:
    def __init__(self):
        self.rules = {
            "universal": ["all", "every", "each", "anyone", "anything", "everything"],
            "existential": ["some", "a", "an", "at least one", "something"],
            "negative": ["no", "none", "nobody"]
        }
        self.proverbs = {
            "all that glitters is not gold": "∃x (Glitters(x) ∧ ¬Gold(x))",
            "something that glitters is gold": "∃x (Glitters(x) ∧ Gold(x))",
            "alls well that ends well": "∀x (EndsWell(x) → Well(x))"
        }
    def clean_word(self, word):
        word = word.lower().strip().replace(".", "").replace(",", "")
        if word.endswith('ies'):
            return word[:-3].capitalize() + "y"
        if word.endswith('s') and len(word) > 3:
            return word[:-1].capitalize()
        return word.capitalize()
    def parse_clause(self, tokens, carried_subject=None):
        if not tokens: return ""
        has_negation = any(w in ["not", "never", "isnt"] for w in tokens)
        clean_tokens = [w for w in tokens if w not in ["are", "have", "is", "a", "an", "still", "that"]]
        if not clean_tokens: return ""
        first = clean_tokens[0].lower()
        if first in self.rules["universal"]:
            if "in" in clean_tokens:
                in_idx = clean_tokens.index("in")
                subj = self.clean_word(clean_tokens[1])
                loc = self.clean_word(clean_tokens[in_idx + 1])
                pred = self.clean_word(clean_tokens[-1])
                return f"∀x (({subj}(x) ∧ In(x, {loc})) → {pred}(x))"
            subj = self.clean_word(clean_tokens[1])
            pred = self.clean_word(clean_tokens[-1])
            return f"∀x ({subj}(x) → {pred}(x))"
        elif first in self.rules["existential"]:
            if first == "something":
                p1 = self.clean_word(clean_tokens[1])
                p2 = self.clean_word(clean_tokens[-1])
                return f"∃x ({p1}(x) ∧ {p2}(x))"
            subj = self.clean_word(clean_tokens[1])
            verb = self.clean_word(clean_tokens[2])
            return f"∃x ({subj}(x) ∧ {verb}(x))"
        else:
            subject = self.clean_word(clean_tokens[0]) if len(clean_tokens) > 1 else carried_subject
            verb_idx = 1 if len(clean_tokens) > 1 else 0
            predicate = self.clean_word(clean_tokens[verb_idx])
            neg = "¬" if has_negation else ""
            if len(clean_tokens) > 2 and clean_tokens[0].lower() != "not":
                obj = self.clean_word(clean_tokens[-1])
                return f"{neg}{predicate}({subject}, {obj})"
            return f"{neg}{predicate}({subject})"
    def process(self, text):
        raw_text = text.lower().replace(",", "").replace("'", "").strip()
        if raw_text in self.proverbs:
            return f"{self.proverbs[raw_text]} [Proverb Mode]"
        if "anyone" in raw_text and "anything" in raw_text:
            neg = "¬" if "not" in raw_text else ""
            return f"∀x ∀y ((Eats(x, y) ∧ {neg}Killed(x)) → Food(y))"
        if " and " in raw_text:
            parts = raw_text.split(" and ")
            tokens_first = parts[0].split()
            subject_to_carry = self.clean_word(tokens_first[0])
            res1 = self.parse_clause(tokens_first)
            res2 = self.parse_clause(parts[1].split(), carried_subject=subject_to_carry)
            return f"{res1} ∧ {res2}"
        return self.parse_clause(text.split())
def main():
    engine = LogicalEngine()
    print("="*65)
    print("2026 PREDICATE LOGIC TERMINAL: FULL EDITION")
    print("Handles: Quantifiers, Names, Locations, and Multi-part Sentences")
    print("Type 'exit' to quit.")
    print("="*65)
    while True:
        user_input = input("\n[Input Sentence]: ")
        if user_input.lower() in ['exit', 'quit']:
            print("Engine deactivated.")
            break
        print(f"[Logical Form ]: {engine.process(user_input)}")
if __name__ == "__main__":
    main()
