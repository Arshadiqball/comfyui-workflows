# ComfyUI Workflows

Check a ComfyUI-style workflow. Nodes need a class type, and links must point at nodes that exist.

People look this up as `comfyui workflow github` when they want source code they can run, read, and change.

## Features

- A workflow needs at least one node.
- Each node has an id and a class type.
- Links name a source and a target.
- A dangling link is rejected.

## Quick start

```bash
python comfyui_workflows.py
python test_comfyui_workflows.py
```

## Example

```python
from comfyui_workflows import check
print(check({"n1": "CLIPTextEncode"}, [{"source": "n1", "target": "n1"}])["nodes"])
```

## How it fits together

check() reads the small JSON shape used in this repo. Save real ComfyUI workflows beside it after they pass.

## Limits

This is the structure check, not the image sampler.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
