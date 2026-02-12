"""Zilliz Blog Crawler - Bulk-crawl Zilliz blog articles to Markdown files."""

import argparse
import sys
from pathlib import Path


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Crawl Zilliz blog articles and convert them to Markdown files."
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="./output",
        help="Directory to save Markdown files (default: ./output)",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=1.0,
        help="Seconds to wait between request batches (default: 1.0)",
    )
    parser.add_argument(
        "--concurrency",
        type=int,
        default=3,
        help="Maximum number of concurrent requests (default: 3)",
    )
    args = parser.parse_args(argv)

    if args.delay < 0:
        parser.error("--delay must be >= 0")
    if args.concurrency < 1:
        parser.error("--concurrency must be >= 1")

    return args


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"Output directory: {output_dir.resolve()}")
    print(f"Delay: {args.delay}s | Concurrency: {args.concurrency}")


if __name__ == "__main__":
    main()
