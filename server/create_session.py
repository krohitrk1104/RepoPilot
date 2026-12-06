import argparse

from services import create_session


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Issue a local RepoPilot development session token.")
    parser.add_argument("username", help="Display name for the local development session")
    args = parser.parse_args()
    username = args.username.strip()
    if not 1 <= len(username) <= 80:
        parser.error("username must contain between 1 and 80 characters")
    print(create_session(username))
