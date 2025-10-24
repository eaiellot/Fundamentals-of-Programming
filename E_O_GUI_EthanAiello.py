#Ethan Aiello
#12/7/2024

import tkinter as tk
from tkinter import ttk, messagebox 
import locale



class CheckerFrame(ttk.Frame):
    def __init__(self, parent):
        ttk.Frame.__init__(self, parent, padding="10 10 10 10")
        self.pack(fill=tk.BOTH, expand=True)

        self.message = ""  # to hold error messages

        # Set locale
        locale.setlocale(locale.LC_ALL, 'en_US')

        # Define string variable for the entry field
        self.number = tk.StringVar()

        # Create a label, an entry field, and a button
        ttk.Label(self, text="Enter a Number:").grid(
            column=0, row=0, sticky=tk.E)
        ttk.Entry(self, width=25, textvariable=self.number).grid(
            column=1, row=0)
        ttk.Button(self, text="Check", command=self.check).grid(
            column=2, row=0)
        
        # Add padding to all child components
        for child in self.winfo_children():
            child.grid_configure(padx=5, pady=3)

    
    def check(self): #function for checking if even or odd
        self.message = ""
        self.numberentered = self.get_int(
        self.number.get(), "Enter a Number")
        
      

        
        if self.numberentered % 2 == 0: #checks the remainder. i found this in a previous chapter
                messagebox.showinfo("Even", "You entered an EVEN number")
        else:
                messagebox.showinfo("Odd", "You entered an ODD number")


    def get_int(self, val, fieldName):
        try:
            return int(val)
        except ValueError:
            self.message += f"{fieldName} must be a valid whole number.\n"
            
if __name__ == "__main__":
    root = tk.Tk() #makes gui
    root.title("Even or Odd Checker")
    CheckerFrame(root)         
    root.mainloop()
