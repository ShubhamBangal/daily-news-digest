import tkinter as tk
from tkinter import ttk
import webbrowser
from datetime import datetime
from news_summary_bot import get_news


def open_link(url):
    webbrowser.open_new(url)


def refresh_news():
    articles = get_news()
    display_news(articles)


def display_news(articles):
    for widget in news_frame.winfo_children():
        widget.destroy()

    if not articles:
        tk.Label(
            news_frame,
            text="⚠ No news available. Check API key or network.",
            font=("Arial", 12),
            fg="red"
        ).pack(anchor="w", pady=5)
        return

    for i, article in enumerate(articles, start=1):
        tk.Label(
            news_frame,
            text=f"{i}. {article['title']}",
            font=("Arial", 12, "bold"),
            wraplength=520,
            justify="left"
        ).pack(anchor="w", pady=(8, 0))

        tk.Label(
            news_frame,
            text=article["summary"],
            font=("Arial", 10),
            fg="gray",
            wraplength=520,
            justify="left"
        ).pack(anchor="w", padx=15)

        link = tk.Label(
            news_frame,
            text="Read more",
            font=("Arial", 10, "underline"),
            fg="blue",
            cursor="hand2"
        )
        link.pack(anchor="w", padx=15, pady=(0, 8))
        link.bind("<Button-1>", lambda e, url=article["url"]: open_link(url))


# ---------- Main Window ----------
root = tk.Tk()
root.title("Daily News Digest 📰")
root.geometry("620x520")

# Header
header = tk.Frame(root)
header.pack(fill="x", pady=10)
tk.Label(header, text="📰 Daily News Digest", font=("Arial", 16, "bold")).pack(side="left", padx=10)
tk.Label(header, text=datetime.now().strftime("%B %d, %Y"), font=("Arial", 12), fg="gray").pack(side="right", padx=10)

# Scrollable News Area
container = ttk.Frame(root)
canvas = tk.Canvas(container, height=380)
scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
news_frame = ttk.Frame(canvas)

news_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
canvas.create_window((0, 0), window=news_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

container.pack(fill="both", expand=True)
canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Refresh Button
tk.Button(root, text="🔄 Refresh News", font=("Arial", 12), command=refresh_news).pack(pady=10)

# Initial load
refresh_news()

root.mainloop()
