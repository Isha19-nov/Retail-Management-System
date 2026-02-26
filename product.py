from tkinter import*
from PIL import Image,ImageTk 
from tkinter import ttk,messagebox
import sqlite3
class productClass:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1050x480+220+130")
        self.root.title("Smart Bazaar")
        self.root.config(bg="#ffffff")
        self.root.focus_force()
        #==================================

        self.var_searchby=StringVar()
        self.var_searchtxt=StringVar()
        self.var_pid=StringVar()
        self.var_cat=StringVar()
        self.var_sup=StringVar()
        self.cat_list=[]
        self.sup_list=[]
        self.fetch_cat_sup()
        self.var_name=StringVar()
        self.var_price=StringVar()
        self.var_qty=StringVar()
        self.var_status=StringVar()

        product_frame=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        product_frame.place(x=10,y=10,width=450,height=450)

        title=Label(product_frame,text="Product Details:",font=("times new roman",16),bd=2,relief=RIDGE,bg="#010c48",fg="white")
        title.pack(side=TOP,fill=X)

        lbl_category=Label(product_frame,text="Category:",font=("times new roman",16),bg="white")
        lbl_category.place(x=30,y=60)
        
        lbl_supplier=Label(product_frame,text="Supplier:",font=("times new roman",16),bg="white")
        lbl_supplier.place(x=30,y=110)

        lbl_product=Label(product_frame,text="Name:",font=("times new roman",16),bg="white")
        lbl_product.place(x=30,y=160)

        lbl_price=Label(product_frame,text="Price:",font=("times new roman",16),bg="white")
        lbl_price.place(x=30,y=210)
        
        lbl_quantity=Label(product_frame,text="Quantity:",font=("times new roman",16),bg="white")
        lbl_quantity.place(x=30,y=260)
        
        lbl_status=Label(product_frame,text="Status:",font=("times new roman",16),bg="white")
        lbl_status.place(x=30,y=310)

        #=====column2======
        cmb_cat=ttk.Combobox(product_frame,textvariable=self.var_cat,values=self.cat_list,state="readonly",justify=CENTER,font=("times new roman",15))
        cmb_cat.place(x=150,y=60,width=200)
        cmb_cat.current(0)

        cmb_sup=ttk.Combobox(product_frame,textvariable=self.var_sup,values=self.sup_list,state="readonly",justify=CENTER,font=("times new roman",15))
        cmb_sup.place(x=150,y=110,width=200)
        cmb_sup.current(0)

        txt_name=Entry(product_frame,textvariable=self.var_name,font=("times new roman",15),bg="lightyellow").place(x=150,y=160)
        txt_price=Entry(product_frame,textvariable=self.var_price,font=("times new roman",15),bg="lightyellow").place(x=150,y=210)
        txt_quantity=Entry(product_frame,textvariable=self.var_qty,font=("times new roman",15),bg="lightyellow").place(x=150,y=260)
        
        cmb_status=ttk.Combobox(product_frame,textvariable=self.var_status,values=("Active","Inactive"),state="readonly",justify=CENTER,font=("times new roman",15))
        cmb_status.place(x=150,y=310,width=200)
        cmb_status.current(0)

        #====button====
        btn_add=Button(product_frame,text="Save",command=self.add,font=("times new roman",15),fg="white",bg="blue",cursor="hand2").place(x=10,y=400,height=40,width=100)
        btn_update=Button(product_frame,text="Update",command=self.update,font=("times new roman",15),fg="white",bg="green",cursor="hand2").place(x=120,y=400,height=40,width=100)
        btn_delete=Button(product_frame,text="Delete",command=self.delete,font=("times new roman",15),fg="white",bg="red",cursor="hand2").place(x=230,y=400,height=40,width=100)
        btn_clear=Button(product_frame,text="Clear",command=self.clear,font=("times new roman",15),fg="white",bg="#424040",cursor="hand2").place(x=340,y=400,height=40,width=100)

        #=====searchframe=====
        SearchFrame=LabelFrame(self.root,text="Search",font=("times new roman",12,"bold"),bd=2,relief=RIDGE,bg="white")
        SearchFrame.place(x=480,y=10,width=560,height=80)

        #====option====
        cmb_search=ttk.Combobox(SearchFrame,textvariable=self.var_searchby,values=("Select","Category","Supplier","Name"),state="readonly",justify=CENTER,font=("times new roman",15))
        cmb_search.place(x=10,y=10,width=180)
        cmb_search.current(0)

        txt_search=Entry(SearchFrame,textvariable=self.var_searchtxt,font=("times new roman",15),bg="lightyellow").place(x=200,y=10)
        btn_search=Button(SearchFrame,text="Search",command=self.search,font=("times new roman",15),fg="white",bg="green",cursor="hand2").place(x=410,y=9,height=30,width=150)


        #===Product Details====
        p_frame=Frame(self.root,bd=3,relief=RIDGE)
        p_frame.place(x=480,y=100,width=560,height=360)
        scrolly=Scrollbar(p_frame,orient=VERTICAL)
        scrollx=Scrollbar(p_frame,orient=HORIZONTAL)

        self.pTable=ttk.Treeview(p_frame,columns=("Pid","Category","Supplier","name","Price","Qty","Status"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.pTable.xview)
        scrolly.config(command=self.pTable.yview)
        
        self.pTable.heading("Pid",text="Product Id")
        self.pTable.heading("Category",text="Category")
        self.pTable.heading("Supplier",text="Supplier")
        self.pTable.heading("name",text="Name")
        self.pTable.heading("Price",text="Price")
        self.pTable.heading("Qty",text="Quantity")
        self.pTable.heading("Status",text="Status")
    
        self.pTable["show"]="headings"

        self.pTable.column("Pid",width=50)
        self.pTable.column("Category",width=100)
        self.pTable.column("Supplier",width=100)
        self.pTable.column("name",width=100)
        self.pTable.column("Price",width=100)
        self.pTable.column("Qty",width=100)
        self.pTable.column("Status",width=100)
       
        self.pTable.pack(fill=BOTH,expand=1)
        self.pTable.bind("<ButtonRelease-1>",self.get_data)
        self.show()
        
        #=============================================

    def fetch_cat_sup(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            cur.execute("select name from category")
            cat=cur.fetchall()
            self.cat_list.append("Empty")
            self.sup_list.append("Empty")
            if len(cat)>0:
                del self.cat_list[:]
                for i in cat:
                    self.cat_list.append(i[0])
            cur.execute("select name from supplier")
            sup=cur.fetchall()
            if len(sup)>0:
                del self.sup_list[:]
                for i in sup:
                    self.sup_list.append(i[0])
           
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)


    def add(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            if self.var_cat.get()=="Select" or self.var_cat.get()=="Empty" or self.var_sup.get()=="Select" or self.var_name.get()=="":
                messagebox.showerror('Error','All fields are required',parent=self.root)
            else:
                cur.execute('select * from product where  name=?',(self.var_name.get(),))
                row=cur.fetchone()
                if row!=None:
                    messagebox.showerror("Error","Product already present,try different",parent=self.root)
                else:
                    cur.execute("Insert into product (Category,Supplier,name,Price,Qty,Status)values(?,?,?,?,?,?)",(
                                                self.var_cat.get(),
                                                self.var_sup.get(),
                                                self.var_name.get(),
                                                self.var_price.get(),
                                                self.var_qty.get(),

                                                self.var_status.get(),
                                                      
                    ))
                    con.commit()
                    messagebox.showinfo("Success","Product Added Sucessfully",parent=self.root)  
                    self.show()      
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)
    
    def show(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            cur.execute("select * from product")
            rows=cur.fetchall()
            self.pTable.delete(*self.pTable.get_children())
            for row in rows:
                self.pTable.insert('',END,values=row)
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)

    def get_data(self,ev):
        f=self.pTable.focus()
        content=(self.pTable.item(f))
        row=content['values']
        self.var_pid.set(row[0])
        self.var_cat.set(row[1])
        self.var_sup.set(row[2])
        self.var_name.set(row[3])
        self.var_price.set(row[4])
        self.var_qty.set(row[5])
        self.var_status.set(row[6])
                                                      

    def update(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            if self.var_pid.get()=="":
                messagebox.showerror('Error','Please select product from list',parent=self.root)
            else:
                cur.execute('select * from product where pid=?',(self.var_pid.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Invalid Product",parent=self.root)
                else:
                    cur.execute("Update product set Category=?,Supplier=?,name=?,Price=?,Qty=?,Status=? where pid=?",(
                                               
                                                self.var_cat.get(),
                                                self.var_sup.get(),
                                                self.var_name.get(),
                                                self.var_price.get(),
                                                self.var_qty.get(),
                                                self.var_status.get(),
                                                self.var_pid.get(),
                                                             
                    ))
                    con.commit()
                    messagebox.showinfo("Success","Product updated Sucessfully",parent=self.root)  
                    self.show()      
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)    


    def delete(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            if self.var_pid.get()=="":
                messagebox.showerror('Error','Select product from list',parent=self.root)
            else:
                cur.execute('select * from product where pid=?',(self.var_pid.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Invalid Product",parent=self.root)
                else:
                    op=messagebox.askyesno("Confirm","Do you really want to delete?",parent=self.root)                                             
                    if op==True:
                        cur.execute("delete from product where pid=?",(self.var_pid.get(),))
                        con.commit()
                        messagebox.showinfo("Delete","Product Deleted Successfully",parent=self.root)
                        self.clear()                       
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)

    def clear(self):
        self.var_cat.set("Select")
        self.var_sup.set("Select")
        self.var_name.set("")
        self.var_price.set("")
        self.var_qty.set("")
        self.var_status.set("Active")
        self.var_pid.set("")
        self.var_searchtxt.set("")
        self.var_searchby.set("Select")
        self.show()   

    def search(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            if self.var_searchby.get()=="Select":
                messagebox.showerror("Error","Select Search By Option",parent=self.root)
            elif self.var_searchtxt.get()=="":
                messagebox.showerror("Error","Search input should by required",parent=self.root)
            else:
                cur.execute("select * from product where "+self.var_searchby.get()+" LIKE '%"+self.var_searchtxt.get()+"%'")
                rows=cur.fetchall()
                if len(rows)!=0:
                    self.pTable.delete(*self.pTable.get_children())
                    for row in rows:
                        self.pTable.insert('',END,values=row)

                else:
                    messagebox.showerror("Error","No record found!!!",parent=self.root)
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)

if __name__=="__main__":    
    root=Tk()
    obj=productClass(root)
    root.mainloop()