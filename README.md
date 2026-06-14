# 📖 Personal Diary Application

A simple yet practical **command-line diary application** built with Python. This project allows users to create personal diaries, record thoughts with automatic timestamps, search entries using keywords, and track application activity through logging.

Designed as a learning project, it demonstrates core Python concepts such as file handling, object-oriented programming, exception handling, and logging.

---

## ✨ Features

* 📝 Create a new diary
* 📂 Open an existing diary
* 💭 Add thoughts and notes
* 🕒 Automatic timestamping for every entry
* 📖 View all saved diary entries
* 🔍 Search entries using keywords
* 📋 Logging system for debugging and activity tracking
* ⚠️ Error handling for invalid inputs and missing files

---

## 📁 Project Structure

```text
project/
│
├── diary.py
├── handler.py
├── diary_entries.log
├── handler_class.log
└── README.md
```

---

## 🚀 How It Works

### 1. Create a New Diary

Users can create a new diary by providing a file name. The application automatically creates the diary file if it does not already exist.

### 2. Add Thoughts

Thoughts and notes can be added at any time. Each entry is automatically saved with the current date and time.

**Example Entry:**

```text
Today I learned about logging. - 12/06/2026, 15:32:10
```

### 3. View Entries

Users can display all previously saved diary entries directly from the command line.

### 4. Search Entries

The application allows users to search diary entries using keywords, making it easy to find specific thoughts or notes.

### 5. Logging

The project uses Python's built-in `logging` module to:

* Track user actions
* Record file operations
* Capture errors and warnings
* Simplify debugging and troubleshooting

---

## 🛠️ Technologies Used

* **Python**
* **File Handling**
* **Object-Oriented Programming (OOP)**
* **Logging**
* **Exception Handling**
* **Datetime Module**

---

## 🎯 Future Improvements

Potential enhancements for future versions include:

* Edit existing diary entries
* Delete diary entries
* Password-protected diaries
* Export entries to PDF
* Tag-based searching
* GUI version using Tkinter or PyQt

---

## 📚 Lessons Learned

This project helped me gain hands-on experience with:

* File handling and data persistence
* Organizing code across multiple modules
* Designing and using classes
* Implementing exception handling
* Building search functionality
* Using logging effectively for debugging and monitoring

One of the biggest takeaways from this project was understanding the practical value of **logging** and how it can significantly reduce debugging time.

---

## 👨‍💻 Author

**Deva Nadhan**

Built as a personal learning project to strengthen Python programming skills and explore fundamental software development practices.

---

⭐ If you found this project interesting, feel free to explore the code, suggest improvements, or use it as inspiration for your own Python projects.
