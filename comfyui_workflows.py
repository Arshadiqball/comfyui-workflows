"""Check a small ComfyUI-style workflow."""
from __future__ import annotations

def check(nodes: dict, links: list[dict]) -> dict:
    if not nodes or any(not str(kind).strip() for kind in nodes.values()):
        raise ValueError("nodes with class types required")
    for link in links:
        if link.get("source") not in nodes or link.get("target") not in nodes:
            raise ValueError("link points at a missing node")
    return {"nodes": len(nodes), "links": len(links)}

def main() -> None:
    print(check({"n1": "CLIPTextEncode"}, []))

if __name__ == "__main__":
    main()
