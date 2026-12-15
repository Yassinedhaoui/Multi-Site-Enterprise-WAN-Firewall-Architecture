#!/usr/bin/env python3
"""Extract the supplied 49-page PFA report's images and technical crops.

No report is stored in the repository. The two external screenshots are sanitized
before writing: no raw copy is produced. Page numbers below are 1-based PDF pages.
"""

from __future__ import annotations

import argparse
from io import BytesIO
from pathlib import Path

try:
    import pymupdf
except ImportError:  # Older PyMuPDF installations used this import name.
    import fitz as pymupdf
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
# Cover marks are deliberately excluded; only technical figures are published.
EMBEDDED = (
    (20, 0, "docs/assets/use-case-diagram.png", True, None),
    (22, 0, "docs/assets/project-gantt.png", True, None),
    (23, 0, "docs/assets/mpls-label-switching.png", True, None),
    (25, 0, "docs/assets/vrf-global-vs-vrf.png", True, "vrf"),
    (26, 0, "docs/assets/bgp-mpls-backbone.png", True, None),
    (28, 0, "docs/assets/ospf-multi-area.png", True, None),
    (30, 0, "docs/assets/pfsense-dashboard.png", True, "pfsense"),
    (32, 0, "configs/pfsense/architecture-proposed.png", True, None),
    (36, 0, "topology/topology-diagram.png", True, None),
)

# Coordinates are PDF points. CLI crops follow the report's dark terminal boxes.
CROPS = {
    "topology/site-addressing.png": (33, (145, 140, 450, 405)),
    "topology/backbone-addressing.png": (33, (145, 452, 450, 555)),
    "topology/ospf-router-ids.png": (33, (155, 602, 440, 765)),
    "topology/backbone-protocols-vrf.png": (40, (85, 65, 510, 405)),
    "docs/assets/pfsense-datacenter-interfaces.png": (37, (95, 140, 500, 242)),
    "docs/assets/pfsense-tunis-interfaces.png": (37, (90, 625, 510, 730)),
    "docs/assets/pfsense-mahdia-interfaces.png": (38, (110, 360, 485, 448)),
    "docs/assets/pfsense-djerba-interfaces.png": (39, (110, 140, 485, 228)),
    "docs/assets/pfsense-wan-reserved-networks.png": (43, (65, 525, 535, 710)),
    "docs/assets/firewall-security-requirements.png": (19, (60, 455, 535, 572)),
    "verification/ce-datacenter-cli.png": (37, (67, 284, 528, 468)),
    "verification/ce-tunis-cli.png": (38, (67, 80, 528, 264)),
    "verification/ce-mahdia-cli.png": (38, (67, 542, 528, 726)),
    "verification/ce-djerba-cli.png": (39, (67, 304, 528, 488)),
    "verification/ospf-neighbors-r1.png": (40, (67, 607, 528, 670)),
    "verification/ldp-bindings.png": (41, (67, 170, 528, 326)),
    "verification/bgp-vpnv4.png": (41, (67, 496, 528, 751)),
    "verification/ospf-neighbors-r3.png": (42, (67, 209, 528, 286)),
    "verification/vrf-client-routing-table.png": (42, (67, 292, 528, 369)),
    "verification/ping-datacenter-to-tunis.png": (42, (67, 575, 528, 653)),
    "verification/traceroute-datacenter-to-tunis.png": (42, (67, 658, 528, 771)),
    "verification/lan-isolation.png": (43, (67, 262, 528, 329)),
}


def font(size: int, mono: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    try:
        return ImageFont.truetype("DejaVuSansMono.ttf" if mono else "DejaVuSans.ttf", size)
    except OSError:
        try:
            return ImageFont.load_default(size=size)
        except TypeError:
            return ImageFont.load_default()


def redact(image: Image.Image, box: tuple[int, int, int, int], color: tuple[int, int, int],
           size: int = 14, mono: bool = False, label: bool = True) -> None:
    draw = ImageDraw.Draw(image)
    draw.rectangle(box, fill=color)
    if label:
        draw.text((box[0] + 3, box[1] + 2), "[REDACTED]", fill=(220, 220, 220),
                  font=font(size, mono), anchor="lt")


def sanitize_vrf(image: Image.Image) -> Image.Image:
    # The external screenshot contains a device hostname and a non-project VRF name.
    # Coordinates are used so sensitive strings are not embedded in this script.
    for box in ((0, 4, 256, 32), (0, 36, 256, 64), (0, 324, 256, 354),
                (0, 356, 256, 386), (0, 388, 256, 416), (0, 416, 256, 448)):
        redact(image, box, (12, 12, 12), 22, True)
    redact(image, (0, 806, 256, 812), (12, 12, 12), label=False)
    redact(image, (550, 415, 665, 450), (12, 12, 12), 16, True)
    redact(image, (395, 450, 505, 485), (12, 12, 12), 16, True)
    return image


def sanitize_pfsense(image: Image.Image) -> Image.Image:
    # Generic Wikimedia dashboard: hide hostname/login/LDAP host, device ID,
    # DNS/NTP values and interface IPs. The UI and version remain visible.
    redact(image, (340, 294, 520, 316), (48, 48, 48))
    redact(image, (340, 327, 715, 352), (66, 66, 66))
    redact(image, (338, 378, 625, 405), (48, 48, 48), label=False)
    ImageDraw.Draw(image).text((340, 382), "Netgate Device ID: [REDACTED]", fill=(220, 220, 220),
                               font=font(14), anchor="lt")
    redact(image, (360, 876, 510, 945), (66, 66, 66), label=False)
    for y in (880, 900, 920):
        draw = ImageDraw.Draw(image)
        draw.text((380, y), "[REDACTED]", fill=(220, 220, 220), font=font(14), anchor="lt")
    redact(image, (995, 210, 1155, 238), (66, 66, 66))
    for box, color in (((1738, 172, 1870, 200), (48, 48, 48)),
                       ((1738, 207, 1870, 237), (66, 66, 66)),
                       ((1738, 242, 1870, 272), (48, 48, 48)),
                       ((1738, 278, 1870, 305), (66, 66, 66)),
                       ((1738, 313, 1870, 340), (48, 48, 48))):
        redact(image, box, color)
    return image


def embedded(doc: pymupdf.Document, page: int, index: int, flatten: bool) -> Image.Image:
    images = doc[page - 1].get_images(full=True)
    if index >= len(images):
        raise ValueError(f"PDF page {page} has no embedded image at index {index}")
    image_id, mask_id = images[index][:2]
    data = doc.extract_image(image_id)
    image = Image.open(BytesIO(data["image"])).convert("RGB")
    if mask_id:
        mask_data = doc.extract_image(mask_id)
        mask = Image.open(BytesIO(mask_data["image"])).convert("L")
        if mask.size != image.size:
            mask = mask.resize(image.size, Image.Resampling.LANCZOS)
        if flatten:
            background = Image.new("RGB", image.size, "white")
            background.paste(image, mask=mask)
            return background
        image.putalpha(mask)
    return image


def crop(doc: pymupdf.Document, page: int, rect: tuple[int, int, int, int], scale: float) -> Image.Image:
    pix = doc[page - 1].get_pixmap(matrix=pymupdf.Matrix(scale, scale),
                                   clip=pymupdf.Rect(*rect), alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def save(image: Image.Image, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, format="PNG", optimize=True, compress_level=9)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path, required=True, help="Path to the supplied report.pdf")
    parser.add_argument("--output-dir", type=Path, default=ROOT, help="Repository root (default: script parent)")
    parser.add_argument("--scale", type=float, default=3.0, help="PDF crop render scale (default: 3)")
    args = parser.parse_args()
    if not args.pdf.is_file():
        parser.error(f"PDF not found: {args.pdf}")
    if not 1 <= args.scale <= 4:
        parser.error("--scale must be between 1 and 4")
    with pymupdf.open(args.pdf) as doc:
        if len(doc) != 49:
            parser.error("This extractor targets the supplied 49-page report")
        for page, index, name, flatten, sanitization in EMBEDDED:
            image = embedded(doc, page, index, flatten)
            if sanitization == "vrf":
                image = sanitize_vrf(image)
            elif sanitization == "pfsense":
                image = sanitize_pfsense(image)
            save(image, args.output_dir / name)
        for name, (page, rect) in CROPS.items():
            save(crop(doc, page, rect, args.scale), args.output_dir / name)
        # The R1 LDP output spans two report pages. Preserve both crops and add only
        # a white separator; no command output is recreated or rewritten.
        first = crop(doc, 40, (67, 670, 528, 776), args.scale)
        second = crop(doc, 41, (67, 75, 528, 170), args.scale)
        width = max(first.width, second.width)
        gap = 8
        combined = Image.new("RGB", (width, first.height + gap + second.height), "white")
        combined.paste(first, (0, 0))
        combined.paste(second, (0, first.height + gap))
        save(combined, args.output_dir / "verification/ldp-neighbors.png")
    print(f"Wrote {len(EMBEDDED) + len(CROPS) + 1} PNG assets to {args.output_dir}")


if __name__ == "__main__":
    main()
