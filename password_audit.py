#!/usr/bin/env python3

import math
import re
from getpass import getpass

# Simulated weak password list (you can expand)
COMMON_PASSWORDS = ["password", "123456", "qwerty", "admin", "letmein"]

def entropy(password):
    pool = 0
    if re.search(r"[a-z]", password): pool += 26
    if re.search(r"[A-Z]", password): pool += 26
    if re.search(r"[0-9]", password): pool += 10
    if re.search(r"[!@#$%^&*()_+]", password): pool += 32
    if " " in password: pool += 1

    if pool == 0:
        return 0

    return len(password) * math.log2(pool)


def estimate_crack_time(entropy_bits):
    guesses_per_second = 1e9  # attacker speed

    total_guesses = 2 ** entropy_bits
    seconds = total_guesses / guesses_per_second

    if seconds < 60:
        return f"{seconds:.2f} seconds"
    elif seconds < 3600:
        return f"{seconds/60:.2f} minutes"
    elif seconds < 86400:
        return f"{seconds/3600:.2f} hours"
    elif seconds < 604800:  # 7 days
        return f"{seconds/86400:.2f} days"
    else:
        return "More than 7 days 🔒 (Very Secure)"

def check_password(password):
    score = 0
    feedback = []

    # Length
    if len(password) >= 12:
        score += 30
    elif len(password) >= 8:
        score += 20
    else:
        score += 10
        feedback.append("Too short")

    # Variety
    if re.search(r"[a-z]", password): score += 10
    else: feedback.append("Add lowercase")

    if re.search(r"[A-Z]", password): score += 10
    else: feedback.append("Add uppercase")

    if re.search(r"[0-9]", password): score += 10
    else: feedback.append("Add numbers")

    if re.search(r"[!@#$%^&*()_+ ]", password): score += 20
    else: feedback.append("Add special characters or spaces")

    # Common password check
    if password.lower() in COMMON_PASSWORDS:
        score = 0
        feedback.append("❌ Very common password!")

    return min(score, 100), feedback


def strength_label(score):
    if score < 30: return "Very Weak 🔴"
    elif score < 50: return "Weak 🟠"
    elif score < 70: return "Moderate 🟡"
    elif score < 90: return "Strong 🟢"
    else: return "Very Strong 🔥"


def main():
    print("=" * 50)
    print("   PASSWORD SECURITY AUDIT TOOL")
    print("=" * 50)

    password = getpass("Enter password: ")

    score, feedback = check_password(password)
    ent = entropy(password)
    crack_time = estimate_crack_time(ent)

    print("\n📊 Score:", score, "%")
    print("🔐 Strength:", strength_label(score))
    print("🧠 Entropy: {:.2f} bits".format(ent))
    print("⏳ Estimated Crack Time:", crack_time)

    print("\n" + "=" * 50)

    if feedback:
        print("⚠️ Suggestions:")
        for f in feedback:
            print(" -", f)
    else:
        print("✅ Secure password!")

    print("=" * 50)


if __name__ == "__main__":
    main()
