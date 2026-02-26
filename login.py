from tkinter import*
import os
from tkinter import messagebox
import sqlite3
class login_sys:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1366x640+0+0")
        self.root.title("Smart Bazaar")
        self.root.config(bg="#0c1d3b")
        self.root.focus_force()
    
    #========login frame======
        self.empid=StringVar()
        self.password=StringVar()

        login_frame=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        login_frame.place(x=450,y=90,width=350,height=430)

        lbl_title=Label(login_frame,text="Login System",font=("times new roman",30,"bold"),bg="white")
        lbl_title.place(x=0,y=30,relwidth=1)

        lbl_user=Label(login_frame,text="User Id:",font=("times new roman",14),bg="white").place(x=50,y=100)
        txt_user=Entry(login_frame,textvariable=self.empid,font=("times new roman",18,"bold"),bd=2,bg="lightgray").place(x=50,y=130)
        lbl_pass=Label(login_frame,text="Password:",font=("times new roman",14),bg="white").place(x=50,y=180)
        txt_pass=Entry(login_frame,show="*",textvariable=self.password,font=("times new roman",18,"bold"),bd=2,bg="lightgray").place(x=50,y=210)

        btn_login=Button(login_frame,command=self.login,text="Log In",font=("times new roman",18,"bold"),bg="#347dc7",cursor="hand2",activebackground="white",activeforeground="white").place(x=50,y=280,width=250,height=35)

      
    def login(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:  
            if self.empid.get()=="" or self.password.get()=="":
                messagebox.showerror('Error',"All fields are required",parent=self.root)
            else:
                cur.execute("select utype from employee where eid=? and pass=?",(self.empid.get(),self.password.get()))
                user=cur.fetchone()
                if user==None:
                    messagebox.showerror('Error',"Invalid USERNAME/PASSWORD",parent=self.root)
                else:
                    #print(user)
                    if user[0]=="Admin":
                        self.root.destroy()
                        os.system("python dashboard.py")
                    
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)   

   

if __name__=="__main__":    
    root=Tk()
    obj=login_sys(root)
    root.mainloop()