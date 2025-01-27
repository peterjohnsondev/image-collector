#!/usr/bin/env python3
"""Simple CLI wrapper to run the crawler with optional query selection."""
import argparse
import config as Config
import crawler


def main():
    parser = argparse.ArgumentParser(description="Run image_crawler queries")
    parser.add_argument('--only', '-o', nargs='+', help='Run only these class folder names')
    args = parser.parse_args()

    if args.only:
        queries = [q for q in Config.class_queries if q[1] in args.only]
        if not queries:
            print('No matching queries found for:', args.only)
        else:
            crawler.crawl_queries(queries)
    else:
        crawler.crawl_queries(Config.class_queries)


if __name__ == '__main__':
    main()
