def is_variable(x):
    return isinstance(x, str) and x[0].islower()


def occurs_check(var, x):
    if var == x:
        return True
    if isinstance(x, tuple):
        return any(occurs_check(var, arg) for arg in x[1:])
    return False


def apply_subst(subst, x):
    if is_variable(x):
        if x in subst:
            return apply_subst(subst, subst[x])
        return x
    if isinstance(x, tuple):
        return (x[0],) + tuple(apply_subst(subst, arg) for arg in x[1:])
    return x


def unify(x, y, subst=None):
    if subst is None:
        subst = {}
    x = apply_subst(subst, x)
    y = apply_subst(subst, y)
    if x == y:
        return subst
    if is_variable(x):
        if occurs_check(x, y):
            return None
        new_subst = subst.copy()
        new_subst[x] = y
        return new_subst
    if is_variable(y):
        if occurs_check(y, x):
            return None
        new_subst = subst.copy()
        new_subst[y] = x
        return new_subst
    if isinstance(x, tuple) and isinstance(y, tuple) and x[0] == y[0] and len(x) == len(y):
        for a, b in zip(x[1:], y[1:]):
            subst = unify(a, b, subst)
            if subst is None:
                return None
        return subst
    return None


def standardize_rule(premises, conclusion, counter):
    mapping = {}

    def rename(term):
        if is_variable(term):
            if term not in mapping:
                mapping[term] = f"{term}_{counter}"
            return mapping[term]
        if isinstance(term, tuple):
            return (term[0],) + tuple(rename(arg) for arg in term[1:])
        return term

    new_premises = [rename(p) for p in premises]
    new_conclusion = rename(conclusion)
    return new_premises, new_conclusion


def match_premises(premises, facts, subst):
    if not premises:
        return [subst]
    results = []
    first = premises[0]
    rest = premises[1:]
    for fact in facts:
        new_subst = unify(first, fact, subst)
        if new_subst is not None:
            results.extend(match_premises(rest, facts, new_subst))
    return results


def format_atom(atom):
    return f"{atom[0]}({', '.join(atom[1:])})"


def fol_fc_ask(facts, rules, query):
    counter = 0
    while True:
        new_facts = []
        for premises, conclusion in rules:
            counter += 1
            std_premises, std_conclusion = standardize_rule(premises, conclusion, counter)
            substitutions = match_premises(std_premises, facts, {})
            for theta in substitutions:
                inferred = apply_subst(theta, std_conclusion)
                if inferred not in facts and inferred not in new_facts:
                    new_facts.append(inferred)
                    print("Inferred:", format_atom(inferred))
                    ans = unify(inferred, query, {})
                    if ans is not None:
                        return True
        if not new_facts:
            return False
        facts.extend(new_facts)


facts = [
    ('American', 'Robert'),
    ('Missile', 'T1'),
    ('Owns', 'A', 'T1'),
    ('Enemy', 'A', 'America')
]

rules = [
    ([('Missile', 'x')], ('Weapon', 'x')),
    ([('Missile', 'x'), ('Owns', 'A', 'x')], ('Sells', 'Robert', 'x', 'A')),
    ([('Enemy', 'x', 'America')], ('Hostile', 'x')),
    ([('American', 'p'), ('Weapon', 'q'), ('Sells', 'p', 'q', 'r'), ('Hostile', 'r')], ('Criminal', 'p'))
]

query = ('Criminal', 'Robert')

print("Initial Facts:")
for f in facts:
    print(" ", format_atom(f))

print("\nForward Chaining Steps:")
proved = fol_fc_ask(facts, rules, query)
print("\nQuery:", format_atom(query))
print("Proved:", proved)
