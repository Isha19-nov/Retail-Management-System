from tkinter import*
from PIL import Image,ImageTk 
import sqlite3
from tkinter import ttk,messagebox
import time
import tempfile
import os
class billClass:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1366x640+0+0")
        self.root.title("Smart Bazaar")
        self.root.config(bg="#ffffff")
        self.cart_list=[]
        self.check_print=0
        #====title====
        self.icon_title=PhotoImage(file="images/logo.png")
        title=Label(self.root,text="Retail Management System",image=self.icon_title,compound=LEFT,font=("times new roman",40,"bold"),bg="#010c48",fg="#ffffff",padx=20).place(x=0,y=0,relwidth=1,height=70)
        #===btn_logout===
        #btn_logout=Button(self.root,command=self.logout,text="Logout",font=("times new roman",15,"bold"),fg="white",bg="#eb5e34",cursor="hand2").place(x=1180,y=25,height=30,width=80)

        #===clock===
        self.lbl_clock=Label(self.root,text="Welcome to Smart Bazaar\t\t Date:DD-MM-YYY\t\t Time: HH:MM:SS",font=("times new roman",15),bg="#7a7371",fg="#ffffff")
        self.lbl_clock.place(x=0,y=70,relwidth=1,height=30)
        #====product_Frame===
       
        
        productframe1=Frame(self.root,bd=4,relief=RIDGE,bg="white")
        productframe1.place(x=10,y=110,width=410,height=520)

        ptitle=Label(productframe1,text="All Products",font=("times new roman",18,"bold"),bg="#262626",fg="white").pack(side=TOP,fill=X)
        #====product search frame======
        self.var_search=StringVar()
        productframe2=Frame(productframe1,bd=4,relief=RIDGE,bg="white")
        productframe2.place(x=2,y=42,width=398,height=90)

        lbl_search=Label(productframe2,text="Search product | By Name",font=("times new roman",14,"bold"),bg="white",fg="green").place(x=2,y=5)

        lbl_name=Label(productframe2,text="Product Name",font=("times new roman",12,"bold"),bg="white").place(x=5,y=45)
        txt_search=Entry(productframe2,textvariable=self.var_search,font=("times new roman",12,),bg="lightyellow").place(x=125,y=47,width=150,height=22)
        btn_search=Button(productframe2,command=self.search,text="search",font=("times new roman",12),bg="#2196f3",fg="white",cursor="hand2").place(x=280,y=45,width=100,height=25)
        btn_show_all=Button(productframe2,command=self.show,text="Show All",font=("times new roman",12),bg="#083531",fg="white",cursor="hand2").place(x=285,y=10,width=100,height=25)

        #========product details frame========
        productframe3=Frame(productframe1,bd=2,relief=RIDGE)
        productframe3.place(x=2,y=140,width=398,height=360)
        scrolly=Scrollbar(productframe3,orient=VERTICAL)
        scrollx=Scrollbar(productframe3,orient=HORIZONTAL)
        self.productTable=ttk.Treeview(productframe3,columns=("pid","name","price","qty","status"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.productTable.xview)
        scrolly.config(command=self.productTable.yview)
        
        self.productTable.heading("pid",text="Pid")
        self.productTable.heading("name",text="Name")
        self.productTable.heading("price",text="Price")
        self.productTable.heading("qty",text="Qty")
        self.productTable.heading("status",text="Status")
    
        self.productTable["show"]="headings"

        self.productTable.column("pid",width=40)
        self.productTable.column("name",width=100)
        self.productTable.column("price",width=100)
        self.productTable.column("qty",width=40)
        self.productTable.column("status",width=80)
        self.productTable.pack(fill=BOTH,expand=1)
        self.productTable.bind("<ButtonRelease-1>",self.get_data)
        #self.show()
        lbl_note=Label(productframe1,text="Note: 'Enter 0 Quantity to Remove Product from Cart'",font=("times new roman",10),bg="white",fg="red").pack(side=BOTTOM,fill=X)
        #================CustomerFrame===========
        self.var_cname=StringVar()
        self.var_contact=StringVar()
        Customerframe=Frame(self.root,bd=4,relief=RIDGE,bg="white")
        Customerframe.place(x=420,y=110,width=500,height=75)

        ctitle=Label(Customerframe,text="Customer Details",font=("times new roman",14,"bold"),bg="gray",fg="black").pack(side=TOP,fill=X)
        lbl_name1=Label(Customerframe,text="Name:",font=("times new roman",12),bg="white").place(x=5,y=38)
        txt_name=Entry(Customerframe,textvariable=self.var_cname,font=("times new roman",12),bg="lightyellow").place(x=60,y=37,width=150)

        lbl_contact=Label(Customerframe,text="Contact No:",font=("times new roman",12),bg="white").place(x=240,y=38)
        txt_contact=Entry(Customerframe,textvariable=self.var_contact,font=("times new roman",12),bg="lightyellow").place(x=330,y=35,width=150)
        #====cal cart frame======
        cal_cart_frame=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        cal_cart_frame.place(x=420,y=190,width=500,height=340)

        #====calculator frame======
        self.var_cal_input=StringVar()
        cal_frame=Frame(cal_cart_frame,bd=9,relief=RIDGE,bg="white")
        cal_frame.place(x=5,y=10,width=270,height=320)

        txt_cal_input=Entry(cal_frame,textvariable=self.var_cal_input,font=("times new roman",12),width=29,bd=10,relief=GROOVE,state="readonly",justify=RIGHT)
        txt_cal_input.grid(row=0,columnspan=4)

        btn_7=Button(cal_frame,text="7",command=lambda:self.get_input(7),font=("times new roman",15,"bold"),bd=5,width=4,pady=10,cursor="hand2").grid(row=1,column=0)
        btn_8=Button(cal_frame,text="8",command=lambda:self.get_input(8),font=("times new roman",15,"bold"),bd=5,width=4,pady=10,cursor="hand2").grid(row=1,column=1)
        btn_9=Button(cal_frame,text="9",command=lambda:self.get_input(9),font=("times new roman",15,"bold"),bd=5,width=4,pady=10,cursor="hand2").grid(row=1,column=2)
        btn_sum=Button(cal_frame,text="+",command=lambda:self.get_input("+"),font=("times new roman",15,"bold"),bd=5,width=4,pady=10,cursor="hand2").grid(row=1,column=3)

        btn_4=Button(cal_frame,text="4",command=lambda:self.get_input(4),font=("times new roman",15,"bold"),bd=5,width=4,pady=10,cursor="hand2").grid(row=2,column=0)
        btn_5=Button(cal_frame,text="5",command=lambda:self.get_input(5),font=("times new roman",15,"bold"),bd=5,width=4,pady=10,cursor="hand2").grid(row=2,column=1)
        btn_6=Button(cal_frame,text="6",command=lambda:self.get_input(6),font=("times new roman",15,"bold"),bd=5,width=4,pady=10,cursor="hand2").grid(row=2,column=2)
        btn_sub=Button(cal_frame,text="-",command=lambda:self.get_input("-"),font=("times new roman",15,"bold"),bd=5,width=4,pady=10,cursor="hand2").grid(row=2,column=3)

        btn_1=Button(cal_frame,text="1",command=lambda:self.get_input(1),font=("times new roman",15,"bold"),bd=5,width=4,pady=10,cursor="hand2").grid(row=3,column=0)
        btn_2=Button(cal_frame,text="2",command=lambda:self.get_input(2),font=("times new roman",15,"bold"),bd=5,width=4,pady=10,cursor="hand2").grid(row=3,column=1)
        btn_3=Button(cal_frame,text="3",command=lambda:self.get_input(3),font=("times new roman",15,"bold"),bd=5,width=4,pady=10,cursor="hand2").grid(row=3,column=2)
        btn_mul=Button(cal_frame,text="*",command=lambda:self.get_input("*"),font=("times new roman",15,"bold"),bd=5,width=4,pady=10,cursor="hand2").grid(row=3,column=3)

        btn_0=Button(cal_frame,text="0",command=lambda:self.get_input(0),font=("times new roman",15,"bold"),bd=5,width=4,pady=15,cursor="hand2").grid(row=4,column=0)
        btn_c=Button(cal_frame,text="C",command=self.clear_cal,font=("times new roman",15,"bold"),bd=5,width=4,pady=15,cursor="hand2").grid(row=4,column=1)
        btn_eq=Button(cal_frame,text="=",command=self.perform_cal,font=("times new roman",15,"bold"),bd=5,width=4,pady=15,cursor="hand2").grid(row=4,column=2)
        btn_div=Button(cal_frame,text="/",command=lambda:self.get_input('/'),font=("times new roman",15,"bold"),bd=5,width=4,pady=15,cursor="hand2").grid(row=4,column=3)


        #====cart frame======
        cart_frame=Frame(cal_cart_frame,bd=2,relief=RIDGE)
        cart_frame.place(x=280,y=8,width=210,height=320)

        self.cart_title=Label(cart_frame,text="Cart \t Total Product: [0]",font=("times new roman",12,"bold"),bg="gray",fg="black")
        self.cart_title.pack(side=TOP,fill=X)

        scrolly=Scrollbar(cart_frame,orient=VERTICAL)
        scrollx=Scrollbar(cart_frame,orient=HORIZONTAL)

        self.cartTable=ttk.Treeview(cart_frame,columns=("pid","name","price","qty"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.cartTable.xview)
        scrolly.config(command=self.cartTable.yview)
        
        self.cartTable.heading("pid",text="Pid")
        self.cartTable.heading("name",text="Name")
        self.cartTable.heading("price",text="Price")
        self.cartTable.heading("qty",text="Qty")
       
    
        self.cartTable["show"]="headings"

        self.cartTable.column("pid",width=40)
        self.cartTable.column("name",width=90)
        self.cartTable.column("price",width=90)
        self.cartTable.column("qty",width=50)
       
        self.cartTable.pack(fill=BOTH,expand=1)
        self.cartTable.bind("<ButtonRelease-1>",self.get_data_cart)
        #self.show()

        #====Add cart widgets frame====
        self.var_pid=StringVar()
        self.var_pname=StringVar()
        self.var_price=StringVar()
        self.var_qty=StringVar()
        self.var_stock=StringVar()
       
        add_cartwidget=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        add_cartwidget.place(x=420,y=530,width=501,height=100)

        lbl_p_name=Label(add_cartwidget,text="Product name:",font=("times new roman",12,"bold"),bg="white").place(x=5,y=5)
        txt_p_name=Entry(add_cartwidget,textvariable=self.var_pname,font=("times new roman",12,"bold"),bg="lightyellow",state='readonly').place(x=5,y=35,width=190,height=22)

        lbl_p_price=Label(add_cartwidget,text="Product per quantity:",font=("times new roman",12,"bold"),bg="white").place(x=230,y=5)
        txt_p_price=Entry(add_cartwidget,textvariable=self.var_price,font=("times new roman",12,"bold"),bg="lightyellow",state='readonly').place(x=230,y=35,width=150,height=22)

        lbl_p_qty=Label(add_cartwidget,text="quantity:",font=("times new roman",12,"bold"),bg="white").place(x=390,y=5)
        txt_p_qty=Entry(add_cartwidget,textvariable=self.var_qty,font=("times new roman",12,"bold"),bg="lightyellow").place(x=390,y=35,width=100,height=22)

        self.lbl_p_instock=Label(add_cartwidget,text="In stock:",font=("times new roman",12,"bold"),bg="white")
        self.lbl_p_instock.place(x=5,y=60)

        btn_clear_cart=Button(add_cartwidget,text="Clear",command=self.clear_cart,font=("times new roman",12,"bold"),bg="lightgray",cursor="hand2").place(x=180,y=60,width=120,height=25)
        btn_add_cart=Button(add_cartwidget,command=self.add_update_cart,text="Add | Update Cart",font=("times new roman",11,"bold"),bg="orange",cursor="hand2").place(x=340,y=60,width=130,height=25)

        #========================bill area==========================
        billframe=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        billframe.place(x=920,y=110,width=345,height=410)

        B_title=Label(billframe,text="Customer Bill Area",font=("times new roman",18,"bold"),bg="#262626",fg="white").pack(side=TOP,fill=X)
        scrolly=Scrollbar(billframe,orient=VERTICAL)
        scrolly.pack(side=RIGHT,fill=Y)
        self.txt_bill_area=Text(billframe,yscrollcommand=scrolly.set)
        self.txt_bill_area.pack(fill=BOTH,expand=1)
        scrolly.config(command=self.txt_bill_area.yview)

        #========================billing button=================
        bill_menue_frame=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        bill_menue_frame.place(x=920,y=520,width=350,height=110)
        self.lbl_amnt=Label(bill_menue_frame,text="Bill amount \n[0]",font=("times new roman",12,"bold"),bg="#3f51b5",fg="white")
        self.lbl_amnt.place(x=2,y=5,width=120,height=50)
        self.lbl_discount=Label(bill_menue_frame,text="Discount 5% \n[0]",font=("times new roman",12,"bold"),bg="#85c34a",fg="white")
        self.lbl_discount.place(x=124,y=5,width=120,height=50)
        self.lbl_net_pay=Label(bill_menue_frame,text="Net pay \n[0]",font=("times new roman",12,"bold"),bg="#607d8b",fg="white")
        self.lbl_net_pay.place(x=246,y=5,width=99,height=50)

        btn_print=Button(bill_menue_frame,command=self.bill_print,text="Print \n[0]",cursor="hand2",font=("times new roman",12,"bold"),bg="green",fg="white")
        btn_print.place(x=2,y=60,width=120,height=48)
        btn_clear_all=Button(bill_menue_frame,command=self.clear_all,text="Clear All",cursor="hand2",font=("times new roman",12,"bold"),bg="gray",fg="white")
        btn_clear_all.place(x=124,y=60,width=120,height=48)
        btn_generate=Button(bill_menue_frame,command=self.generate_bill,text="Generate/\nSave Bill",cursor="hand2",font=("times new roman",12,"bold"),bg="#009688",fg="white")
        btn_generate.place(x=246,y=60,width=99,height=48)

        self.show()
        #self.bill_top()
        self.update_date_time()
#=============================All function====================================
    def get_input(self,num):
        xnum=self.var_cal_input.get()+str(num)
        self.var_cal_input.set(xnum)
    def clear_cal(self):
        self.var_cal_input.set("")
    def perform_cal(self):
        result=self.var_cal_input.get()
        self.var_cal_input.set(eval(result))

    def show(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            cur.execute("select   pid , name , price , qty , status  from product where status='Active'")
            rows=cur.fetchall()
            self.productTable.delete(*self.productTable.get_children())
            for row in rows:
                self.productTable.insert('',END,values=row)
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)

    def search(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            if self.var_search.get()=="":
                messagebox.showerror("Error","Search input should by required",parent=self.root)
            else:
                cur.execute("select pid , name , price , qty , status  from product where name  LIKE '%"+self.var_search.get()+"%' and status='Active'")
                rows=cur.fetchall()
                if len(rows)!=0:
                    self.productTable.delete(*self.productTable.get_children())
                    for row in rows:
                        self.productTable.insert('',END,values=row)

                else:
                    messagebox.showerror("Error","No record found!!!",parent=self.root)
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)

    def get_data(self,ev):
        f=self.productTable.focus()
        content=(self.productTable.item(f))
        row=content['values']
        self.var_pid.set(row[0])
        self.var_pname.set(row[1])
        self.var_price.set(row[2])
        self.lbl_p_instock.config(text=f"In stock [{str(row[3])}]")
        self.var_stock.set(row[3])
        self.var_qty.set('1')

    def get_data_cart(self,ev):
        f=self.cartTable.focus()
        content=(self.cartTable.item(f))
        row=content['values']
        self.var_pid.set(row[0])
        self.var_pname.set(row[1])
        self.var_price.set(row[2])
        self.var_qty.set(row[3])
        self.lbl_p_instock.config(text=f"In stock [{str(row[4])}]")
        self.var_stock.set(row[4])
       
    def add_update_cart(self): 
        if self.var_pid.get()=='':
            messagebox.showerror('Error','Please select product from the list',parent=self.root)

        elif self.var_qty.get()=='':
            messagebox.showerror('Error','Quantity is required',parent=self.root)
        elif int(self.var_qty.get())>int(self.var_stock.get()):
            messagebox.showerror('Error','Invalid Quantity',parent=self.root)
        else:
            #price_cal=int(self.var_qty.get())+float(self.var_price.get())
           # price_cal=float(price_cal)
            price_cal=self.var_price.get()
            #pid , name , price , qty , status
            cart_data=[self.var_pid.get(),self.var_pname.get(),price_cal,self.var_qty.get(),self.var_stock.get()]
           
#====================update cart========================
            present='no'
            index_=0
            for row in self.cart_list:
                if self.var_pid.get()==row[0]:
                    present='yes'
                    break
                index_+=1
            if present=='yes':
                op=messagebox.askyesno('Confirm','Product already present\n Do you want tp update| Remove from the cart list',parent=self.root)
                if op==True:
                    if self.var_qty.get()=='0':
                        self.cart_list.pop(index_)
                    else:
                        #self.cart_list[index_][2]=price_cal #price
                        self.cart_list[index_][3]=self.var_qty.get()#qty
            else:
                self.cart_list.append(cart_data)
            self.show_cart()
            self.bill_update()

    def bill_update(self):
        self.bill_amnt=0
        self.net_pay=0
        self.discount=0
        for row in self.cart_list:
            self.bill_amnt=self.bill_amnt+(float(row[2])*int(row[3]))
        self.discount=(self.bill_amnt*5)/100
        self.net_pay=self.bill_amnt-self.discount
        self.lbl_amnt.config(text=f'Bill Amnt\n{str(self.bill_amnt)}')
        self.lbl_net_pay.config(text=f'Net Pay\n{str(self.net_pay)}')
        self.cart_title.config(text=f"Cart \t Total Product: [{str(len(self.cart_list))}]")


    def show_cart(self):
        try:
            
            self.cartTable.delete(*self.cartTable.get_children())
            for row in self.cart_list:
                self.cartTable.insert('',END,values=row)
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)


    def generate_bill(self):
        if self.var_cname.get()==''or self.var_contact.get()=='':
            messagebox.showerror('Error',f"Customer details are required",parent=self.root)
        elif len(self.cart_list)==0:
            messagebox.showerror('Error',f"Please add product to the cart!!!",parent=self.root)
        
        
        else:
            #====Bill top=====
            self.bill_top()
            #====Bill middle=====
            self.bill_middle()
            #====Bill bottom=====
            self.bill_bottom()

            fp=open(f'bill/{str(self.invoice)}.txt','w')
            fp.write(self.txt_bill_area.get('1.0',END))
            fp.close()
            messagebox.showinfo('Saved',"Bill has been generated/Save in backend",parent=self.root)
            self.check_print=1

    def bill_top(self):
        self.invoice=int(time.strftime("%H%M%S"))+int(time.strftime("%d%m%Y"))
        bill_top_temp=f'''
\t\tSmart Bazaar
    Phone No. 98725*****,Ulhasnagar(421003)
{str("="*40)}
Customer Name:{self.var_cname.get()}
Ph No. :{self.var_contact.get()}
Bill No. {str(self.invoice)}  Date: {str(time.strftime("%d/%m/%Y"))}
{str("="*40)}
Product Name     \t\tQTY    \t Price
{str("="*40)}'''

        self.txt_bill_area.delete('1.0',END)
        self.txt_bill_area.insert('1.0',bill_top_temp)

    def bill_bottom(self):
        bill_bottom_temp=f'''
{str("="*40)}
Bill Amount\t\t\tRs.{self.bill_amnt}
Discount\t\t\tRs.{self.discount}
Net pay\t\t\tRs.{self.net_pay}
{str("="*40)}\n'''
        self.txt_bill_area.insert(END,bill_bottom_temp)

    def bill_middle(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            for row in self.cart_list:
                pid=row[0]
                name=row[1]
                qty=int(row[4])-int(row[3])
                if int(row[3])==int(row[4]):
                    status='Inactive'
                if int(row[3])!=int(row[4]):
                    status='Active'

                price=float(row[2])*int(row[3])
                price=str(price)
                self.txt_bill_area.insert(END,"\n"+name+"\t\t     "+row[3]+"    Rs."+price)
                #============update qty in product table=============
                cur.execute('Update product set Qty=?,status=? where pid=?',(
                    qty,
                    status,
                    pid
                ))
                con.commit()
            con.close()
            self.show()
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)


    def clear_cart(self):
        self.var_pid.set('')
        self.var_pname.set('')
        self.var_price.set('')
        self.var_qty.set('')
        self.lbl_p_instock.config(text=f"In stock")
        self.var_stock.set('')

    def clear_all(self):
        del self.cart_list[:]
        self.var_cname.set('')
        self.var_contact.set('')
        self.txt_bill_area.delete('1.0',END)
        self.cart_title.config(text=f"Cart \t Total Product: [0]")
        self.var_search.set('')
        self.clear_cart()
        self.show()
        self.show_cart()

    def update_date_time(self):
        time_=time.strftime("%I:%M:%S")
        date_=time.strftime("%d-%m-%Y")

        self.lbl_clock.config(text=f"Welcome to Smart Bazaar\t\t Date:{str(date_)}\t\t Time:{str(time_)}")
        self.lbl_clock.after(200,self.update_date_time)

    def bill_print(self):
        if self.check_print==1:
            messagebox.showinfo('Print',"Please wait while printing",parent=self.root)
            new_file=tempfile.mktemp('.txt')
            open(new_file,'w').write(self.txt_bill_area.get('1.0',END))
            os.startfile(new_file,'print')
        else:
            messagebox.showinfo('Print',"Please generate bill,to print the receipt",parent=self.root)


    ''' def logout(self):
        self.root.destroy()
        os.system("python login.py")'''


if __name__=="__main__":    
    root=Tk()
    obj=billClass(root)
    root.mainloop()