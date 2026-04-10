from google_play_scraper import Sort, reviews_all, app as gp_app
import pandas as pd
import argparse
import sys
import os

def fetch_and_save(app_id, output_csv, lang='en', country='in', sort=Sort.NEWEST, max_reviews=None):
    print(f"Validating app id {app_id} (lang={lang}, country={country})...")
    try:
        meta = gp_app(app_id, lang=lang, country=country)
        print("App found:", meta.get("title", "<no title>"))
    except Exception as e:
        print("Error fetching app metadata — app not found or network issue:", e)
        return

    print(f"Fetching reviews for {app_id} (sort={sort})...")
    try:
        reviews = reviews_all(
            app_id,
            lang=lang,
            country=country,
            sort=sort,
            sleep_milliseconds=0
        )
    except Exception as e:
        print("Error while fetching reviews:", e)
        return

    print("Total reviews fetched (raw):", len(reviews))
    if len(reviews) == 0:
        print("No reviews returned. Try:")
        print("- verifying app id")
        print("- changing --country or --lang (e.g. --country us)")
        print("- using --sort most_relevant")
        print("- checking network / proxy / firewall")
        return

    print("Sample review keys:", list(reviews[0].keys()))
    if max_reviews:
        reviews = reviews[:max_reviews]

    df = pd.DataFrame(reviews)
    cols = ['reviewId', 'userName', 'content', 'score', 'thumbsUpCount', 'at', 'replyContent', 'repliedAt']
    for c in cols:
        if c not in df.columns:
            df[c] = None
    df = df[cols]
    df['at'] = pd.to_datetime(df['at'], errors='coerce')
    df['repliedAt'] = pd.to_datetime(df['repliedAt'], errors='coerce')

    # ensure output path is absolute; if relative, save next to this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if not os.path.isabs(output_csv):
        output_csv = os.path.join(script_dir, output_csv)

    os.makedirs(os.path.dirname(output_csv), exist_ok=True)
    df.to_csv(output_csv, index=False, encoding='utf-8-sig')
    print(f"Saved {len(df)} reviews to {output_csv}")

def main(argv):
    parser = argparse.ArgumentParser(description="Scrape Google Play reviews and save to CSV.")
    parser.add_argument("--app", "-a", required=False, default="com.blinkit.storeob",
                        help="Google Play app id (package name), e.g. com.blinkit.storeob")
    parser.add_argument("--out", "-o", required=False, default="blinkit_reviews.csv",
                        help="Output CSV file (relative paths saved next to this script)")
    parser.add_argument("--lang", default="en", help="Language code (default: en)")
    parser.add_argument("--country", default="in", help="Country code (default: in)")
    parser.add_argument("--sort", choices=["newest", "most_relevant"], default="newest",
                        help="Sort order for reviews")
    parser.add_argument("--max", type=int, default=None, help="Maximum number of reviews to save (default: all)")
    args = parser.parse_args(argv)

    sort = Sort.NEWEST if args.sort == "newest" else Sort.MOST_RELEVANT
    try:
        fetch_and_save(args.app, args.out, lang=args.lang, country=args.country, sort=sort, max_reviews=args.max)
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main(sys.argv[1:])