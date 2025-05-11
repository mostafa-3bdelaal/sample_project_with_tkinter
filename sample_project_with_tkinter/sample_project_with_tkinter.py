# from tkinter import*
# from tkinter import messagebox

# def data_base():
#     user='mostafa'
#     _password='123'
#     return user, _password

# def log():
#     user, _password = data_base()
#     enter_user=enter_u.get()
#     enter_password=enter_p.get()
    
#     if enter_user == user and enter_password == _password: 
#         messagebox.showinfo ("Login Successful")
    
#     else: 
#         messagebox.showerror ('Login Failed')

# root=Tk();
# root.title('login')
# root.geometry("500x400+200+200")
# frame=Frame(root)

# s=Label(frame,text='username',font=('arial',10,'bold'))
# s.grid(row=0,column=0)

# enter_u=Entry(frame)
# enter_u.grid(row=0,column=1)

# password=Label(frame,text='password',font=('arial',10,'bold'))
# password.grid(row=1,column=0)

# enter_p=Entry(frame,show='*')
# enter_p.grid(row=1,column=1)

# btn=Button(frame,text='login',command=log)
# btn.grid(row=2,column=1,columnspan=2)

# frame.place(anchor='center',x=250,y=200)
# root.mainloop()

################################################################
################################################################

# from tkinter import*
# from tkinter import ttk

# root=Tk()
# root.title('Data Entry From')
# root.geometry('470x340+500+100')

# ##title
# title=Label(root,text='Data Entry From',font='arial 20 bold')
# title.grid(row=0,column=1, columnspan=3)

# ##First Name
# fname=Label(root,text='First Name',font='arial 10 bold')
# fname.grid(row=1,column=0,padx=5,sticky='w')

# enter_fname=Entry(root,width=20)
# enter_fname.grid(row=1,column=1)

# ##Last Name
# lname=Label(root,text="     Last Name",font='arial 10 bold')
# lname.grid(row=1,column=2, padx=5,pady=5)

# enter_lname=Entry(root,width=20)
# enter_lname.grid(row=1,column=3)

# ##Birth
# day=Label(root,text='Day',font='arial 10 bold')
# day.grid(row=2,column=0)

# day_chooice=ttk.Combobox(root,width=10,value=list(range(1,32)))
# day_chooice.grid(row=2,column=1,padx=5,sticky='w')


# month=Label(root,text='Month',font='arial 10 bold')
# month.grid(row=2,column=2)

# month_chooice=ttk.Combobox(root,width=10,value=list(range(1,13)))
# month_chooice.grid(row=2,column=3,padx=5,sticky='w')


# year=Label(root,text='Year',font='arial 10 bold')
# year.grid(row=2,column=4)

# year_chooice=ttk.Combobox(root,width=10,value=list(range(2025,1950,-1)))
# year_chooice.grid(row=2,column=5,padx=5,sticky='w')


# ##Gender
# gender=Label(root,text="Gender",font='arial 10 bold')
# gender.grid(row=3,column=0,padx=5,sticky='w')

# gender_=StringVar()
# gender_.set('none')

# male=Radiobutton(root,text="Male",font='arial 10 bold',variable=gender_,value='Male')
# male.grid(row=3,column=1, padx=5)

# female=Radiobutton(root,text="Female",font='arial 10 bold',variable=gender_,value='Female')
# female.grid(row=3,column=2, padx=5,sticky='w')

# ##Country
# country=Label(root,text="Country",font='arial 10 bold')
# country.grid(row=4,column=0,padx=5,sticky='w')

# country_choices=ttk.Combobox(root,width=20,values=['Egypt','Palasten','Morocco','Syria','Saudi Arabia'])
# country_choices.grid(row=4,column=1, pady=5, columnspan=3,sticky='we')

# ##Address
# address=Label(root,text="Address",font='arial 10 bold')
# address.grid(row=5,column=0)

# address_entry=Text(root,width=20,height=5)
# address_entry.grid(row=5,column=1, pady=5, columnspan=3,sticky='we')

# root.mainloop()

