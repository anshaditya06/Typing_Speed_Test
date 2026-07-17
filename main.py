import customtkinter as ctk
import random
import time

# ---------- App Config ----------
ctk.set_appearance_mode("dark")       # "dark", "light", or "system"
ctk.set_default_color_theme("blue")   # built-in theme, can customize later

# ---------- Sample Sentences ----------
SENTENCES = [
    "The quick brown fox jumps over the lazy dog.",
    "Practice makes perfect when learning to type fast.",
    "Python is a versatile language used for many applications.",
    "Success is the sum of small efforts repeated daily.",
    "A journey of a thousand miles begins with a single step.",
    "Typing quickly and accurately takes consistent practice.",
    "The early bird catches the worm every single morning.",
    "Simplicity is the ultimate form of sophistication.",
    "Focus on progress, not perfection, and results will follow.",
    "Good code is its own best documentation most of the time.",
]

TEST_DURATION = 60  # seconds


class TypingSpeedApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Typing Speed Test")
        self.geometry("700x500")
        self.resizable(False, False)

        # Typing test state
        self.target_text = ""
        self.start_time = None
        self.timer_running = False
        self.time_remaining = TEST_DURATION
        self.timer_job = None  # handle for .after() so we can cancel it

        self.build_home_screen()

    def build_home_screen(self):
        # Clear any existing widgets (useful later when switching screens)
        for widget in self.winfo_children():
            widget.destroy()

        # Container frame for consistent padding
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.pack(expand=True, fill="both", padx=40, pady=40)

        # Title
        title_label = ctk.CTkLabel(
            container,
            text="Typing Speed Test",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title_label.pack(pady=(60, 10))

        # Subtitle
        subtitle_label = ctk.CTkLabel(
            container,
            text="Test how fast and accurately you can type",
            font=ctk.CTkFont(size=14),
            text_color="gray"
        )
        subtitle_label.pack(pady=(0, 40))

        # Stats summary (placeholder for now — will pull from SQLite later)
        stats_frame = ctk.CTkFrame(container, corner_radius=10)
        stats_frame.pack(pady=(0, 40), padx=20, fill="x")

        best_wpm_label = ctk.CTkLabel(
            stats_frame,
            text="Best WPM: --",
            font=ctk.CTkFont(size=14)
        )
        best_wpm_label.pack(side="left", expand=True, pady=15)

        tests_taken_label = ctk.CTkLabel(
            stats_frame,
            text="Tests Taken: --",
            font=ctk.CTkFont(size=14)
        )
        tests_taken_label.pack(side="left", expand=True, pady=15)

        # Start button
        start_button = ctk.CTkButton(
            container,
            text="Start Test",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=50,
            width=200,
            corner_radius=8,
            command=self.start_test
        )
        start_button.pack(pady=20)

    def start_test(self):
        self.build_typing_test_screen()

    # ---------- Typing Test Screen ----------
    def build_typing_test_screen(self):
        for widget in self.winfo_children():
            widget.destroy()

        # Reset state for a fresh test
        self.target_text = random.choice(SENTENCES)
        self.start_time = None
        self.timer_running = False
        self.time_remaining = TEST_DURATION

        container = ctk.CTkFrame(self, fg_color="transparent")
        container.pack(expand=True, fill="both", padx=40, pady=30)

        # Top bar: timer
        top_bar = ctk.CTkFrame(container, fg_color="transparent")
        top_bar.pack(fill="x", pady=(0, 20))

        self.timer_label = ctk.CTkLabel(
            top_bar,
            text=f"Time Left: {self.time_remaining}s",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.timer_label.pack(side="left")

        # Target sentence display (read-only, with color tags)
        self.target_box = ctk.CTkTextbox(
            container,
            height=100,
            font=ctk.CTkFont(family="Courier", size=18),
            wrap="word",
            activate_scrollbars=False
        )
        self.target_box.pack(fill="x", pady=(0, 20))
        self.target_box.insert("1.0", self.target_text)
        self.target_box.configure(state="disabled")  # read-only

        # Configure color tags for feedback
        self.target_box.tag_config("correct", foreground="#4CAF50")   # green
        self.target_box.tag_config("incorrect", foreground="#F44336")  # red

        # Input entry
        self.input_entry = ctk.CTkEntry(
            container,
            font=ctk.CTkFont(family="Courier", size=16),
            height=45,
            placeholder_text="Start typing here..."
        )
        self.input_entry.pack(fill="x", pady=(0, 20))
        self.input_entry.bind("<KeyRelease>", self.on_key_release)
        self.input_entry.focus()

        # Back button
        back_button = ctk.CTkButton(
            container,
            text="Back to Home",
            fg_color="transparent",
            border_width=1,
            command=self.build_home_screen
        )
        back_button.pack(pady=(10, 0))

    def on_key_release(self, event):
        typed_text = self.input_entry.get()

        # Start the timer on the first keystroke
        if not self.timer_running and len(typed_text) > 0:
            self.timer_running = True
            self.start_time = time.time()
            self.countdown()

        self.update_target_colors(typed_text)

        # End test early if the full sentence is typed
        if typed_text == self.target_text:
            self.finish_test()

    def update_target_colors(self, typed_text):
        self.target_box.configure(state="normal")  # unlock to edit tags
        self.target_box.tag_remove("correct", "1.0", "end")
        self.target_box.tag_remove("incorrect", "1.0", "end")

        for i, char in enumerate(typed_text):
            if i >= len(self.target_text):
                break  # ignore extra typed characters beyond target length

            start_index = f"1.{i}"
            end_index = f"1.{i + 1}"

            if char == self.target_text[i]:
                self.target_box.tag_add("correct", start_index, end_index)
            else:
                self.target_box.tag_add("incorrect", start_index, end_index)

        self.target_box.configure(state="disabled")  # lock again

    def countdown(self):
        if self.time_remaining > 0 and self.timer_running:
            self.timer_label.configure(text=f"Time Left: {self.time_remaining}s")
            self.time_remaining -= 1
            self.timer_job = self.after(1000, self.countdown)
        elif self.timer_running:
            self.finish_test()

    def finish_test(self):
        self.timer_running = False
        if self.timer_job:
            self.after_cancel(self.timer_job)

        typed_text = self.input_entry.get()
        elapsed_seconds = time.time() - self.start_time if self.start_time else 1
        elapsed_minutes = max(elapsed_seconds / 60, 1 / 60)  # avoid divide-by-zero

        # WPM = (characters typed / 5) / minutes elapsed  [standard formula]
        words_typed = len(typed_text) / 5
        wpm = round(words_typed / elapsed_minutes)

        correct_chars = sum(
            1 for i, char in enumerate(typed_text)
            if i < len(self.target_text) and char == self.target_text[i]
        )
        accuracy = round((correct_chars / len(typed_text)) * 100) if typed_text else 0
        errors = len(typed_text) - correct_chars

        self.input_entry.configure(state="disabled")

        # Store results so the results screen can access them
        self.last_wpm = wpm
        self.last_accuracy = accuracy
        self.last_errors = errors

        self.build_results_screen()

    # ---------- Results Screen ----------
    def build_results_screen(self):
        for widget in self.winfo_children():
            widget.destroy()

        container = ctk.CTkFrame(self, fg_color="transparent")
        container.pack(expand=True, fill="both", padx=40, pady=40)

        title_label = ctk.CTkLabel(
            container,
            text="Test Complete!",
            font=ctk.CTkFont(size=30, weight="bold")
        )
        title_label.pack(pady=(40, 30))

        # Stats card
        stats_frame = ctk.CTkFrame(container, corner_radius=10)
        stats_frame.pack(pady=(0, 40), padx=20, fill="x")

        self.build_stat_row(stats_frame, "Words Per Minute", f"{self.last_wpm}")
        self.build_stat_row(stats_frame, "Accuracy", f"{self.last_accuracy}%")
        self.build_stat_row(stats_frame, "Errors", f"{self.last_errors}", is_last=True)

        # Buttons
        button_row = ctk.CTkFrame(container, fg_color="transparent")
        button_row.pack(pady=10)

        try_again_button = ctk.CTkButton(
            button_row,
            text="Try Again",
            font=ctk.CTkFont(size=15, weight="bold"),
            height=45,
            width=160,
            corner_radius=8,
            command=self.build_typing_test_screen
        )
        try_again_button.pack(side="left", padx=10)

        home_button = ctk.CTkButton(
            button_row,
            text="Home",
            font=ctk.CTkFont(size=15),
            height=45,
            width=160,
            corner_radius=8,
            fg_color="transparent",
            border_width=1,
            command=self.build_home_screen
        )
        home_button.pack(side="left", padx=10)

    def build_stat_row(self, parent, label_text, value_text, is_last=False):
        row = ctk.CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", padx=20, pady=(15, 0 if is_last else 15))

        label = ctk.CTkLabel(
            row,
            text=label_text,
            font=ctk.CTkFont(size=15),
            text_color="gray"
        )
        label.pack(side="left")

        value = ctk.CTkLabel(
            row,
            text=value_text,
            font=ctk.CTkFont(size=15, weight="bold")
        )
        value.pack(side="right")

        if not is_last:
            separator = ctk.CTkFrame(parent, height=1, fg_color="gray30")
            separator.pack(fill="x", padx=20, pady=(15, 0))


if __name__ == "__main__":
    app = TypingSpeedApp()
    app.mainloop()