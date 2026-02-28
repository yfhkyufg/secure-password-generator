# secure-password-generator
CLI tool for generating cryptographically secure passwords
# Secure Password Generator

Interactive CLI tool for generating passwords with exact character requirements.

## Features
- Specify total length, uppercase count, and symbol count
- Cryptographically secure (uses `secrets` module, not predictable `random`)
- Input validation with clear error messages

## Why `secrets`?
`random` uses pseudo-random algorithms—fine for games, unsafe for passwords.  
`secrets` sources entropy from the operating system, making output unpredictable.

## Usage
```bash
python password_generator.py
