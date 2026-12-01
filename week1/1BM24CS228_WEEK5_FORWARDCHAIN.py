def is_variable(x):
    return isinstance(x, str) and x.startswith("?")

def substitute(expr, subs):
    if isinstance(expr, tuple):
        return tuple(substitute(x, subs) for x in expr)
    while is_variable(expr) and expr in subs:
        expr = subs[expr]
    return expr

def unify(x, y, subs):
    x = substitute(x, subs)
    y = substitute(y, subs)
    if x == y:
        return subs
    if is_variable(x):
        if occurs(x, y):
            return None
        subs[x] = y
        return subs
    if is_variable(y):
        if occurs(y, x):
            return None
        subs[y] = x
        return subs
    if isinstance(x, tuple) and isinstance(y, tuple):
        if len(x) != len(y):
            return None
        for a, b in zip(x, y):
            subs = unify(a, b, subs)
            if subs is None:
                return None
        return subs
    return None

def occurs(var, expr):
    if var == expr:
        return True
    if isinstance(expr, tuple):
        return any(occurs(var, x) for x in expr)
    return False

def standardize(rule, count):
    mapping = {}
    def rename(expr):
        if isinstance(expr, str) and is_variable(expr):
            if expr not in mapping:
                mapping[expr] = expr + "_" + str(count)
            return mapping[expr]
        if isinstance(expr, tuple):
            return tuple(rename(x) for x in expr)
        return expr
    premises, conclusion = rule
    return ([rename(p) for p in premises], rename(conclusion))

def match_premises(premises, facts, subs=None):
    if subs is None:
        subs = {}
    if not premises:
        return [subs]
    results = []
    first = substitute(premises[0], subs)
    for fact in facts:
        new_subs = unify(first, fact, subs.copy())
        if new_subs is not None:
            remaining = [
                substitute(p, new_subs)
                for p in premises[1:]
            ]
            results.extend(
                match_premises(remaining, facts, new_subs)
            )
    return results


def forward_chaining(kb, query):
    count = 0
    while True:
        new_facts = set()
        for rule in kb["rules"]:
            count += 1
            premises, conclusion = standardize(rule, count)
            substitutions = match_premises(
                premises, kb["facts"]
            )
            for subs in substitutions:
                inferred = substitute(conclusion, subs)
                if inferred not in kb["facts"]:
                    new_facts.add(inferred)
                result = unify(inferred, query, {})
                if result is not None:
                    return result
        if not new_facts:
            return False
        kb["facts"].update(new_facts)

kb = {
    "facts": {
        ("Parent", "John", "Mary"),
        ("Parent", "Mary", "Sam")
    },
    "rules": [
        (
            [
                ("Parent", "?x", "?y"),
                ("Parent", "?y", "?z")
            ],
            ("Grandparent", "?x", "?z")
        )
    ]
}
query = ("Grandparent", "John", "?who")
result = forward_chaining(kb, query)
if result:
    print("Query successful!")
    print("Substitution:", result)
else:
    print("Query cannot be proved.")
