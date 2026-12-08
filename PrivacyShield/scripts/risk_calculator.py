"""Calculate a simple likelihood × impact risk score."""
import argparse

def assess(likelihood, impact):
    if not all(isinstance(x, int) and 1 <= x <= 5 for x in (likelihood, impact)):
        raise ValueError("Use integers from 1 to 5")
    score = likelihood * impact
    return score, "High" if score >= 15 else "Medium" if score >= 6 else "Low"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("likelihood", type=int, choices=range(1, 6))
    parser.add_argument("impact", type=int, choices=range(1, 6))
    args = parser.parse_args()
    score, level = assess(args.likelihood, args.impact)
    print(f"Risk score: {score} ({level})")
