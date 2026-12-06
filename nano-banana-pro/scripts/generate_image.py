#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "google-genai>=3.7.0",
#     "pillow>=10.0.0",
# ]
# ///
"""
Generate images using Google's Nano Banana 2.1 (gemini-nano-banana-2.1) API.

Usage:
    uv run generate_image.py --prompt "your image description" --filename "output.png" [--resolution 1K|2K|4K] [--aspect-ratio 16:9] [--api-key KEY]
"""

import argparse
import base64
import mimetypes
import os
import sys
from io import BytesIO
from pathlib import Path

MODEL = "gemini-nano-banana-2.1"


def get_api_key(provided_key: str | None) -> str | None:
    """Get API key from argument first, then environment."""
    if provided_key:
        return provided_key
    return os.environ.get("GEMINI_API_KEY")


def main():
    parser = argparse.ArgumentParser(
        description=f"Generate images using Nano Banana 2.1 ({MODEL})"
    )
    parser.add_argument(
        "--prompt", "-p",
        required=True,
        help="Image description/prompt"
    )
    parser.add_argument(
        "--filename", "-f",
        required=True,
        help="Output filename (e.g., sunset-mountains.png)"
    )
    parser.add_argument(
        "--input-image", "-i",
        help="Optional input image path for editing/modification"
    )
    parser.add_argument(
        "--resolution", "-r",
        choices=["1K", "2K", "4K"],
        default="1K",
        help="Output resolution: 1K (default), 2K, or 4K"
    )
    parser.add_argument(
        "--aspect-ratio", "-a",
        help="Optional aspect ratio (e.g., 16:9, 3:2, 4:5, 1:1)"
    )
    parser.add_argument(
        "--api-key", "-k",
        help="Gemini API key (overrides GEMINI_API_KEY env var)"
    )

    args = parser.parse_args()

    # Get API key
    api_key = get_api_key(args.api_key)
    if not api_key:
        print("Error: No API key provided.", file=sys.stderr)
        print("Please either:", file=sys.stderr)
        print("  1. Provide --api-key argument", file=sys.stderr)
        print("  2. Set GEMINI_API_KEY environment variable", file=sys.stderr)
        sys.exit(1)

    # Import here after checking API key to avoid slow import on error
    from google import genai
    from PIL import Image as PILImage

    # Initialise client
    client = genai.Client(api_key=api_key)

    # Set up output path
    output_path = Path(args.filename)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Load input image if provided
    model_input: str | list[dict[str, str]] = args.prompt
    output_resolution = args.resolution
    if args.input_image:
        try:
            image_bytes = Path(args.input_image).read_bytes()
            input_image = PILImage.open(BytesIO(image_bytes))
            print(f"Loaded input image: {args.input_image}")

            # Auto-detect resolution if not explicitly set by user
            if args.resolution == "1K":  # Default value
                # Map input image size to resolution
                width, height = input_image.size
                max_dim = max(width, height)
                if max_dim >= 3000:
                    output_resolution = "4K"
                elif max_dim >= 1500:
                    output_resolution = "2K"
                else:
                    output_resolution = "1K"
                print(f"Auto-detected resolution: {output_resolution} (from input {width}x{height})")
        except Exception as e:
            print(f"Error loading input image: {e}", file=sys.stderr)
            sys.exit(1)

        mime_type = mimetypes.guess_type(args.input_image)[0] or "image/png"
        model_input = [
            {"type": "text", "text": args.prompt},
            {
                "type": "image",
                "data": base64.b64encode(image_bytes).decode("utf-8"),
                "mime_type": mime_type,
            },
        ]
        print(f"Editing image with resolution {output_resolution}...")
    else:
        print(f"Generating image with resolution {output_resolution}...")

    response_format = {"type": "image", "image_size": output_resolution}
    if args.aspect_ratio:
        response_format["aspect_ratio"] = args.aspect_ratio

    try:
        interaction = client.interactions.create(
            model=MODEL,
            input=model_input,
            response_format=response_format,
        )

        generated_image = interaction.output_image
        if not generated_image:
            print("Error: No image was generated in the response.", file=sys.stderr)
            sys.exit(1)

        image = PILImage.open(BytesIO(base64.b64decode(generated_image.data)))

        # Ensure RGB mode for PNG (convert RGBA to RGB with white background if needed)
        if image.mode == 'RGBA':
            rgb_image = PILImage.new('RGB', image.size, (255, 255, 255))
            rgb_image.paste(image, mask=image.split()[3])
            rgb_image.save(str(output_path), 'PNG')
        elif image.mode == 'RGB':
            image.save(str(output_path), 'PNG')
        else:
            image.convert('RGB').save(str(output_path), 'PNG')

        full_path = output_path.resolve()
        print(f"\nImage saved: {full_path}")

    except Exception as e:
        print(f"Error generating image: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
