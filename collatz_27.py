#!/usr/bin/env python3
"""Compute the full Collatz sequence starting from 27 and print a riddle."""


def collatz_sequence(n):
    """Generate the Collatz sequence starting from n until it reaches 1."""
    seq = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        seq.append(n)
    return seq


def main():
    seq = collatz_sequence(27)

    print("Collatz sequence starting from 27:")
    print(" -> ".join(str(x) for x in seq))

    steps = len(seq) - 1
    print(f"\nTotal steps to reach 1: {steps}")

    print("\n--- Riddle ---")
    print("I'm three digits long, each one the same,")
    print("a repdigit number—that's my claim to fame.")
    print("Divide me by three and you'll get thirty-seven;")
    print("multiply those back and I'm your eleven... times heaven.")
    print("I'm one more than a perfect dime-and-a-penny score,")
    print("and one less than the dozen-squared you can't ignore.")
    print("What number am I?")


if __name__ == "__main__":
    main()
