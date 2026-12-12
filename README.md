# UnlimitedBD Image Studio

Created and owned by Shoukhin.

Validate an operator-reviewed ComfyUI API workflow template and create deterministic prompt/seed variations as separate JSON job records.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Run the included synthetic example.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Reviewed API-format graph and exact node input selectors for text and seed, plus bounded variation list.

Output: Independent ComfyUI prompt request bodies with deterministic IDs and no network submission.

Limitations: Does not run image generation or certify custom nodes. Operator reviews the entire workflow and model license. No arbitrary input path changes or image assets. GPU usage is not initiated.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Comfyui #ImageGeneration #Workflow #Flux #Sdxl #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
