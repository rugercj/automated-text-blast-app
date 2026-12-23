# Automated Bulk SMS & Text-Blasting Desktop Application

A desktop automation tool built with **Python** and **Kivy** that eliminates manual copy-pasting by sending personalized, high-volume SMS outreach campaigns directly from structured contact lists.

---

## 🎯 The Problem vs. The Solution
* **The Problem:** Sending promotional updates, appointment reminders, or customer outreach messages manually one by one takes hours, leads to human typos, and makes it easy to accidentally message the same contact twice.
* **The Solution:** A lightweight desktop application that imports contact lists, validates phone numbers, dynamically personalizes message templates, and dispatches bulk SMS requests automatically with real-time delivery logging.

---

## ✨ Key Features
* **Bulk Contact Import:** Load recipient lists directly from CSV/Excel spreadsheets or paste raw number lists.
* **Automatic Number Formatting & Validation:** Cleans whitespace, validates digit length, and standardizes country prefixes before sending to prevent API/gateway rejections.
* **Dynamic Message Personalization:** Supports custom variables (e.g., `{name}`, `{company}`) so every recipient gets a tailored message.
* **Rate-Limiting & Queue Control:** Configurable delay intervals between messages to prevent carrier throttling and ensure reliable delivery.
* **Real-Time Status Logs:** Displays live sent, pending, and failed statuses inside the UI for easy troubleshooting and audit tracking.

---

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Desktop UI Framework:** Kivy
* **Data Handling:** Python `csv` / `pandas`
* **Integration:** REST API / SMS Gateway Integration *(update with your specific gateway or GSM modem setup)*

---
