import customtkinter as ctk
import os
import sys
import ctypes
from tkinter import filedialog, messagebox

# Set appearance mode and color theme
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue") 

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def run_as_admin():
    if is_admin():
        return
    try:
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
        sys.exit()
    except Exception as e:
        messagebox.showerror("Error", f"Failed to elevate privileges: {e}")
        sys.exit()

class SymlinkCreatorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Symlink Creator")
        self.geometry("700x550")
        self.resizable(False, False)

        # Main Layout Configuration
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=0) # Header
        self.grid_rowconfigure(1, weight=0) # Content
        self.grid_rowconfigure(2, weight=1) # Spacer/Status

        # --- Header Section ---
        self.header_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, sticky="ew", pady=(20, 10))
        
        self.title_label = ctk.CTkLabel(
            self.header_frame, 
            text="Symlink Creator", 
            font=ctk.CTkFont(family="Roboto", size=24, weight="bold")
        )
        self.title_label.pack()
        
        self.subtitle_label = ctk.CTkLabel(
            self.header_frame, 
            text="Easily create symbolic links on Windows", 
            text_color="gray70",
            font=ctk.CTkFont(family="Roboto", size=14)
        )
        self.subtitle_label.pack()

        # --- Main Content Frame ---
        self.content_frame = ctk.CTkFrame(self, corner_radius=15)
        self.content_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.content_frame.grid_columnconfigure(1, weight=1)

        # 1. Source Section
        self.create_section_label(self.content_frame, "1. Select Source", row=0)
        
        self.source_entry = ctk.CTkEntry(self.content_frame, placeholder_text="Path to source file or folder...", height=35)
        self.source_entry.grid(row=1, column=0, columnspan=2, padx=20, pady=(5, 10), sticky="ew")
        
        self.source_browse_btn = ctk.CTkButton(self.content_frame, text="Browse Source", command=self.browse_source, height=35, fg_color="#3B8ED0", hover_color="#36719F")
        self.source_browse_btn.grid(row=1, column=2, padx=(0, 20), pady=(5, 10))

        # Divider
        self.create_divider(self.content_frame, row=2)

        # 2. Destination Section
        self.create_section_label(self.content_frame, "2. Select Destination", row=3)

        self.dest_entry = ctk.CTkEntry(self.content_frame, placeholder_text="Parent folder for the link...", height=35)
        self.dest_entry.grid(row=4, column=0, columnspan=2, padx=20, pady=(5, 10), sticky="ew")
        
        self.dest_browse_btn = ctk.CTkButton(self.content_frame, text="Browse Folder", command=self.browse_dest, height=35, fg_color="#3B8ED0", hover_color="#36719F")
        self.dest_browse_btn.grid(row=4, column=2, padx=(0, 20), pady=(5, 10))

        # 3. Name Section
        self.create_section_label(self.content_frame, "3. Name Your Link", row=5)
        
        self.name_entry = ctk.CTkEntry(self.content_frame, placeholder_text="e.g., MyLink", height=35)
        self.name_entry.grid(row=6, column=0, columnspan=3, padx=20, pady=(5, 20), sticky="ew")

        # --- Footer / Action ---
        self.action_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.action_frame.grid(row=2, column=0, padx=20, pady=10, sticky="nsew")
        self.action_frame.grid_columnconfigure(0, weight=1)

        self.create_btn = ctk.CTkButton(
            self.action_frame, 
            text="CREATE SYMBOLIC LINK", 
            command=self.create_symlink, 
            font=ctk.CTkFont(size=16, weight="bold"), 
            height=50,
            fg_color="#1F6AA5",
            hover_color="#144870"
        )
        self.create_btn.pack(fill="x", pady=(10, 20))

        self.status_label = ctk.CTkLabel(self.action_frame, text="Ready", text_color="gray70")
        self.status_label.pack()

    def create_section_label(self, parent, text, row):
        label = ctk.CTkLabel(parent, text=text, font=ctk.CTkFont(size=14, weight="bold"), text_color="#DCE4EE")
        label.grid(row=row, column=0, sticky="w", padx=20, pady=(15, 0))

    def create_divider(self, parent, row):
        frame = ctk.CTkFrame(parent, height=2, fg_color="gray30")
        frame.grid(row=row, column=0, columnspan=3, sticky="ew", padx=20, pady=10)

    def browse_source(self):
        filename = filedialog.askdirectory(title="Select Source Folder")
        if not filename:
             filename = filedialog.askopenfilename(title="Select Source File")

        if filename:
            self.source_entry.delete(0, "end")
            self.source_entry.insert(0, filename)
            self.update_status(f"Selected source: {filename}", "white")
            
            if not self.name_entry.get():
                basename = os.path.basename(filename)
                self.name_entry.delete(0, "end")
                self.name_entry.insert(0, basename)

    def browse_dest(self):
        foldername = filedialog.askdirectory(title="Select Destination Parent Folder")
        if foldername:
            self.dest_entry.delete(0, "end")
            self.dest_entry.insert(0, foldername)
            self.update_status(f"Selected destination: {foldername}", "white")

    def update_status(self, text, color="gray70"):
        self.status_label.configure(text=text, text_color=color)

    def create_symlink(self):
        source = self.source_entry.get()
        dest_folder = self.dest_entry.get()
        link_name = self.name_entry.get()

        if not source or not dest_folder or not link_name:
            self.update_status("Error: All fields are required.", "#FF5555")
            return

        if not os.path.exists(source):
            self.update_status("Error: Source path does not exist.", "#FF5555")
            return
            
        if not os.path.exists(dest_folder):
             self.update_status("Error: Destination folder does not exist.", "#FF5555")
             return

        destination = os.path.join(dest_folder, link_name)

        if os.path.exists(destination):
             self.update_status(f"Error: '{link_name}' already exists in destination.", "#FF5555")
             return

        try:
            is_dir = os.path.isdir(source)
            os.symlink(source, destination, target_is_directory=is_dir)
            self.update_status(f"Success! Created: {destination}", "#55FF55")
            messagebox.showinfo("Success", f"Symlink successfully created at:\n{destination}")
        except OSError as e:
            self.update_status(f"Error: {e}", "#FF5555")
            messagebox.showerror("Error", f"Failed to create symlink.\n{e}")

if __name__ == "__main__":
    if not is_admin():
        run_as_admin()
    else:
        app = SymlinkCreatorApp()
        app.mainloop()
