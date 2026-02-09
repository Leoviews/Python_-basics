from tkinter import *

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

# Canvas with Image
canvas = Canvas(width=200, height=200)
lock_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=lock_img)
canvas.lock_img = lock_img  # Prevent garbage collection
canvas.grid(column=1, row=0)

# Labels
website_label = Label(text="Website:")
website_label.grid(column=0, row=1, padx=5, pady=5)

email_username_label = Label(text="Email/Username:")
email_username_label.grid(column=0, row=2, padx=5, pady=5)

password_label = Label(text="Password:")
password_label.grid(column=0, row=3, padx=5, pady=5)

# Entries
website_input = Entry(width=35)
website_input.grid(column=1, row=1, columnspan=2, sticky="w", padx=5, pady=5)

email_username_input = Entry(width=35)
email_username_input.grid(column=1, row=2, columnspan=2, sticky="w", padx=5, pady=5)

password_input = Entry(width=21)
password_input.grid(column=1, row=3, sticky="w", padx=5, pady=5)

# Buttons
generate_password = Button(text="Generate Password")
generate_password.grid(column=2, row=3, sticky="w", padx=5)

add_button = Button(text="Add", width=36)
add_button.grid(column=1, row=4,sticky="w", columnspan=2, pady=5)

window.mainloop()
