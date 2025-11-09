"""
TASK 1: WEB SCRAPING (CodeAlpha) – GUI Version (Final)
Author: Your Name
Description:
    GUI-based Web Scraping app using Tkinter + BeautifulSoup.
    Scrapes book data (title, price, rating) from https://books.toscrape.com
    Displays first 5 results and allows opening the full dataset.
"""

import tkinter as tk
from tkinter import messagebox, scrolledtext
import requests
from bs4 import BeautifulSoup
import csv
import time
import threading
import pandas as pd
import os
import webbrowser

# ---------------- CONFIG ----------------
BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
OUTPUT_FILE = "books_dataset.csv"

# ---------------- SCRAPER FUNCTION ----------------
def start_scraping():
    # Run scraping in a separate thread to keep GUI responsive
    thread = threading.Thread(target=scrape_books)
    thread.start()

def scrape_books():
    try:
        text_box.delete(1.0, tk.END)
        text_box.insert(tk.END, "🚀 Starting Web Scraping...\n")
        text_box.update()

        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Title", "Price", "Rating"])

            for page in range(1, 51):
                url = BASE_URL.format(page)
                text_box.insert(tk.END, f"🔍 Scraping Page {page}...\n")
                text_box.update()

                response = requests.get(url)
                if response.status_code != 200:
                    text_box.insert(tk.END, f"⚠️ Page {page} not found. Stopping.\n")
                    break

                soup = BeautifulSoup(response.text, "html.parser")
                books = soup.find_all("article", class_="product_pod")

                for book in books:
                    title = book.h3.a["title"]
                    price = book.find("p", class_="price_color").text.strip()
                    rating = book.p["class"][1]
                    writer.writerow([title, price, rating])

                time.sleep(0.5)

        text_box.insert(tk.END, "\n✅ Web Scraping Complete!\n")
        text_box.insert(tk.END, f"📁 Data saved to '{OUTPUT_FILE}'\n")
        messagebox.showinfo("Task Complete", f"Data saved to '{OUTPUT_FILE}'")

        # Display first 5 results
        show_sample_data()

    except Exception as e:
        messagebox.showerror("Error", str(e))

def show_sample_data():
    """Display first 5 rows of the CSV in GUI"""
    if not os.path.exists(OUTPUT_FILE):
        messagebox.showwarning("No File", "Dataset not found yet!")
        return
    data = pd.read_csv(OUTPUT_FILE)
    sample = data.head(5)
    text_box.insert(tk.END, "\n📊 First 5 Books Scraped:\n")
    text_box.insert(tk.END, "-"*60 + "\n")
    for i, row in sample.iterrows():
        text_box.insert(tk.END, f"{i+1}. {row['Title']} | {row['Price']} | {row['Rating']}\n")
    text_box.insert(tk.END, "-"*60 + "\n")

def open_dataset():
    """Open the dataset file in default CSV viewer"""
    if os.path.exists(OUTPUT_FILE):
        webbrowser.open(os.path.abspath(OUTPUT_FILE))
    else:
        messagebox.showwarning("No Dataset Found", "Please run scraping first to generate the dataset.")

# ---------------- GUI DESIGN ----------------
root = tk.Tk()
root.title("CodeAlpha Task 1: Web Scraping")
root.geometry("700x580")
root.resizable(False, False)

title_label = tk.Label(root, text="CodeAlpha - Task 1: Web Scraping", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

desc_label = tk.Label(root, text="Scrape book details (Title, Price, Rating) from BooksToScrape.com", font=("Arial", 10))
desc_label.pack(pady=5)

frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

start_button = tk.Button(frame_buttons, text="Start Scraping", font=("Arial", 12, "bold"),
                         bg="#4CAF50", fg="white", width=15, command=start_scraping)
start_button.grid(row=0, column=0, padx=10)

view_button = tk.Button(frame_buttons, text="View Dataset", font=("Arial", 12, "bold"),
                        bg="#2196F3", fg="white", width=15, command=open_dataset)
view_button.grid(row=0, column=1, padx=10)

text_box = scrolledtext.ScrolledText(root, width=80, height=22, font=("Courier", 9))
text_box.pack(padx=10, pady=10)

footer_label = tk.Label(root, text="© CodeAlpha Internship | Developed by Your Name", font=("Arial", 8))
footer_label.pack(side=tk.BOTTOM, pady=5)

root.mainloop()
