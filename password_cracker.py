import hashlib
import itertools
import string
import time


def hash_text(text, algorithm):
    hasher = hashlib.new(algorithm)
    hasher.update(text.encode())
    return hasher.hexdigest()


def dictionary_attack(target_hash, algorithm, wordlist):
    try:
        with open(wordlist, "r") as file:
            for attempts, word in enumerate(file, start=1):
                word = word.strip()

                if hash_text(word, algorithm) == target_hash:
                    return word, attempts

    except FileNotFoundError:
        print(f"Error: {wordlist} was not found.")
        return None, 0

    return None, attempts if "attempts" in locals() else 0


def brute_force_attack(target_hash, algorithm, max_length):
    characters = string.ascii_lowercase + string.digits
    attempts = 0

    for length in range(1, max_length + 1):
        for combination in itertools.product(characters, repeat=length):
            attempts += 1
            candidate = "".join(combination)

            if hash_text(candidate, algorithm) == target_hash:
                return candidate, attempts

    return None, attempts


print("=== Educational Password Hash Tester ===")
print("Use only with hashes you own or have permission to test.\n")

algorithm = input("Algorithm (md5/sha1/sha256): ").lower()

if algorithm not in ["md5", "sha1", "sha256"]:
    print("Error: Unsupported algorithm.")
    exit()

target_hash = input("Enter the target hash: ").lower()
mode = input("Choose mode (dictionary/brute): ").lower()

start_time = time.time()

if mode == "dictionary":
    wordlist = input("Wordlist filename: ")
    password, attempts = dictionary_attack(
        target_hash, algorithm, wordlist
    )

elif mode == "brute":
    max_length = int(input("Maximum password length (1-5): "))

    if max_length < 1 or max_length > 5:
        print("Error: Maximum length must be between 1 and 5.")
        exit()

    password, attempts = brute_force_attack(
        target_hash, algorithm, max_length
    )

else:
    print("Error: Choose dictionary or brute.")
    exit()

elapsed = time.time() - start_time

if password:
    print(f"\nPassword found: {password}")
else:
    print("\nPassword not found.")

print(f"Attempts: {attempts}")
print(f"Time: {elapsed:.4f} seconds")
