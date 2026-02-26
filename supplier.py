from tkinter import*
from PIL import Image,ImageTk 
from tkinter import ttk,messagebox
import sqlite3
class supplierClass:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1050x480+220+130")
        self.root.title("Smart Bazaar")
        self.root.config(bg="#ffffff")
        self.root.focus_force()
        #==================================
        #All variables============
        self.var_searchby=StringVar()
        self.var_searchtxt=StringVar()
        self.txt_desc=StringVar()
        self.var_sup_invoice=StringVar()
        self.var_name=StringVar()
        self.var_contact=StringVar()
       
        
        #=====searchframe=====

        #====option====
        lbl_search=Label(self.root,text="Search by Invoice No",bg="white",font=("times new roman",15))
        lbl_search.place(x=600,y=85)
      
        txt_search=Entry(self.root,textvariable=self.var_searchtxt,font=("times new roman",15),bg="lightyellow").place(x=780,y=85,width=100)
        btn_search=Button(self.root,text="Search",command=self.search,font=("times new roman",15),fg="white",bg="green",cursor="hand2").place(x=900,y=85,height=30,width=100)

        #===Title===
        title=Label(self.root,text="Supplier Details:",font=("times new roman",18,"bold"),bd=2,relief=RIDGE,bg="#010c48",fg="white").place(x=40,y=20,height=60,width=970)

        #====content====
        #====row1====
        lbl_supplier_invoice=Label(self.root,text="Invoice No:",font=("times new roman",12),bg="white").place(x=50,y=100)
       
        txt_supplier_invoice=Entry(self.root,textvariable=self.var_sup_invoice,font=("times new roman",12),bg="lightyellow").place(x=150,y=100,width=180)
       
        #====row2====
        lbl_name=Label(self.root,text="Name:",font=("times new roman",12),bg="white").place(x=50,y=130)
        txt_name=Entry(self.root,textvariable=self.var_name,font=("times new roman",12),bg="lightyellow").place(x=150,y=130,width=180)
       
        #====row3====
        lbl_contact=Label(self.root,text="Contact:",font=("times new roman",12),bg="white").place(x=50,y=160)
        txt_contact=Entry(self.root,textvariable=self.var_contact,font=("times new roman",12),bg="lightyellow")
        txt_contact.place(x=150,y=160,width=180)
       
        #====row4====
        lbl_desc=Label(self.root,text="Description:",font=("times new roman",12),bg="white").place(x=50,y=190)
        self.txt_desc=Text(self.root,font=("times new roman",12),bg="lightyellow")
        self.txt_desc.place(x=150,y=190,width=300,height=120)
       
        #====button====
        btn_add=Button(self.root,text="Save",command=self.add,font=("times new roman",16,"bold"),fg="white",bg="blue",cursor="hand2").place(x=100,y=330,height=35,width=100)
        btn_update=Button(self.root,text="Update",command=self.update,font=("times new roman",16,"bold"),fg="white",bg="green",cursor="hand2").place(x=210,y=330,height=35,width=100)
        btn_delete=Button(self.root,text="Delete",command=self.delete,font=("times new roman",16,"bold"),fg="white",bg="red",cursor="hand2").place(x=320,y=330,height=35,width=100)
        btn_clear=Button(self.root,text="Clear",command=self.clear,font=("times new roman",16,"bold"),fg="white",bg="#424040",cursor="hand2").place(x=430,y=330,height=35,width=100)

        #====Employee Details====
        emp_frame=Frame(self.root,bd=2,relief=RIDGE)
        emp_frame.place(x=600,y=120,width=450,height=300)
        scrolly=Scrollbar(emp_frame,orient=VERTICAL)
        scrollx=Scrollbar(emp_frame,orient=HORIZONTAL)
        self.supplierTable=ttk.Treeview(emp_frame,columns=("invoice","name","contact","desc"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.supplierTable.xview)
        scrolly.config(command=self.supplierTable.yview)
        
        self.supplierTable.heading("invoice",text="Invoice No")
        self.supplierTable.heading("name",text="Name")
        self.supplierTable.heading("contact",text="Contact")
        self.supplierTable.heading("desc",text="Description")
    
        self.supplierTable["show"]="headings"

        self.supplierTable.column("invoice",width=50)
        self.supplierTable.column("name",width=100)
        self.supplierTable.column("contact",width=100)
        self.supplierTable.column("desc",width=100)
    
        self.supplierTable.pack(fill=BOTH,expand=1)
        self.supplierTable.bind("<ButtonRelease-1>",self.get_data)
        self.show()
#==========================================================
    def add(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            if self.var_sup_invoice.get()=="":
                messagebox.showerror('Error','Invoice must be required',parent=self.root)
            else:
                cur.execute('select * from supplier where invoice=?',(self.var_sup_invoice.get(),))
                row=cur.fetchone()
                if row!=None:
                    messagebox.showerror("Error","This Supplier no already assigned,try different",parent=self.root)
                else:
                    cur.execute("Insert into supplier(invoice,name,contact,desc)values(?,?,?,?)",(
                                                self.var_sup_invoice.get(),
                                                self.var_name.get(),
                                                self.var_contact.get(),
                                                self.txt_desc.get('1.0',END),
                                                   
                    ))
                    con.commit()
                    messagebox.showinfo("Success","Supplier Added Scucessfully",parent=self.root)  
                    self.show()      
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)
    

    def show(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            cur.execute("select * from supplier")
            rows=cur.fetchall()
            self.supplierTable.delete(*self.supplierTable.get_children())
            for row in rows:
                self.supplierTable.insert('',END,values=row)
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)

    def get_data(self,ev):
        f=self.supplierTable.focus()
        content=(self.supplierTable.item(f))
        row=content['values']
        #print(row)
        self.var_sup_invoice.set(row[0])
        self.var_name.set(row[1])
        self.var_contact.set(row[2])
        self.txt_desc.delete('1.0',END),
        self.txt_desc.insert(END,row[3]),
         
    def update(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            if self.var_sup_invoice.get()=="":
                messagebox.showerror('Error','Invoice NO must be required',parent=self.root)
            else:
                cur.execute('select * from supplier where invoice=?',(self.var_sup_invoice.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Invalid Invoice no",parent=self.root)
                else:
                    cur.execute("Update Supplier set name=?,contact=?,desc=? where invoice=?",(
                                               
                                                self.var_name.get(),
                                                self.var_contact.get(),
                                                self.txt_desc.get('1.0',END),
                                                self.var_sup_invoice.get(),        
                    ))
                    con.commit()
                    messagebox.showinfo("Success","Supplier updated Scucessfully",parent=self.root)  
                    self.show()      
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)    

    def delete(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            if self.var_sup_invoice.get()=="":
                messagebox.showerror('Error','supplier no must be required',parent=self.root)
            else:
                cur.execute('select * from supplier where invoice=?',(self.var_sup_invoice.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Invalid Invoice no",parent=self.root)
                else:
                    op=messagebox.askyesno("Confirm","Do you really want to delete?",parent=self.root)                                             
                    if op==True:
                        cur.execute("delete from supplier where invoice=?",(self.var_sup_invoice.get(),))
                        con.commit()
                        messagebox.showinfo("Delete","Supplier Deleted Successfully",parent=self.root)
                        self.clear()                       
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)

    def clear(self):
        self.var_sup_invoice.set("")
        self.var_name.set("")
        self.var_contact.set("")
        self.txt_desc.delete('1.0',END),
        self.var_searchtxt.set("")
        self.show()   

    def search(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            if self.var_searchtxt.get()=="":
                messagebox.showerror("Error","Invoice no should by required",parent=self.root)
            else:
                cur.execute("select * from supplier where invoice=?",(self.var_searchtxt.get(),))
                row=cur.fetchone()
                if row!=None:
                    self.supplierTable.delete(*self.supplierTable.get_children())
                    self.supplierTable.insert('',END,values=row)
                else:
                    messagebox.showerror("Error","No record found!!!",parent=self.root)
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)

    
    

if __name__=="__main__":    
    root=Tk()
    obj=supplierClass(root)
    root.mainloop()
    