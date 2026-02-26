from tkinter import*
from PIL import Image,ImageTk 
from tkinter import ttk,messagebox
import sqlite3
class categoryClass:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1050x480+220+130")
        self.root.title("Smart Bazaar")
        self.root.config(bg="#ffffff")
        self.root.focus_force()
        #================variables=================
        self.var_cat_id=StringVar()
        self.var_name=StringVar()
        #================title======================
        lbl_title=Label(self.root,text="Manage Product Category",font=("times new roman",22,"bold"),bd=2,relief=RIDGE,bg="#010c48",fg="white").place(x=40,y=20,height=60,width=970)
        lbl_name=Label(self.root,text="Enter Category Name",font=("times new roman",22,"bold"),bg="white").place(x=40,y=100)
        txt_name=Entry(self.root,textvariable=self.var_name,font=("times new roman",18,"bold"),bg="lightyellow").place(x=40,y=140,width=280)
        btn_add=Button(self.root,text="Add",command=self.add,font=("times new roman",18),fg="white",bg="green",cursor="hand2").place(x=350,y=140,width=150,height=30)
        btn_delete=Button(self.root,text="Delete",command=self.delete,font=("times new roman",18),fg="white",bg="red",cursor="hand2").place(x=520,y=140,width=150,height=30)

        #====Category Details====
        cat_frame=Frame(self.root,bd=2,relief=RIDGE)
        cat_frame.place(x=680,y=100,width=350,height=100)
        scrolly=Scrollbar(cat_frame,orient=VERTICAL)
        scrollx=Scrollbar(cat_frame,orient=HORIZONTAL)
        self.category_Table=ttk.Treeview(cat_frame,columns=("cid","name"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.category_Table.xview)
        scrolly.config(command=self.category_Table.yview)
        
        self.category_Table.heading("cid",text="C Id")
        self.category_Table.heading("name",text="Name")
        self.category_Table["show"]="headings"

        self.category_Table.column("cid",width=50)
        self.category_Table.column("name",width=100)
        self.category_Table.pack(fill=BOTH,expand=1)
        self.category_Table.bind("<ButtonRelease-1>",self.get_data)

       #======images=====
        self.im1=Image.open("images/download.jpeg") 
        self.im1=self.im1.resize((480,200))
        self.im1=ImageTk.PhotoImage(self.im1)
        self.lbl_im1=Label(self.root,image=self.im1,bd=2,relief=RAISED)
        self.lbl_im1.place(x=30,y=220)

        self.im2=Image.open("images/laptop.jpg") 
        self.im2=self.im2.resize((480,200))
        self.im2=ImageTk.PhotoImage(self.im2)
        self.lbl_im2=Label(self.root,image=self.im2,bd=2,relief=RAISED)
        self.lbl_im2.place(x=550,y=220)
        self.show()

        #==================functions======================
    def add(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            if self.var_name.get()=="":
                messagebox.showerror('Error','Category name should be required',parent=self.root)
            else:
                cur.execute('select * from category where name=?',(self.var_name.get(),))
                row=cur.fetchone()
                if row!=None:
                    messagebox.showerror("Error","category already present,try different",parent=self.root)
                else:
                    cur.execute("Insert into category (name)values(?)",(self.var_name.get(),))
                    con.commit()
                    messagebox.showinfo("Success","Category Added Sucessfully",parent=self.root)  
                    self.show()      
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)

    def show(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            cur.execute("select * from category")
            rows=cur.fetchall()
            self.category_Table.delete(*self.category_Table.get_children())
            for row in rows:
                self.category_Table.insert('',END,values=row)
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)

    def get_data(self,ev):
        f=self.category_Table.focus()
        content=(self.category_Table.item(f))
        row=content['values']
        #print(row)
        self.var_cat_id.set(row[0])
        self.var_name.set(row[1])

    def delete(self):
        con=sqlite3.connect(database=r'py_finalproject.db')
        cur=con.cursor()
        try:
            if self.var_cat_id.get()=="":
                messagebox.showerror('Error','Please select category from the list',parent=self.root)
            else:
                cur.execute('select * from category where cid=?',(self.var_cat_id.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Please try again",parent=self.root)
                else:
                    op=messagebox.askyesno("Confirm","Do you really want to delete?",parent=self.root)                                             
                    if op==True:
                        cur.execute("delete from category where cid=?",(self.var_cat_id.get(),))
                        con.commit()
                        messagebox.showinfo("Delete","Category Deleted Successfully",parent=self.root)
                        self.show()       
                        self.var_cat_id.set("")  
                        self.var_name.set("")                   
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to :{str(ex)}",parent=self.root)
if __name__=="__main__":    
    root=Tk()
    obj=categoryClass(root)
    root.mainloop()