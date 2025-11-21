import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
from app.converter import MediaConverter

class MediaConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("NeuroConvert - Media Converter")
        self.root.geometry("800x600")
        self.root.configure(bg='#0f1116')
        
        # Initialize variables
        self.input_path = ""
        self.output_path = ""
        self.converter = MediaConverter()
        
        self.setup_ui()
    
    def setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg='#1a1f29', height=80)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="NEUROCONVERT", 
                             font=("Arial", 20, "bold"), fg='#00ff99', bg='#1a1f29')
        title_label.pack(pady=20)
        
        subtitle_label = tk.Label(header_frame, text="Advanced Media Format Converter", 
                                 font=("Arial", 10), fg='#666666', bg='#1a1f29')
        subtitle_label.pack()
        
        # Main content
        content_frame = tk.Frame(self.root, bg='#0f1116')
        content_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Input section
        input_frame = tk.LabelFrame(content_frame, text="Input", bg='#161a21', fg='#00ff99', 
                                 font=("Arial", 12), bd=2)
        input_frame.pack(fill='x', pady=(0, 10))
        
        self.input_entry = tk.Entry(input_frame, width=50, font=("Arial", 12), 
                                  bg='#222831', fg='#ffffff', insertbackground='#00ff99',
                                  relief='flat', highlightthickness=1, highlightcolor='#00ff99')
        self.input_entry.pack(side='left', padx=10, pady=10, fill='x', expand=True)
        
        browse_btn = tk.Button(input_frame, text="Browse", command=self.browse_file,
                              bg='#00ff99', fg='#0f1116', font=("Arial", 10, "bold"),
                              activebackground='#00cc77', activeforeground='#0f1116',
                              relief='flat', bd=0, padx=20, pady=5)
        browse_btn.pack(side='right', padx=10, pady=10)
        
        # Output section
        output_frame = tk.LabelFrame(content_frame, text="Output", bg='#161a21', fg='#00ff99', 
                                  font=("Arial", 12), bd=2)
        output_frame.pack(fill='x', pady=(0, 10))
        
        self.output_entry = tk.Entry(output_frame, width=50, font=("Arial", 12), 
                                   bg='#222831', fg='#ffffff', insertbackground='#00ff99',
                                   relief='flat', highlightthickness=1, highlightcolor='#00ff99')
        self.output_entry.pack(side='left', padx=10, pady=10, fill='x', expand=True)
        
        output_browse_btn = tk.Button(output_frame, text="Browse", command=self.browse_output,
                                    bg='#00ff99', fg='#0f1116', font=("Arial", 10, "bold"),
                                    activebackground='#00cc77', activeforeground='#0f1116',
                                    relief='flat', bd=0, padx=20, pady=5)
        output_browse_btn.pack(side='right', padx=10, pady=10)
        
        # Format selection
        format_frame = tk.LabelFrame(content_frame, text="Conversion Settings", bg='#161a21', 
                                   fg='#00ff99', font=("Arial", 12), bd=2)
        format_frame.pack(fill='x', pady=(0, 10))
        
        tk.Label(format_frame, text="Output Format:", bg='#161a21', fg='#ffffff', 
                font=("Arial", 10)).pack(side='left', padx=10, pady=10)
        
        self.format_var = tk.StringVar(value="mp4")
        format_options = ["mp4", "avi", "mov", "mkv", "jpg", "png", "webp", "gif"]
        format_menu = ttk.Combobox(format_frame, textvariable=self.format_var, 
                                 values=format_options, state="readonly", width=10)
        format_menu.pack(side='left', padx=10, pady=10)
        format_menu.configure(style='Custom.TCombobox')
        
        # Convert button
        convert_frame = tk.Frame(content_frame, bg='#0f1116')
        convert_frame.pack(fill='x', pady=20)
        
        self.convert_btn = tk.Button(convert_frame, text="CONVERT", command=self.convert,
                                   bg='#0066ff', fg='#ffffff', font=("Arial", 14, "bold"),
                                   activebackground='#0055cc', activeforeground='#ffffff',
                                   relief='flat', bd=0, height=2)
        self.convert_btn.pack(fill='x')
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready to convert media files")
        status_bar = tk.Label(self.root, textvariable=self.status_var, 
                            bg='#1a1f29', fg='#666666', font=("Arial", 9))
        status_bar.pack(side='bottom', fill='x')
    
    def browse_file(self):
        file_path = filedialog.askopenfilename(
            title="Select input file",
            filetypes=[
                ("All supported files", "*.jpg *.jpeg *.png *.gif *.bmp *.tiff *.mp4 *.avi *.mov *.mkv *.wmv"),
                ("Image files", "*.jpg *.jpeg *.png *.gif *.bmp *.tiff"),
                ("Video files", "*.mp4 *.avi *.mov *.mkv *.wmv"),
                ("All files", "*.*")
            ]
        )
        if file_path:
            self.input_path = file_path
            self.input_entry.delete(0, tk.END)
            self.input_entry.insert(0, file_path)
            
            # Suggest output path
            if not self.output_path:
                base_name = os.path.splitext(os.path.basename(file_path))[0]
                default_output = os.path.join(os.path.dirname(file_path), f"{base_name}_converted")
                self.output_path = default_output
                self.output_entry.delete(0, tk.END)
                self.output_entry.insert(0, default_output)
    
    def browse_output(self):
        if self.input_path:
            initial_dir = os.path.dirname(self.input_path)
            file_ext = self.format_var.get()
            file_path = filedialog.asksaveasfilename(
                title="Select output file",
                initialdir=initial_dir,
                initialfile=os.path.basename(self.output_path),
                defaultextension=f".{file_ext}",
                filetypes=[
                    (f"{file_ext.upper()} files", f"*.{file_ext}"),
                    ("All files", "*.*")
                ]
            )
        else:
            file_path = filedialog.asksaveasfilename(
                title="Select output file",
                defaultextension=f".{self.format_var.get()}",
                filetypes=[
                    (f"{self.format_var.get().upper()} files", f"*.{self.format_var.get()}"),
                    ("All files", "*.*")
                ]
            )
        
        if file_path:
            self.output_path = file_path
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, file_path)
    
    def convert(self):
        if not self.input_path:
            messagebox.showerror("Error", "Please select an input file")
            return
        
        if not self.output_path:
            messagebox.showerror("Error", "Please specify an output path")
            return
        
        input_ext = os.path.splitext(self.input_path)[1].lower()[1:]
        output_ext = self.format_var.get().lower()
        
        # Check if conversion is needed
        if input_ext == output_ext and os.path.dirname(self.input_path) == os.path.dirname(self.output_path):
            if messagebox.askyesno("Confirm", "Input and output formats are the same. Do you want to proceed with copy?"):
                try:
                    import shutil
                    shutil.copy2(self.input_path, self.output_path)
                    messagebox.showinfo("Success", f"File copied successfully to:\n{self.output_path}")
                    self.status_var.set(f"Copy completed: {os.path.basename(self.output_path)}")
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to copy file:\n{str(e)}")
            return
        
        # Perform actual conversion based on file type
        self.status_var.set(f"Converting {os.path.basename(self.input_path)} to {output_ext.upper()}...")
        self.root.update()
        
        try:
            self.perform_conversion(input_ext, output_ext)
        except Exception as e:
            messagebox.showerror("Error", f"Conversion failed:\n{str(e)}")
            self.status_var.set("Ready to convert media files")
            import traceback
            traceback.print_exc()
    
    def perform_conversion(self, input_ext, output_ext):
        try:
            # Determine if we're converting an image or video
            if self.converter.is_image(self.input_path):
                # Handle image conversion
                final_output_path = self.converter.convert_image(
                    self.input_path, 
                    self.output_path, 
                    output_ext
                )
                self.conversion_complete(final_output_path)
                
            elif self.converter.is_video(self.input_path):
                # Handle video conversion
                final_output_path = self.converter.convert_video(
                    self.input_path, 
                    self.output_path, 
                    output_ext
                )
                self.conversion_complete(final_output_path)
            else:
                messagebox.showerror("Error", "Unsupported file type")
                self.status_var.set("Ready to convert media files")
                
        except Exception as e:
            messagebox.showerror("Error", f"Conversion failed:\n{str(e)}")
            self.status_var.set("Ready to convert media files")
            import traceback
            traceback.print_exc()
    
    def conversion_complete(self, final_output_path):
        messagebox.showinfo("Success", f"Conversion completed successfully!\nSaved as: {final_output_path}")
        self.status_var.set(f"Conversion completed: {os.path.basename(final_output_path)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = MediaConverterApp(root)
    root.mainloop()