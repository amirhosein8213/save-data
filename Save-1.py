from tkinter import *
from tkinter import ttk , messagebox , font , simpledialog
import mysql.connector

win = Tk()
win.geometry("800x500")
win.title("Save Data ")

lb_name = Label(win , text="Name:" ,font=("tahoma" , 12))
lb_name.place(x= 10 , y= 30)

lb_family = Label(win , text="Family:" ,font=("tahoma" , 12))
lb_family.place(x= 10 , y= 60)

en_name = Entry(win ,font=("tahoma" , 12))
en_name.place(x= 70 , y= 30)


en_family = Entry(win ,font=("tahoma" , 12))
en_family.place(x= 70 , y= 60)


lb_gender = Label(win , text="Gender:" ,font=("tahoma" , 12))
lb_gender.place(x= 10 , y=100)



var = StringVar(value="Man")

r1 = Radiobutton(win , text="Man" ,font=("tahoma" , 12) , value="Man" , variable=var )
r1.place(x= 80 , y= 100)

r2 = Radiobutton(win , text="Woman" ,font=("tahoma" , 12) , value="Woman" , variable=var )
r2.place(x= 180 , y= 100)



lb_age = Label(win , text="Age:" ,font=("tahoma" , 12))
lb_age.place(x= 10 , y= 140)


combo_age = ttk.Combobox(win , values= list(range(1,101)) ,font=("tahoma" , 12) , width=17 , state="readonly",
                         justify="center" )
combo_age.place(x= 70 , y= 140)


lb_height = Label(win , text="Height:" ,font=("tahoma" , 12))
lb_height.place(x= 10 , y= 200)



Height = Scale(win , from_=80 , to=220 , orient="horizontal",font=("tahoma" , 12) , length=170,resolution=5)
Height.place(x= 70 , y= 180)


lb_address= Label(win , text="Address:" ,font=("tahoma" , 12))
lb_address.place(x= 10 , y= 230)


adderss = Text(win , height=8, width=18,font=("tahoma" , 12))
adderss.place(x= 80 , y= 230)




def savedata():
    if en_name.get() and en_family.get():
        data = (en_name.get(), en_family.get() , var.get() , combo_age.get() , Height.get() , adderss.get("1.0" , END))
        try:
            sql='insert into users(name,family,gender,age,height,address) values(%s,%s,%s,%s,%s,%s)'
            mycursor.execute(sql,data)
            myconnection.commit()
        except:
            lb_state.config(text='connection error',foreground='red')
        else:
            lb_state.config(text='connected',foreground='green')
    
    else:


        messagebox.showwarning("خطا" , "لطفا اطلاعات را کامل کنید")



bt_save = Button(win  , text="Save Data"  ,font=("tahoma" , 8) , background="green" , foreground="white" ,relief="groove"  , width=35, command=savedata)
bt_save.place(x= 20 , y= 390)



lb_state= Label(win , text="Ready !" ,font=("tahoma" , 12))
lb_state.place(x= 10 , y= 470)


users_list = Listbox(win  , height=17, width=57 ,font=("tahoma" , 12))
users_list.place(x= 260 , y=30)


try :
    myconnection=mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='test'
    )
    mycursor=myconnection.cursor()
except:
    lb_state.config(text='connection error',foreground='red')
else:
      lb_state.config(text='connected',foreground='green')


def showusers():
    mycursor.execute('select * from users')
    users_list.delete(0,END)
    for x in mycursor:
        users_list.insert(END,x)


bt_show=Button(win,text='show data',background='blue',width=35,command=showusers)
bt_show.place(x=250,y=390)

def delet():
    id=simpledialog.askinteger('delet','enter an id')
    if id:
        try:
            mycursor.execute('delet from users where id=%s',(id,))
            myconnection.commit()

        except:
            lb_state.config(text='users not deleted',foreground='red')

        else:
            lb_address.config(text=f"user {id}deoleted",foreground='green')
        finally:
            showusers()

bt_delete=Button(win,text='delete',background='red',width=35,command=showusers)
bt_delete.place(x=530,y=390)
mainloop()