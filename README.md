# Invoke QR Code Node

# QR Code Node

A Custom Node Pack for InvokeAI 7.x that generates a QR code image inside a single node.

## Requirements

- InvokeAI 7.x
- The `qrcode` Python package with PIL support (`qrcode[pil]`).

## Installation

This repository **is** the node pack: the root `__init__.py` registers the node and the rest of the files live next to it.

### Option A — Custom Node Manager (recommended)

In InvokeAI open the **Nodes** tab and install the pack from its Git URL. After the pack is cloned, install its dependencies manually into the same Python environment that runs InvokeAI:

```bash
pip install -r requirements.txt
```

Then restart InvokeAI.

### Option B — Manual copy

Clone or copy this folder into the InvokeAI `nodes` directory (its path is shown in the Nodes tab, typically `<invokeai_root>/nodes`), install the dependency, and restart:

```bash
pip install -r requirements.txt
```

The folder must keep its root `__init__.py`; without it the pack is not loaded.

## Generate QR Code

Inputs

    data: The text or URL to encode into the QR code.

    error_correction: Error correction level, one of "L", "M", "Q", "H". "H" recovers the most damage at the cost of a denser code.

    box_size: Size of each QR module in pixels.

    border: Thickness of the quiet-zone border, in modules.

    fill_color: Color of the QR code modules.

    back_color: Background color of the QR code.

The node supports the standard board and metadata outputs (`WithBoard`, `WithMetadata`), so the generated image can be sent to a board and carries workflow metadata automatically.

How It Works

Enter the URL or data you want to encode, tweak the options, and run the node. It outputs an image that can be routed to a board, saved to the gallery, or fed into other nodes.

You will probably want to combine it with a ControlNet that ingests a QR code, such as `DionTimmer/controlnet_qrcode`, to render a stylized QR image.

## Migrating from the pre-4.x node

This version targets InvokeAI 7.x and uses the current invocation API (`invokeai.invocation_api`), the `context.images.save(...)` image service, and a proper node-pack layout. The input field was renamed from `Data` to `data`; workflows created with the old node need their inputs re-wired after upgrading.

## Special Thanks

The Open-Source community, especially [lincolnloop/python-qrcode](https://github.com/lincolnloop/python-qrcode), for the QR code library this node relies on.

## Recommended Palette

For best results use high-contrast palettes, for example black on white or white on black.
