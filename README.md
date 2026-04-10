# Q-com-Cu-Review-Analysis

A Python-based project for scraping, analyzing, and generating insights from customer reviews of quick commerce platforms.

## 📋 Overview

This project analyzes customer reviews from popular Indian quick commerce applications including **Blinkit**, **Swiggy**, and **Zepto**. It extracts reviews from the Google Play Store, processes the data, and provides comprehensive analysis through Jupyter notebooks and visualization tools.

## 🎯 Project Structure

```
├── main.py                           # Google Play Store review scraper
├── WeekAnalysis_Blinkit (1).ipynb    # Weekly analysis notebook for Blinkit reviews
├── WeekAnalysis_Swiggy.ipynb         # Weekly analysis notebook for Swiggy reviews
└── WeekAnalysis_Zepto.ipynb          # Weekly analysis notebook for Zepto reviews
```

## 🚀 Features

- **Automated Review Scraping**: Fetch customer reviews directly from Google Play Store
- **Multi-Platform Analysis**: Analyze reviews across Blinkit, Swiggy, and Zepto
- **Weekly Reports**: Generate weekly analysis reports with insights and trends
- **Flexible Configuration**: Customize scraping parameters (language, country, sort order)
- **CSV Export**: Save processed reviews to CSV format for further analysis
- **Data Cleaning**: Automatic handling of missing values and data validation

## 🛠️ Requirements

- Python 3.7+
- pandas
- google-play-scraper
- Jupyter Notebook (for running analysis notebooks)

## 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/rachitaka1405/Q-com-Cu-Review-Analysis.git
cd Q-com-Cu-Review-Analysis
```

2. Install dependencies:
```bash
pip install pandas google-play-scraper jupyter
```

## 📖 Usage

### Scraping Reviews with main.py

```bash
python main.py --app com.blinkit.storeob --out blinkit_reviews.csv
```

### Command-Line Arguments

| Argument | Short | Description | Default |
|----------|-------|-------------|---------|
| `--app` | `-a` | Google Play app ID (package name) | `com.blinkit.storeob` |
| `--out` | `-o` | Output CSV file path | `blinkit_reviews.csv` |
| `--lang` | | Language code | `en` |
| `--country` | | Country code | `in` |
| `--sort` | | Sort order: `newest` or `most_relevant` | `newest` |
| `--max` | | Maximum number of reviews to fetch | `None` (all) |

### Example Commands

```bash
# Fetch Blinkit reviews (default)
python main.py --out data/blinkit_reviews.csv

# Fetch Swiggy reviews
python main.py --app com.swiggy.android --out data/swiggy_reviews.csv

# Fetch Zepto reviews with a limit
python main.py --app com.getzepto --out data/zepto_reviews.csv --max 5000

# Fetch reviews sorted by relevance
python main.py --sort most_relevant --out blinkit_relevant.csv
```

### Analyzing Reviews

Open and run the Jupyter notebooks to perform analysis:

```bash
jupyter notebook WeekAnalysis_Blinkit\ (1)\.ipynb
```

## 📊 Data Fields

The CSV output contains the following fields:

| Field | Description |
|-------|-------------|
| `reviewId` | Unique review identifier |
| `userName` | Name of the reviewer |
| `content` | Review text |
| `score` | Rating (1-5 stars) |
| `thumbsUpCount` | Number of helpful votes |
| `at` | Review timestamp |
| `replyContent` | Developer's reply (if any) |
| `repliedAt` | Developer reply timestamp |

## 🔍 Analysis Notebooks

### WeekAnalysis_Blinkit (1).ipynb
Comprehensive weekly analysis of Blinkit customer reviews including:
- Review distribution by rating
- Sentiment analysis
- Common themes and pain points
- Trend analysis

### WeekAnalysis_Swiggy.ipynb
Weekly insights for Swiggy app reviews with metrics on:
- User satisfaction trends
- Feature requests
- Performance feedback

### WeekAnalysis_Zepto.ipynb
Detailed analysis of Zepto customer reviews covering:
- Customer experience metrics
- Service quality feedback
- Comparison insights

## 🚨 Troubleshooting

### No reviews returned
- Verify the app ID is correct
- Try changing `--country` or `--lang` (e.g., `--country us`)
- Use `--sort most_relevant` instead
- Check network connectivity, firewall, or proxy settings

### Connection errors
- Ensure stable internet connection
- Check if Google Play Store is accessible from your region
- Try reducing the request rate or adding delays

## 📝 License

This project is open source and available in the public domain.

## 👤 Author

**rachitaka1405**

## 🤝 Contributing

Contributions are welcome! Feel free to submit issues or pull requests to improve the project.

## 📧 Contact & Support

For issues, questions, or suggestions, please open a GitHub issue in the repository.

---

**Last Updated**: April 2026