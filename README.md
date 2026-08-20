# Educational Password Hash Tester

A Python security-learning tool that demonstrates why weak passwords are vulnerable to dictionary and brute-force attacks.

## Features

- Supports MD5, SHA-1, and SHA-256 hashes
- Dictionary attack using a supplied wordlist
- Brute-force testing with lowercase letters and digits
- Restricts brute-force length to five characters
- Reports the recovered password, attempt count, and elapsed time
- Includes clear authorization and ethical-use guidance

## Usage

Run:

```bash
python password_cracker.py

Choose the hash algorithm, enter a hash you created or are authorized to test, and select either dictionary or brute mode.
Test Results
The dictionary test recovered ghostline from a SHA-256 hash after six attempts.
The brute-force test recovered a1 from a SHA-256 hash after 64 attempts.
Security Lesson
Fast legacy and general-purpose hashes are unsuitable for securely storing passwords. Real systems should use salted, deliberately slow password-hashing algorithms such as Argon2id, bcrypt, scrypt, or PBKDF2.
Ethical Use
This project is for education and authorized security testing only. Never attempt to recover credentials or test hashes without explicit permission.
Skills Demonstrated
Python, hashing, wordlist processing, brute-force concepts, input validation, performance measurement, and password-security fundamentals
