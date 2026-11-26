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


def compose_subst(subst, s):
    new_subst = {}
    for k, v in subst.items():
        new_subst[k] = apply_subst(s, v)
    for k, v in s.items():
        new_subst[k] = v
    return new_subst


def unify(x, y):
    if is_variable(x) or is_variable(y) or isinstance(x, str) or isinstance(y, str):
        if x == y:
            return {}
        elif is_variable(x):
            if occurs_check(x, y):
                return None
            return {x: y}
        elif is_variable(y):
            if occurs_check(y, x):
                return None
            return {y: x}
        else:
            return None

    if x[0] != y[0]:
        return None

    if len(x) != len(y):
        return None

    subst = {}
    for i in range(1, len(x)):
        arg1 = apply_subst(subst, x[i])
        arg2 = apply_subst(subst, y[i])
        s = unify(arg1, arg2)
        if s is None:
            return None
        if s:
            subst = compose_subst(subst, s)

    return subst


def format_expr(expr):
    if isinstance(expr, str):
        return expr
    args = ", ".join(format_expr(a) for a in expr[1:])
    return f"{expr[0]}({args})"


examples = [
    (('Eats', 'x', 'Apple'), ('Eats', 'Riya', 'y')),
    (('P', 'x', ('h', 'y')), ('P', 'a', ('f', 'z'))),
    (('Knows', 'John', 'x'), ('Knows', 'x', 'Elisabeth')),
    (('P', ('f', 'a'), ('g', 'y')), ('P', 'x', 'x'))
]

for e1, e2 in examples:
    result = unify(e1, e2)
    print("Expr 1:", format_expr(e1))
    print("Expr 2:", format_expr(e2))
    if result is None:
        print("Result: Failure\n")
    else:
        print("Substitution:", result)
        print("Unified Expr:", format_expr(apply_subst(result, e1)), "\n")
