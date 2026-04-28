import customtkinter as ctk
from tkinter import filedialog
from pathlib import Path
import shutil
from collections import UserString

class Mstring(UserString):
    def append(self, s):
        self.data += s
    def remove(self, s):
        self.data = self.data.replace(s, "")

def folder_select():
    global folder_path
    folder_path=filedialog.askdirectory()
    if folder_path:
        string_var.set(f'Selected path: {folder_path}')

def extension():
    global extension_value
    if extension_checkbox_var.get()==1:
        extension_value=True

def folder():
    global folder_value
    if folder_checkbox_var.get()==1:
        folder_value=True


def organizer():
    root=Path(folder_path)
    if folder_checkbox_var.get()=='True':
        all_files=[f for f in root.rglob('*') if f.is_file() and f.name != Path(__file__).name]
    else:
        all_files=[f for f in root.iterdir() if f.is_file() and f.name != Path(__file__).name]
    if len(all_files) > 100:
        from tkinter import messagebox
        response = messagebox.askyesno("Insurance Check", f"This folder contains {len(all_files)} files. Proceed?")
        if not response:
            return
    for f in all_files:
        if f.suffix:
            folder_name_obj = Mstring(f.suffix)
            folder_name_obj.remove(".")
            folder_name_obj.append(' Files')
            target_folder_name = str(folder_name_obj).capitalize()
        else:
            if extension_checkbox_var.get() == "True":
                target_folder_name = "No Extension"
            else:
                continue
        new_folder = root / target_folder_name
        new_folder.mkdir(exist_ok=True)
        try:
            shutil.move(str(f), str(new_folder / f.name))
        except Exception:
            pass
    if folder_checkbox_var.get() == "True":
        for d in sorted(root.rglob('*'), key=lambda x: len(str(x)), reverse=True):
            if d.is_dir():
                try:
                    if not any(d.iterdir()):
                        d.rmdir()
                except OSError:
                    pass

extension_value=0
folder_value=0

app=ctk.CTk()

app.title('Test app')
app.geometry("475x425")
app.grid_columnconfigure(0, weight=1)

folder_checkbox_var=ctk.StringVar(value='0')
extension_checkbox_var=ctk.StringVar(value='0')
string_var=ctk.StringVar(value='Nothing for now~')

label1=ctk.CTkLabel(master=app,text='')
label1.grid(row=0)

label2=ctk.CTkLabel(master=app,text="Select a folder to organize it's contents.")
label2.grid(row=1)

folder_select_frame=ctk.CTkFrame(app)
folder_select_frame.grid(row=2,sticky='ew')
folder_select_frame.grid_columnconfigure(1,weight=1)
folder_select_frame.grid_columnconfigure(0,weight=0)

folder_label=ctk.CTkLabel(
    master=folder_select_frame,
    textvariable=string_var)
folder_label.grid(row=0,column=0,sticky="ew",padx=20)

folder_button=ctk.CTkButton(
    master=folder_select_frame,
    width=20,
    height=10,
    command=folder_select,
    text='Select Folder',
    corner_radius=3)
folder_button.grid(row=0,column=1,padx=20,sticky='e')

organize_button=ctk.CTkButton(
    master=app,
    width=40,
    height=10,
    command=organizer,
    text='Organize by suffix')
organize_button.grid(row=3,column=0,padx=20, pady=20,sticky='ew')

label3=ctk.CTkLabel(master=app,text='')
label3.grid(row=4,ipady=2)

checkbox_frame=ctk.CTkFrame(app,border_width=1)
checkbox_frame.grid(row=5,sticky='',pady=10)
checkbox_frame.grid_columnconfigure((0,4),weight=1)
checkbox_frame.grid_columnconfigure(2,weight=1)

exclude_folder_checkbox=ctk.CTkCheckBox(
    master=checkbox_frame,
    text='Include Folders',
    onvalue='True',
    offvalue='False',
    variable=folder_checkbox_var,
    command=folder)
exclude_folder_checkbox.grid(row=0,column=1,sticky='ew',pady=10,padx=20)

exclude_extension_checkbox=ctk.CTkCheckBox(
    master=checkbox_frame,
    text='Include Extension-less Files',
    onvalue='True',
    offvalue='False',
    variable=extension_checkbox_var,
    command=extension)
exclude_extension_checkbox.grid(row=0,column=2,sticky='ew',pady=10,padx=20)

label4=ctk.CTkLabel(master=app,text='*The Folder Checkbox deletes the folders afterwards.')
label4.grid(row=6)



app.mainloop()