import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_emails():
    # --- Configuration ---
    sender_email = "example@gmail.com"  # Replace with your Gmail
    app_password = ""  # Replace with your 16-char App Password
    subject = "Subject"  # Email subject
    
    file_path = file_label.cget("text")
    email_body = text_box.get("1.0", tk.END).strip()

    if not file_path or file_path == "No file selected":
        messagebox.showerror("Error", "Please upload an Excel file.")
        return
    if not email_body:
        messagebox.showerror("Error", "Please write a message.")
        return

    try:
        # Load Excel - header=None because addresses start on row 1
        df = pd.read_excel(file_path, header=None)
        email_list = df[0].tolist() # Column 1 (index 0)

        # Connect to Gmail SMTP
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, app_password)

        for recipient in email_list:
            if pd.isna(recipient): continue 
            
            msg = MIMEMultipart()
            msg['From'] = sender_email
            msg['To'] = str(recipient)
            msg['Subject'] = subject
            msg.attach(MIMEText(email_body, 'plain'))
            
            server.send_message(msg)
        
        server.quit()
        messagebox.showinfo("Success", f"Emails sent successfully to {len(email_list)} recipients!")
        
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")

def upload_file():
    file_path = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx *.xls")])
    if file_path:
        file_label.config(text=file_path)

# --- GUI Setup ---
root = tk.Tk()
root.title("Python Auto-Emailer")
root.geometry("400x500")

# File Upload Section
upload_btn = tk.Button(root, text="Upload Excel", command=upload_file)
upload_btn.pack(pady=10)

file_label = tk.Label(root, text="No file selected", fg="gray")
file_label.pack()

# Message Section
tk.Label(root, text="Type your Message:").pack(pady=(20, 0))
text_box = tk.Text(root, height=10, width=40)
text_box.pack(pady=5)

# Send Button
send_btn = tk.Button(root, text="SEND EMAILS", bg="green", fg="white", font=('bold'), command=send_emails)
send_btn.pack(pady=20)

root.mainloop()