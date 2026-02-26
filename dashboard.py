from tkinter import*
from PIL import Image,ImageTk 
from category import categoryClass
from supplier import supplierClass
from product import productClass
from billing import billClass
from sales import salesClass
from tkinter import messagebox
import sqlite3
import os
import time

class IMS:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1366x640+0+0")
        self.root.title("Smart Bazaar")
        self.root.config(bg="#ffffff")
    
        #====title====
        self.icon_title=PhotoImage(file="images/logo.png")
        title=Label(self.root,text="Retail Management System",image=self.icon_title,compound=LEFT,font=("times new roman",40,"bold"),bg="#010c48",fg="#ffffff",padx=20).place(x=0,y=0,relwidth=1,height=70)
        
        #===btn_logout===
        btn_logout=Button(self.root,command=self.logout,text="Logout",font=("times new roman",15,"bold"),fg="white",bg="#eb5e34",cursor="hand2").place(x=1180,y=25,height=30,width=80)

        #===clock===
        self.lbl_clock=Label(self.root,text="Welcome to Smart Bazaar\t\t Date:DD-MM-YYY\t\t Time: HH:MM:SS",font=("times new roman",15),bg="#7a7371",fg="#ffffff")
        self.lbl_clock.place(x=0,y=70,relwidth=1,height=30)

        #===left menue===
        self.MenuLogo=Image.open("images/store2.jpg")
        self.MenuLogo=self.MenuLogo.resize((200,200))
        self.MenuLogo=ImageTk.PhotoImage(self.MenuLogo)
        Lmenue=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        Lmenue.place(x=0,y=102,width=200,height=565)
        lbl_Menulogo=Label(Lmenue,image=self.MenuLogo)
        lbl_Menulogo.pack(side=TOP,fill=X)

        lbl_menue=Label(Lmenue,text="Menu",font=("times new roman",20,"bold"),bg="#eb5e34").pack(side=TOP,fill=X)
        btn_billing=Button(Lmenue,text="Billing",command=self.billing,font=("times new roman",15,"bold"),bg="#7a7371",bd=2,cursor="hand2").pack(side=TOP,fill=X)
        btn_supplier=Button(Lmenue,text="Supplier",command=self.supplier,font=("times new roman",15,"bold"),bg="#7a7371",bd=2,cursor="hand2").pack(side=TOP,fill=X)
        btn_category=Button(Lmenue,text="Category",command=self.category,font=("times new roman",15,"bold"),bg="#7a7371",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_product=Button(Lmenue,text="Product",command=self.product,font=("times new roman",15,"bold"),bg="#7a7371",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_sales=Button(Lmenue,text="Sales",command=self.sales,font=("times new roman",15,"bold"),bg="#7a7371",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_exit=Button(Lmenue,command=self.exit,text="Exit",font=("times new roman",15,"bold"),bg="#7a7371",bd=3,cursor="hand2").pack(side=TOP,fill=X)

        #===content===

        '''self.lbl_employee=Label(self.root,text="Total Employee\n[ 0 ]",bg="#2c4c7d",fg="white",font=("times new roman",20,"bold"))
        self.lbl_employee.place(x=300,y=107,height=200,width=200)'''
        self.lbl_supplier=Label(self.root,text="Total Supplier\n[ 0 ]",bg="#2c4c7d",fg="white",font=("times new roman",20,"bold"))
        self.lbl_supplier.place(x=300,y=107,height=200,width=200)
        self.lbl_category=Label(self.root,text="Total Category\n[ 0 ]",bg="#2c4c7d",fg="white",font=("times new roman",20,"bold"))
        self.lbl_category.place(x=600,y=107,height=200,width=200)
        self.lbl_product=Label(self.root,text="Total Product\n[ 0 ]",bg="#2c4c7d",fg="white",font=("times new roman",20,"bold"))
        self.lbl_product.place(x=900,y=107,height=200,width=200)
        self.lbl_sales=Label(self.root,text="Total Sales\n[ 0 ]",bg="#2c4c7d",fg="white",font=("times new roman",20,"bold"))
        self.lbl_sales.place(x=300,y=350,height=200,width=200)
        

        #===footer===
        lbl_foooter=Label(self.root,text="RMS-Retail Management System",font=("times new roman",15),bg="#7a7371",fg="#ffffff").pack(side="bottom",fill=X)
        self.update_content()
#====================================================================================================================================================================


    def billing(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=billClass(self.new_win)
    def supplier(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=supplierClass(self.new_win)
    def category(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=categoryClass(self.new_win)
    def product(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=productClass(self.new_win)
    def sales(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=salesClass(self.new_win)

    def update_content(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:  
            cur.execute("select * from product")
            product=cur.fetchall()
            self.lbl_product.config(text=f"Total Product\n[ {str(len(product))}]")

            cur.execute("select * from supplier")
            supplier=cur.fetchall()
            self.lbl_supplier.config(text=f"Total Supplier\n[ {str(len(supplier))}]")

            cur.execute("select * from category")
            category=cur.fetchall()
            self.lbl_category.config(text=f"Total Category\n[ {str(len(category))}]")

            '''cur.execute("select * from employee")
            employee=cur.fetchall()
            self.lbl_employee.config(text=f"Total Employee\n[ {str(len(employee))}]")'''
            bill=len(os.listdir('bill'))
            self.lbl_sales.config(text=f'Total Sales\n[{str(bill)}]')

            time_=time.strftime("%I:%M:%S")
            date_=time.strftime("%d-%m-%Y")
            self.lbl_clock.config(text=f"Welcome to Smart Bazaar\t\t Date:{str(date_)}\t\t Time:{str(time_)}")
            self.lbl_clock.after(200,self.update_content)

        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)   

    def logout(self):
        self.root.destroy()
        os.system("Python login.py")

    def exit(self):
        self.root.destroy()
        os.system("python login.py")


if __name__=="__main__":    
    root=Tk()
    obj=IMS(root)
    root.mainloop()
