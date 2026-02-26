from os import DirEntry
from tkinter import*
from PIL import Image,ImageTk 
from tkinter import ttk,messagebox
import sqlite3
import os
class salesClass:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1050x480+220+130")
        self.root.title("Smart Bazaar")
        self.root.config(bg="#ffffff")
        self.root.focus_force()

        self.bill_list=[]
        self.var_invoice=StringVar()
        #=====title====
        lbl_title=Label(self.root,text="View Customer Bills",font=("times new roman",22,"bold"),bd=2,relief=RIDGE,bg="#010c48",fg="white").place(x=40,y=20,height=60,width=970)  
        #lbl_invoice=Label(self.root,text="Invoice No",font=("times new roman",18,"bold"),bg="white").place(x=50,y=98)  
        #txt_invoice=Entry(self.root,textvariable=self.var_invoice,text="Invoice No",font=("times new roman",14,"bold"),bg="lightyellow")
        #txt_invoice.place(x=170,y=100,width=180,height=30)

        #btn_search=Button(self.root,text="Search",command=self.search,font=("times new roman",15,"bold"),fg="white",bg="green",cursor="hand2").place(x=360,y=100,height=30,width=120)
        btn_clear=Button(self.root,text="Clear",command=self.clear,font=("times new roman",15,"bold"),fg="white",bg="grey",cursor="hand2").place(x=400,y=100,height=30,width=120)
        #=====Bill List=====
        sales_frame=Frame(self.root,bd=2,relief=RIDGE)
        sales_frame.place(x=50,y=140,width=200,height=320)

        scrolly=Scrollbar(sales_frame,orient=VERTICAL)
        self.sales_List=Listbox(sales_frame,font=("times new roman",15,"bold"),bg="white",yscrollcommand=scrolly.set)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.sales_List.yview)
        self.sales_List.pack(fill=BOTH,expand=1)
        self.sales_List.bind("<ButtonRelease-1>",self.get_data)

        #===Bill area===
        bill_frame=Frame(self.root,bd=3,relief=RIDGE)
        bill_frame.place(x=280,y=140,width=410,height=320)

        lbl_title2=Label(bill_frame,text="Customer Bill Area",font=("times new roman",20,"bold"),bd=2,relief=RIDGE,bg="#a17613",fg="white")
        lbl_title2.pack(side=TOP,fill=X) 

        scrolly2=Scrollbar(bill_frame,orient=VERTICAL)
        self.bill_area=Text(bill_frame,font=("times new roman",11,"bold"),bg="lightyellow",yscrollcommand=scrolly2.set)
        scrolly2.pack(side=RIGHT,fill=Y)
        scrolly2.config(command=self.bill_area.yview)
        self.bill_area.pack(fill=BOTH,expand=1)

        #====images====
        self.bill_photo=Image.open("images/shop.jpg")
        self.bill_photo=self.bill_photo.resize((300,350))
        self.bill_photo=ImageTk.PhotoImage(self.bill_photo)

        lbl_images=Label(self.root,image=self.bill_photo)
        lbl_images.place(x=700,y=110)

        self.show()
#=================================================================
    def show(self):
        del self.bill_list[:]
        self.sales_List.delete(0,END)
        #print(os.listdir('../PY_FINALPROJECT'))
        for i in os.listdir('bill'):
           # print(i.split('.')[-1])
            if i.split('.')[-1]=='txt':
                self.sales_List.insert(END,i)
                self.bill_list.append(i.split('.')[0])
        

    def get_data(self,ev):
        index_=self.sales_List.curselection()
        file_name=self.sales_List.get(index_)
        #print(file_name)
        self.bill_area.delete('1.0',END)
        fp=open(f'bill/{file_name}','r')
        for i in fp:
            self.bill_area.insert(END,i)
        fp.close()

    '''def search(self):
        print(self.var_invoice.get())
        if self.var_invoice.get()=="":
            messagebox.showerror("Error","Invoice no. should be required",parent=self.root)
        else:
            print(self.bill_list,self.var_invoice.get())
            if self.var_invoice.get() in self.bill_list:
                print("yes find the invoice")
                fp=open(f'bill/{self.var_invoice.get()}.txt','r')
                self.bill_area.delete('1.0',END)
                for i in fp:
                    self.bill_area.insert(END,i)
                fp.close()'''



    def clear(self):
        self.show()
        self.bill_area.delete('1.0',END)


    
               



if __name__=="__main__":    
    root=Tk()
    obj=salesClass(root)
    root.mainloop()