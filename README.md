
# Inventory Markup Calculator

A Python desktop application built with Tkinter to simplify inventory pricing by calculating selling prices from purchase invoice costs and markup percentages.

## Overview

This project originally started as a command-line application designed to calculate selling prices for purchased inventory. After using it in a work environment, I expanded it into a graphical desktop application using Python and Tkinter.

The application was developed to make the process of determining selling prices faster and more convenient when reviewing incoming inventory invoices. Instead of manually calculating markup prices for each item, users can enter the purchase price and markup percentage to quickly determine the appropriate selling price.

This project demonstrates the development of a practical business utility, from an initial command-line implementation to a GUI-based desktop application.

## Features

- Calculate selling prices based on purchase cost and markup percentage.
- Quickly determine markup amounts.
- User-friendly graphical interface built with Tkinter.
- Input validation to help prevent invalid calculations.
- Clear and organized input fields.
- Real-world application for inventory pricing workflows.

## Technologies Used

- **Python** – Application logic and calculations.
- **Tkinter / ttk** – Desktop graphical user interface.
- **Decimal** – Accurate financial calculations.

## Demo

[![App Demo](https://img.youtube.com/vi/RMxEmKzjkGg/hqdefault.jpg)](https://youtu.be/RMxEmKzjkGg) 

## Project Structure

```text
InventoryMarkupCalculator/
|
├── legacy/
│   ├── COMMENTS.txt
│   └── priceMarkup.py
|
├── calculations/
│   ├── __init__.py
│   ├── Calculate.py
│   └── Parser.py
│
├── MarkupPriceGUI/
│   ├── __init__.py
│   └── PriceMarkup.py
|
├── main.py
|
├── README.md
└── .gitignore
```

## Installation

### Prerequisites

- Python 3.10 or newer.
- Tkinter (included with most standard Python installations).

### Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/MarkupPrice.git

cd MarkupPrice
```

### Run the application

```bash
python main.py
```

## How It Works

The application calculates a selling price per unit using the purchase cost and desired markup percentage. The cost per unit is also displayed.

**Markup Formula:**

```text
Selling Price = (Purchase Cost / Units) × (Markup Percentage / 100) + (Purchase Cost / Units)
```

**Example:**

| Purchase Cost | Units | Markup | Unit Cost | Selling Price |
|---:|---:|---:|---:|---:|
| $10.00 | 10 lb | 25% | $1.00/lb | $1.25/lb |
| $25.00 | 100 pieces | 35% | $0.25/piece | $0.34/piece |
| $100.00 | 70 lb | 50% | $1.43/lb | $2.14/lb |


## Future Improvements

Potential enhancements include:

- Export calculated prices to CSV.
- Save and retrieve previous calculations.
- Package the application as a standalone executable.
