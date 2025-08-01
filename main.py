from tkinter import * 
from tkinter import messagebox
import random 
import string
import pyperclip
import json 
# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_password():
    password.delete(0, END)  # Clear previous password

    letters = string.ascii_letters     # a-z A-Z
    digits = string.digits             # 0-9
    symbols = string.punctuation       # !@#$%^&* etc.

    all_chars = letters + digits + symbols
    password_length = 12  # You can change this to 14/16/etc.

    new_pass = ''.join(random.choice(all_chars) for _ in range(password_length))

    password.insert(0, new_pass)
    pyperclip.copy(new_pass)

# ---------------------------- SAVE PASSWORD ------------------------------- #

def save_pass():
    site_name = website.get().strip().capitalize()
    email_id = email.get().strip()
    r_pass = password.get().strip()
    new_data = {
        site_name : {
            'Email' : email_id ,
            'password' : r_pass ,
        }
    }
    if not site_name or not r_pass or not email_id:
        messagebox.showwarning(title="Oops!", message="Please don't leave any fields empty!")
        return
    else:
        is_ok =messagebox.askokcancel(title=site_name , message='Are you sure that you want to save the credentials shown below?'
                               f'\n Email/website : {email_id}/{site_name}'
                               f'\n Password : {r_pass}')
        if is_ok:
            try:
                with open('pass.json' , 'r') as f:
                    data = json.load(f)
                # Reading the old data 
            except (FileNotFoundError, json.JSONDecodeError):
               with open('pass.json' , 'w') as f:
                   json.dump(new_data , f , indent= 4)
                   messagebox.showinfo(title="Saved", message="Credentials saved successfully!")
               # Updating the old data with new data
            else:
                data.update(new_data)
                with open('pass.json' , 'w') as f:
                # Saving the new data to json file 
                    json.dump(data , f , indent= 4) 
                    messagebox.showinfo(title="Saved", message="Credentials saved successfully!")
            finally:
                website.delete(0 , END)
                password.delete(0 , END)

# ----------------- Search Password --------------------- #
def search_password():
    site_name = website.get().strip().capitalize()
    try:
        with open('pass.json', 'r') as f:
            content = f.read()
            if not content:
                messagebox.showerror(title="Empty File", message="Password file is empty.")
                return
            data = json.loads(content)
    except FileNotFoundError:
        messagebox.showerror(title="Error", message="No data file found.")
        return
    except json.decoder.JSONDecodeError:
        messagebox.showerror(title="Error", message="Corrupted data file. Please fix or delete 'pass.json'.")
        return

    if site_name in data:
        email_id = data[site_name]['Email']
        r_pass = data[site_name]['password']
        messagebox.showinfo(title='Your credentials',
                            message=f"Website : {site_name}\nEmail : {email_id}\nPassword : {r_pass}")
    else:
        messagebox.showwarning(title="Not Found", message=f"No details for {site_name} exists.")

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title('Password manager')
window.config(padx=20, pady=20)

canvas = Canvas(height= 200 , width= 200)
img = PhotoImage(file = 'logo.png')
canvas.create_image(100 , 100 , image=img)
canvas.grid(column= 1 , row= 0)

# Text and other UI components
website_txt = Label(text= "  Website:" , font= ('Arial' , 15 , 'bold'))
website_txt.grid(column= 0 , row= 1)
website = Entry(width= 20)
website.focus()
website.grid(column= 1, row= 1 )

email_txt = Label(text= '  Email/Username:', font= ('Arial' , 15 , 'bold'))
email_txt.grid(column= 0 , row= 2)
email= Entry(width= 40)
email.insert(0 , 'youremail@example.com')
email.grid(column= 1 , row= 2 , columnspan= 2)

password_txt = Label(text= 'Password: ' , font=('Arial' , 15 , 'bold'))
password_txt.grid(column= 0 , row= 3)
password = Entry(width= 20)
password.grid(column= 1 , row= 3 )

generate_pass = Button(text= 'Generate password', width= 15 , command= generate_password)
generate_pass.grid(column=2 , row= 3)

add = Button(text= 'Add' , width= 36 , height= 1 , command= save_pass)
add.grid(column= 1 , row= 4 , columnspan= 2)

search = Button(text='Search' , width=15 , command= search_password)
search.grid(row= 1 , column= 2)

mainloop()