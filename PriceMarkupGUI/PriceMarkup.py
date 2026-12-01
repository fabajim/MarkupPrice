import tkinter as tk
from tkinter import ttk, messagebox

from Calculations import parse_decimal, calculate_markup_price


class PriceMarkupApp:

    def __init__(self, root):
        self.root = root

        self.root.title("Price Markup")
        self.root.geometry("550x450")
        
        self.style = ttk.Style()

        self.style.configure(
            "Title.TLabel",
            font=("Arial", 18)
        )

        self.style.configure(
            "TLabelframe.Label",
            font=("Arial", 10, "bold")
        )

        self.style.configure(
            "Main.TLabel",
            font=("Arial", 14)
        )

        self.style.configure(
            "OutPut.TLabel",
            font=("Arial", 14, "bold")
        )

        self.style.configure(
            "Custom.TEntry",
            padding=5
        )

        self.style.configure(
            "TButton",
            font=("Arial", 14)
        )

        self.create_widgets()


    def create_widgets(self):
        label = ttk.Label(
            self.root, 
            text="Calculate Markup Price",
            style="Title.TLabel"
        )
        label.pack()

        main_frame = ttk.Frame(self.root)
        main_frame.pack()

        # Widgets to get product data
        product_info_frame = ttk.LabelFrame(
            main_frame,
            text="Product Info",
            style="TLabelframe"
        )
        product_info_frame.grid(row=0, column=0, sticky="news", padx=20, pady=10)

        purchase_price_label = ttk.Label(
            product_info_frame,
            text="Purchase Price",
            style="Main.TLabel"
        )
        purchase_price_label.grid(row=0, column=0)

        units_label = ttk.Label(
            product_info_frame, 
            text="Units or Weight",
            style="Main.TLabel"
        )
        units_label.grid(row=0, column=1)

        self.purchase_price_entry = ttk.Entry(
            product_info_frame,
            font=("Arial", 12),
            style="Custom.TEntry"
        )
        self.purchase_price_entry.grid(row=1, column=0)

        self.units_entry = ttk.Entry(
            product_info_frame,
            font=("Arial", 12),
            style="Custom.TEntry"
        )
        self.units_entry.grid(row=1, column=1)

        for widget in product_info_frame.winfo_children():
            widget.grid_configure(padx=10, pady=5)

        # widget to get markup percent
        markup_percent_frame = ttk.LabelFrame(
            main_frame,
            text="Markup Percent",
            #style="TLabelframe"
        )
        markup_percent_frame.grid(
            row=1, 
            column=0, 
            sticky="news",
            padx=20, 
            pady=10
        )

        markup_percent_label = ttk.Label(
            markup_percent_frame,
            text="Enter Percent Markup",
            style="Main.TLabel"
        )
        markup_percent_label.grid(row=0, column=0)

        self.markup_percent_entry = ttk.Entry(
            markup_percent_frame,
            font=("Arial", 12),
            style="Custom.TEntry"
        )
        self.markup_percent_entry.insert(-1, '35')
        self.markup_percent_entry.grid(row=0, column=1, padx=10, pady=5)

        # submit button for calculation
        calculate_button = ttk.Button(
            main_frame, 
            text="Calculate",
            command=self.calculate
        )
        calculate_button.grid(row=2, column=0, sticky="news", padx=20, pady=10)

        # widget to display output result
        output_frame = ttk.LabelFrame(
            main_frame,
            text="Calculated Price",
            #style="TLabelframe"
        )
        output_frame.grid(row=4, column=0, sticky="news", padx=10, pady=15)

        self.cost_label_result = ttk.Label(
            output_frame,
            text="Product unit cost: ",
            style="OutPut.TLabel"
        )
        self.cost_label_result.grid(row=0, column=0, sticky="W")

        self.markup_label_result = ttk.Label(
            output_frame,
            text="Markup Sell Price:",
            style="OutPut.TLabel"
        )
        self.markup_label_result.grid(row=1, column=0, sticky="W")


    def calculate(self):
        try:
            cost = parse_decimal(self.purchase_price_entry.get())
            unit_type = parse_decimal(self.units_entry.get())
            markup = parse_decimal(self.markup_percent_entry.get())

            result_cost, result_markup = calculate_markup_price(cost, unit_type, markup)

            self.cost_label_result.config(
                text=f"Product unit cost: ${result_cost}"
            )

            self.markup_label_result.config(
                text=f"Markup Sell Price: ${result_markup}"
            )

        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))