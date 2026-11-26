def pl_true(sentence, model):
    if isinstance(sentence, str):
        return model[sentence]
    op = sentence[0]
    if op == 'not':
        return not pl_true(sentence[1], model)
    elif op == 'and':
        return pl_true(sentence[1], model) and pl_true(sentence[2], model)
    elif op == 'or':
        return pl_true(sentence[1], model) or pl_true(sentence[2], model)
    elif op == 'implies':
        return (not pl_true(sentence[1], model)) or pl_true(sentence[2], model)
    elif op == 'iff':
        return pl_true(sentence[1], model) == pl_true(sentence[2], model)
    return False


def tt_check_all(kb, alpha, symbols, model):
    if not symbols:
        if pl_true(kb, model):
            return pl_true(alpha, model)
        else:
            return True
    p = symbols[0]
    rest = symbols[1:]
    model_true = model.copy()
    model_true[p] = True
    model_false = model.copy()
    model_false[p] = False
    return tt_check_all(kb, alpha, rest, model_true) and tt_check_all(kb, alpha, rest, model_false)


def tt_entails(kb, alpha, symbols):
    return tt_check_all(kb, alpha, symbols, {})


def print_truth_table(kb, alpha, symbols):
    header = " | ".join(f"{s:<5}" for s in symbols) + " | KB    | Query"
    print(header)
    print("-" * len(header))
    n = len(symbols)
    for i in range(2 ** n):
        model = {}
        for j in range(n):
            model[symbols[j]] = bool((i >> (n - 1 - j)) & 1)
        kb_val = pl_true(kb, model)
        alpha_val = pl_true(alpha, model)
        row = " | ".join(f"{str(model[s]):<5}" for s in symbols)
        print(f"{row} | {str(kb_val):<5} | {str(alpha_val):<5}")


kb = ('and', ('or', 'A', 'C'), ('or', 'B', ('not', 'C')))
alpha = ('or', 'A', 'B')
symbols = ['A', 'B', 'C']

print_truth_table(kb, alpha, symbols)
print("\nDoes KB entail Query?", tt_entails(kb, alpha, symbols))
