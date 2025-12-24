import math

def ceil(x):
    return math.ceil(x)

def main():
    print("\n📖 Reading Time Calculator (21-Day Planning Mode)")
    print("Type 'done' as book name to stop.")
    print("⚠️ Planning limit: 21 total reading days\n")
    print("-" * 75)

    output_file = "log.txt"
    total_days_planned = 0
    MAX_DAYS = 21

    # ---- GLOBAL READING PARAMETERS (ASKED ONCE) ----
    wpm = int(input("Reading speed (WPM): "))
    comprehension = int(input("Comprehension (%): ")) / 100

    session_length = int(input("Session length (min): "))
    short_break = int(input("Short break (min): "))
    sessions_before_long = int(input("Sessions before long break: "))
    long_break = int(input("Long break (min): "))

    # ---- WRITE HEADER ONCE ----
    with open(output_file, "a", encoding="utf-8") as f:
        if f.tell() == 0:
            f.write("Name\tWords\tTotal_Time(hr)\tDays\n")

    # ---- MAIN LOOP ----
    while True:
        print(f"\n📅 Days planned so far: {total_days_planned}/{MAX_DAYS}")

        book_name = input("📚 Enter book name: ").strip()
        if book_name.lower() == "done":
            print("\n✅ Planning ended by user. Results saved.")
            break

        # ---- WORD ESTIMATION ----
        line = int(input("Words in 1st 2 lines (total): "))
        lines_per_page = int(input("Lines per page: "))
        pages = int(input("Number of pages: "))

        avg_words_per_line = ceil(line / 2)
        words_per_page = ceil(avg_words_per_line * lines_per_page)
        total_words = ceil(words_per_page * pages)

        # ---- TIME CALCULATION ----
        base_minutes = ceil(total_words / wpm)
        base_hours = ceil(base_minutes / 60)

        adjusted_hours = ceil(base_hours * (1 + (1 - comprehension)))
        total_reading_minutes = adjusted_hours * 60

        sessions = ceil(total_reading_minutes / session_length)
        long_breaks = (sessions - 1) // sessions_before_long
        short_breaks = (sessions - 1) - long_breaks

        total_minutes = ceil(
            sessions * session_length +
            short_breaks * short_break +
            long_breaks * long_break
        )

        total_hours = ceil(total_minutes / 60)
        days_needed = ceil(total_hours / 7)

        # ---- CHECK DAY LIMIT ----
        if total_days_planned + days_needed > MAX_DAYS:
            print("\n⚠️ WARNING!")
            print(f"Adding '{book_name}' would exceed the 21-day limit.")
            print(f"Needed: {days_needed} days | Available: {MAX_DAYS - total_days_planned} days")
            print("❌ Session terminated.\n")
            break

        total_days_planned += days_needed

        # ---- DISPLAY ----
        print("\n📊 Book Added")
        print("-" * 35)
        print(f"Book: {book_name}")
        print(f"Estimated words: {total_words}")
        print(f"Total time: {total_hours} hours")
        print(f"Days needed: {days_needed}")
        print(f"Total planned days: {total_days_planned}/{MAX_DAYS}")

        # ---- SAVE TABULAR DATA ----
        with open(output_file, "a", encoding="utf-8") as f:
            f.write(f"{book_name}\t{total_words}\t{total_hours}\t{days_needed}\n")

    print("\n📁 Final plan saved to log.txt\n")

if __name__ == "__main__":
    main()
