# Job Listing Scraper

A Python web scraping project that extracts job listing data from a practice job website and saves the results into CSV and JSON formats.

## Website Used

https://realpython.github.io/fake-jobs/

## Features

- Scrapes job title
- Scrapes company name
- Scrapes job location
- Scrapes posting date
- Scrapes job link
- Filters Python-related jobs
- Saves data into CSV format
- Saves data into JSON format
- Includes basic request error handling

## Technologies Used

- Python
- Requests
- BeautifulSoup
- Pandas
- JSON
- CSV

## How It Works

1. Sends an HTTP request to the job listing webpage using Requests.
2. Parses the HTML content using BeautifulSoup.
3. Finds all job cards from the page.
4. Extracts job title, company name, location, posting date, and job link.
5. Filters jobs that contain "Python" in the title.
6. Saves the filtered job data into CSV and JSON formats.

## How to Run

Install required libraries:

```bash
pip install -r requirements.txt