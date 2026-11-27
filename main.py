"""Command-line entry point for FullCourt."""

import argparse


def main() -> None:
    """Parse command-line arguments and show the Phase 1 help text."""
    parser = argparse.ArgumentParser(
        description="FullCourt continuous control assurance. Phase 1 scaffolding."
    )
    parser.parse_args()
    parser.print_help()


if __name__ == "__main__":
    main()
