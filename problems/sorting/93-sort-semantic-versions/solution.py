class Solution:
    def sortVersions(self, versions: List[str]) -> List[str]:
        def key_fn(v: str):
            parts = [int(p) for p in v.split(".")]
            while parts and parts[-1] == 0:
                parts.pop()
            return (parts, len(v), v)

        return sorted(versions, key=key_fn)
