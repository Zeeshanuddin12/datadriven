import tkinter as tk
from tkinter import ttk, messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO

API_KEY = "5206618e43976ecc80ae00e0a9d24de2"
BASE_URL = "https://api.themoviedb.org/3"
IMAGE_URL = "https://image.tmdb.org/t/p/w500"

class MovieApp:
    def __init__(self, king):
        self.king = king
        self.king.title("CINEMA KING")
        self.king.geometry("1200x750")
        self.king.configure(bg="#020617")

        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TButton",
                        font=("Segoe UI", 11, "bold"),
                        padding=10,
                        background="#2563EB",
                        foreground="white")

        style.map("TButton",
                  background=[("active", "#1D4ED8")])

        self.sidebar = tk.Frame(king, bg="#0F172A", width=230)
        self.sidebar.pack(side="left", fill="y")

        self.main = tk.Frame(king, bg="#020617")
        self.main.pack(side="right", fill="both", expand=True)

        self.header = tk.Frame(self.main, bg="#0F172A", height=70)
        self.header.pack(fill="x")

        tk.Label(self.header,
                 text="🎬 CINEMA KING MOVIE HUB",
                 font=("Segoe UI", 20, "bold"),
                 fg="#F8FAFC",
                 bg="#0F172A").pack(pady=18)

        self.container = tk.Frame(self.main, bg="#020617")
        self.container.pack(fill="both", expand=True, padx=20, pady=20)

        self.home_frame = tk.Frame(self.container, bg="#020617")
        self.search_frame = tk.Frame(self.container, bg="#020617")
        self.popular_frame = tk.Frame(self.container, bg="#020617")
        self.top_frame = tk.Frame(self.container, bg="#020617")
        self.detail_frame = tk.Frame(self.container, bg="#020617")

        for f in (self.home_frame, self.search_frame, self.popular_frame, self.top_frame, self.detail_frame):
            f.place(relwidth=1, relheight=1)

        self.build_sidebar()
        self.build_home()
        self.build_search()
        self.build_popular()
        self.build_top()
        self.build_detail()

        self.show_frame(self.home_frame)

    def show_frame(self, frame):
        frame.tkraise()

    def section_title(self, parent, text):
        return tk.Label(parent,
                        text=text,
                        font=("Segoe UI", 22, "bold"),
                        fg="#F8FAFC",
                        bg="#020617")

    def build_sidebar(self):
        tk.Label(self.sidebar,
                 text="MENU",
                 font=("Segoe UI", 14, "bold"),
                 fg="#E5E7EB",
                 bg="#0F172A").pack(pady=20)

        ttk.Button(self.sidebar, text="🏠 Home",
                   command=lambda: self.show_frame(self.home_frame),
                   width=22).pack(pady=6)

        ttk.Button(self.sidebar, text="🔍 Search",
                   command=lambda: self.show_frame(self.search_frame),
                   width=22).pack(pady=6)

        ttk.Button(self.sidebar, text="🔥 Popular",
                   command=lambda: [self.load_popular(), self.show_frame(self.popular_frame)],
                   width=22).pack(pady=6)

        ttk.Button(self.sidebar, text="⭐ Top Rated",
                   command=lambda: [self.load_top(), self.show_frame(self.top_frame)],
                   width=22).pack(pady=6)

        ttk.Button(self.sidebar, text="ℹ️ Instructions",
                   command=self.show_instructions,
                   width=22).pack(pady=6)

        ttk.Button(self.sidebar, text="❌ Exit",
                   command=self.king.quit,
                   width=22).pack(pady=6)

    def build_home(self):
        self.section_title(self.home_frame, "Welcome to Cinema King").pack(pady=25)

        card = tk.Frame(self.home_frame, bg="#0F172A", padx=30, pady=30)
        card.pack(pady=40)

        tk.Label(card,
                 text="Discover Movies. Explore Ratings. Watch Trends.",
                 font=("Segoe UI", 14),
                 fg="#E5E7EB",
                 bg="#0F172A").pack()

    def build_search(self):
        self.section_title(self.search_frame, "Search Movies").pack(pady=10)

        self.search_entry = ttk.Entry(self.search_frame, width=70, font=("Segoe UI", 12))
        self.search_entry.pack(pady=10)

        ttk.Button(self.search_frame, text="Search", command=self.search_movie).pack(pady=6)

        self.search_results = tk.Listbox(self.search_frame,
                                         width=95,
                                         height=16,
                                         bg="#111827",
                                         fg="white",
                                         font=("Segoe UI", 11))
        self.search_results.pack(pady=10)
        self.search_results.bind("<<ListboxSelect>>", self.open_selected_movie)

    def build_popular(self):
        self.section_title(self.popular_frame, "Popular Movies").pack(pady=10)

        self.popular_list = tk.Listbox(self.popular_frame,
                                       width=95,
                                       height=18,
                                       bg="#111827",
                                       fg="white",
                                       font=("Segoe UI", 11))
        self.popular_list.pack(pady=10)
        self.popular_list.bind("<<ListboxSelect>>", self.open_popular_movie)

    def build_top(self):
        self.section_title(self.top_frame, "Top Rated Movies").pack(pady=10)

        self.top_list = tk.Listbox(self.top_frame,
                                   width=95,
                                   height=18,
                                   bg="#111827",
                                   fg="white",
                                   font=("Segoe UI", 11))
        self.top_list.pack(pady=10)
        self.top_list.bind("<<ListboxSelect>>", self.open_top_movie)

    def build_detail(self):
        self.poster_label = tk.Label(self.detail_frame, bg="#020617")
        self.poster_label.pack(pady=10)

        self.title_lbl = tk.Label(self.detail_frame,
                                  text="",
                                  font=("Segoe UI", 18, "bold"),
                                  fg="#F8FAFC",
                                  bg="#020617")
        self.title_lbl.pack(pady=5)

        self.info_lbl = tk.Label(self.detail_frame,
                                 text="",
                                 font=("Segoe UI", 12),
                                 fg="#E5E7EB",
                                 bg="#020617")
        self.info_lbl.pack(pady=5)

        self.overview_text = tk.Text(self.detail_frame,
                                     height=6,
                                     width=95,
                                     bg="#111827",
                                     fg="white",
                                     font=("Segoe UI", 11))
        self.overview_text.pack(pady=5)

    def search_movie(self):
        query = self.search_entry.get().strip()
        if not query:
            messagebox.showerror("Error", "Please enter a movie name")
            return

        url = f"{BASE_URL}/search/movie?api_key={API_KEY}&query={query}"
        r = requests.get(url).json()

        self.search_results.delete(0, tk.END)
        self.search_data = r.get("results", [])

        for m in self.search_data[:15]:
            year = m.get("release_date", "N/A")[:4] if m.get("release_date") else "N/A"
            self.search_results.insert(tk.END, f"{m['title']} ({year})")

    def load_popular(self):
        url = f"{BASE_URL}/movie/popular?api_key={API_KEY}"
        r = requests.get(url).json()
        self.popular_data = r.get("results", [])

        self.popular_list.delete(0, tk.END)
        for m in self.popular_data[:20]:
            self.popular_list.insert(tk.END, m["title"])

    def load_top(self):
        url = f"{BASE_URL}/movie/top_rated?api_key={API_KEY}"
        r = requests.get(url).json()
        self.top_data = r.get("results", [])

        self.top_list.delete(0, tk.END)
        for m in self.top_data[:20]:
            self.top_list.insert(tk.END, m["title"])

    def open_selected_movie(self, event):
        if not self.search_results.curselection():
            return
        index = self.search_results.curselection()[0]
        movie = self.search_data[index]
        self.show_movie_details(movie)

    def open_popular_movie(self, event):
        if not self.popular_list.curselection():
            return
        index = self.popular_list.curselection()[0]
        movie = self.popular_data[index]
        self.show_movie_details(movie)

    def open_top_movie(self, event):
        if not self.top_list.curselection():
            return
        index = self.top_list.curselection()[0]
        movie = self.top_data[index]
        self.show_movie_details(movie)

    def show_movie_details(self, movie):
        self.show_frame(self.detail_frame)

        title = movie.get("title", "Unknown")
        date = movie.get("release_date", "N/A")
        rating = movie.get("vote_average", "N/A")
        overview = movie.get("overview", "No description available")

        self.title_lbl.config(text=title)
        self.info_lbl.config(text=f"Release: {date}   |   Rating: {rating}/10 ⭐")

        self.overview_text.delete("1.0", tk.END)
        self.overview_text.insert(tk.END, overview)

        poster_path = movie.get("poster_path")
        if poster_path:
            img_url = IMAGE_URL + poster_path
            img_data = requests.get(img_url).content
            img = Image.open(BytesIO(img_data))
            img = img.resize((300, 450))
            self.poster = ImageTk.PhotoImage(img)
            self.poster_label.config(image=self.poster)
        else:
            self.poster_label.config(image="")

    def show_instructions(self):
        messagebox.showinfo(
            "How to Use",
            "• Use Search to find movies.\n"
            "• Click Popular to see trending films.\n"
            "• Click Top Rated for best movies.\n"
            "• Click any movie to see poster and details."
        )

if __name__ == "__main__":
    king = tk.Tk()
    app = MovieApp(king)
    king.mainloop()
