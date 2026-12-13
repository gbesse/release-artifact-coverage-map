
def run(data):
    expected, discovered=data["expected"],data["artifacts"]
    if not isinstance(expected,list) or len(expected)>500 or not isinstance(discovered,list) or len(discovered)>1000:
        raise ValueError("inventory")
    if any(not isinstance(key,str) or not key for key in expected) or len(set(expected))!=len(expected):
        raise ValueError("target labels")
    rows={}
    names=set()
    for row in discovered:
        target,name=row["target"],row["name"]
        if any(not isinstance(key,str) or not key for key in (target,name)) or name in names:
            raise ValueError("artifact")
        names.add(name)
        rows.setdefault(target,[]).append(name)
    return dict(missing=sorted(set(expected)-rows.keys()),extra=sorted(rows.keys()-set(expected)),
                multiple=[dict(target=k,names=sorted(v)) for k,v in sorted(rows.items()) if len(v)>1])
