#import tkinter for creating GUI App
import tkinter as tk

from tkinter import filedialog,messagebox

#main window code
root= tk.Tk()
root.title("SimpleText Editor")
root.geometry("800x600")

#create a text area
text = tk.Text(
     root,
     wrap =tk.WORD,
     font = ("Helvetica",12)
     )

text.pack(expand=True,fill=tk.BOTH)
#main logic starts now

#Function-1 to create a new file 
def new_file():
    text.delete(1.0,tk.END)

#function-2 open a new file
def open_file():
    #open file dialog
    file_path= filedialog.askopenfilename(
    defaultextension=".txt",
    filetypes=[("Text Files","*.txt")]    
    )

    if file_path:
        #open file
        with open(file_path,"r") as file:
            text.delete(1.0,tk.END)
            text.insert(tk.END, file.read())
#function-3 save the file
def save_file():
    #open save file dailog
    file_path= filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text File","*.txt")]
           )
    if file_path:
        with open(file_path,"r") as file:
            file.write(text.get(1.0,tk.END))

    messagebox.showinfo("info","file saved successfully")
#Create menu
 
menu=tk.Menu(root)
root.config(menu=menu)
file_menu=tk.Menu(menu)

#new,open ,file save,exit
menu.add_cascade(label="File",menu=file_menu)

file_menu.add_command(label="New",command=new_file)
file_menu.add_command(label="Open",command=open_file)
file_menu.add_command(label="Save",command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit",command=root.quit)



#start and keep the window open
root.mainloop()