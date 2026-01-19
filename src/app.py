#!/usr/bin/env python3
"""Main application."""

from logging import setup_logging

logger = setup_logging()

def main():
    logger.info("Starting app")
    print("Hello from the app!")

if __name__ == "__main__":
    main()
