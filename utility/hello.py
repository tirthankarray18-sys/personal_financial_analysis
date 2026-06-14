#!/usr/bin/env python3
"""Simple runnable hello script for the project."""
import argparse


def main():
    parser = argparse.ArgumentParser(description="Hello for personal financial analysis")
    parser.add_argument("-n", "--name", default="Personal Financial Analysis", help="Name to greet")
    args = parser.parse_args()
    print(f"Hello, {args.name}!")


if __name__ == "__main__":
    main()
