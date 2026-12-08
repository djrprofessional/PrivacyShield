"""Educational password length and obvious-pattern checks."""
from getpass import getpass

def feedback(password):
    notes = []
    if len(password) < 15:
        notes.append("Use at least 15 characters for this demo.")
    if password.lower() in {"password", "password123", "123456789012345", "qwerty"} or (password and len(set(password)) == 1):
        notes.append("Avoid obvious or repeated patterns.")
    return notes or ["Basic checks passed; this does not establish password strength."]

if __name__ == "__main__":
    for note in feedback(getpass("Enter a fictional demo password: ")):
        print(note)
