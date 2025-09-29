#!/usr/bin/env python3
import requests
import argparse


def shorten_url(long_url):
    """Shorten a long URL using the TinyURL API."""
    api_url = f"http://tinyurl.com/api-create.php?url={long_url}"
    response = requests.get(api_url)
    response.raise_for_status()
    return response.text


def main():
    parser = argparse.ArgumentParser(description="Shorten a long URL using TinyURL API.")
    parser.add_argument("long_url", help="The long URL to shorten")
    args = parser.parse_args()
    short_url = shorten_url(args.long_url)
    print("Short URL:", short_url)


if __name__ == "__main__":
    main()
