# Iran News Aggregator 📰

A comprehensive news aggregator that collects and displays recent daily news about Iran from various international news sources.

## 🌟 Features

- **Multi-source news collection** from major international news websites
- **Daily news updates** with timestamps
- **Categorized news** by topic (Politics, Economy, Technology, etc.)
- **Search functionality** across all collected news
- **Clean, modern interface** for easy reading
- **Export options** (PDF, CSV, JSON)

## 🗞️ News Sources

The aggregator collects news from:
- **International News**: Reuters, AP, BBC, CNN, Al Jazeera
- **Regional News**: Middle East Eye, The National
- **Specialized Sources**: Oil & Gas, Technology, Business news

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip package manager

### Installation
```bash
# Clone the repository
git clone https://github.com/aramafshar/iran-news.git
cd iran-news

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

## 📁 Project Structure

```
iran-news/
├── src/                    # Source code
│   ├── scrapers/          # News scraping modules
│   ├── processors/        # News processing and analysis
│   ├── database/          # Database operations
│   └── web/              # Web interface
├── data/                  # Data storage
├── tests/                 # Unit tests
├── docs/                  # Documentation
├── requirements.txt        # Python dependencies
└── README.md             # This file
```

## 🛠️ Technology Stack

- **Backend**: Python, FastAPI
- **Database**: SQLite/PostgreSQL
- **Frontend**: HTML, CSS, JavaScript
- **Scraping**: BeautifulSoup, Scrapy
- **Data Processing**: Pandas, NLTK

## 📊 Data Collection

The system automatically:
1. **Scrapes** news websites at scheduled intervals
2. **Processes** and cleans the collected data
3. **Stores** news articles in a structured database
4. **Updates** the web interface with latest news

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📞 Contact

- **Developer**: Aram Afshar
- **GitHub**: [@aramafshar](https://github.com/aramafshar)
- **Email**: [Your email here]

---

**Note**: This project is for educational and informational purposes. Please respect the terms of service of the news sources being scraped.
