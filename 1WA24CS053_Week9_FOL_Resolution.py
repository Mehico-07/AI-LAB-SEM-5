def is_variable(x):
    if not isinstance(x, str):
        return False
    base = x.split('_')[0]
    return len(base) == 1 and base.islower()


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


def standardize_clause(clause, counter):
    mapping = {}

    def rename(term):
        if is_variable(term):
            if term not in mapping:
                mapping[term] = f"{term}_{counter}"
            return mapping[term]
        if isinstance(term, tuple):
            return (term[0],) + tuple(rename(arg) for arg in term[1:])
        return term

    return [rename(lit) for lit in clause]


def are_complementary(lit1, lit2):
    p1, p2 = lit1[0], lit2[0]
    if len(lit1) != len(lit2):
        return None
    if (p1.startswith('~') and not p2.startswith('~') and p1[1:] == p2) or (
        p2.startswith('~') and not p1.startswith('~') and p2[1:] == p1
    ):
        subst = {}
        for a, b in zip(lit1[1:], lit2[1:]):
            subst = unify(a, b, subst)
            if subst is None:
                return None
        return subst
    return None


def resolve(ci, cj):
    resolvents = []
    for i, l1 in enumerate(ci):
        for j, l2 in enumerate(cj):
            subst = are_complementary(l1, l2)
            if subst is not None:
                new_lits = []
                for idx, lit in enumerate(ci):
                    if idx != i:
                        s_lit = apply_subst(subst, lit)
                        if s_lit not in new_lits:
                            new_lits.append(s_lit)
                for idx, lit in enumerate(cj):
                    if idx != j:
                        s_lit = apply_subst(subst, lit)
                        if s_lit not in new_lits:
                            new_lits.append(s_lit)
                resolvents.append(new_lits)
    return resolvents


def canonical(clause):
    mapping = {}
    res = []
    for lit in clause:
        new_args = []
        for arg in lit[1:]:
            if is_variable(arg):
                if arg not in mapping:
                    mapping[arg] = f"v{len(mapping)}"
                new_args.append(mapping[arg])
            else:
                new_args.append(arg)
        res.append((lit[0],) + tuple(new_args))
    return tuple(sorted(res))


def format_clause(clause):
    if not clause:
        return "{}"
    parts = [f"{lit[0]}({', '.join(lit[1:])})" for lit in clause]
    return " v ".join(parts)


def fol_resolution(kb_clauses):
    clauses = [list(c) for c in kb_clauses]
    seen = {canonical(c) for c in clauses}
    counter = 0
    while True:
        new_clauses = []
        n = len(clauses)
        for i in range(n):
            for j in range(i + 1, n):
                counter += 1
                ci = clauses[i]
                cj = standardize_clause(clauses[j], counter)
                resolvents = resolve(ci, cj)
                for res in resolvents:
                    if not res:
                        print("Resolved:", format_clause(ci), "AND", format_clause(cj))
                        print("Derived: {} (Empty Clause)")
                        return True
                    canon = canonical(res)
                    if canon not in seen:
                        seen.add(canon)
                        new_clauses.append(res)
                        print("Derived:", format_clause(res))
        if not new_clauses:
            return False
        clauses.extend(new_clauses)


kb_clauses = [
    [('~food', 'x'), ('likes', 'John', 'x')],
    [('food', 'Apple')],
    [('food', 'vegetables')],
    [('~eats', 'y', 'z'), ('killed', 'y'), ('food', 'z')],
    [('eats', 'Anil', 'Peanuts')],
    [('alive', 'Anil')],
    [('~eats', 'Anil', 'w'), ('eats', 'Harry', 'w')],
    [('killed', 'g'), ('alive', 'g')],
    [('~alive', 'k'), ('~killed', 'k')],
    [('~likes', 'John', 'Peanuts')]
]

print("CNF Clauses:")
for idx, c in enumerate(kb_clauses, 1):
    print(f"{idx}. {format_clause(c)}")

print("\nResolution Steps:")
proved = fol_resolution(kb_clauses)
print("\nConclusion 'likes(John, Peanuts)' Proved:", proved)
