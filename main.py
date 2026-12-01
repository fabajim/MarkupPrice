import tkinter as tk

from PriceMarkupGUI import PriceMarkupApp


def main():
    root = tk.Tk()

    app = PriceMarkupApp(root)

    root.mainloop()

if __name__ == '__main__':
    main()