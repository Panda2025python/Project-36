import tkinter as t

r=t.Tk()
e=t.StringVar()

def c(x):
    if x=="=":
        e.set(eval(e.get()))
    elif x=="C":
        e.set("")
    else:
        e.set(e.get()+x)

t.Entry(r,text=e).grid(row=0,column=0,columnspan=4)

for i,x in enumerate("789+456-123*0.=/" ):
    t.Button(r,text=x,command=lambda y=x:c(y)).grid(row=1+i//4,column=i%4)

t.Button(r,text="C",command=lambda:c("C")).grid(row=5,column=0,columnspan=4)

r.mainloop()
