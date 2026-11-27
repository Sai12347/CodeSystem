class Solution:
    def expand(self, s: str) -> List[str]:
        tokens = re.findall(r"\{[^}]+\}|[a-z]", s)
        groups = [t[1:-1].split(",") if t.startswith("{") else [t] for t in tokens]
        return sorted("".join(p) for p in itertools.product(*groups))
