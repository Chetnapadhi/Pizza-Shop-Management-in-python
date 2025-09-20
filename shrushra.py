from tkinter import *
import time
import os
from sqlite3 import *
import random
from tkinter import messagebox

class Pizza:
    cartlist=[]
    amount=0
    
    def check_images(self):
        """Check if image files exist and are accessible"""
        image_files = [
            "p.ico",
            "Images/shru.png", 
            "Images/pizzamain.png",
            "Images/veg.png",
            "Images/Non.png", 
            "Images/chiken.png",
            "Images/extra.png",
            "Images/deluxe.png",
            "Images/extravaganza.png",
            "Images/5-pepper-veg-pizza.png",
            "Images/Margherit.png",
            "Images/Non-Veg_Supreme.png",
            "Images/nonChicken_Tikka.png",
            "Images/non-Chicken_Sausage.png",
            "Images/no-LoadedL.png",
            "Images/roasted.png",
            "Images/chicken-meatballs.jpg",
            "Images/Boneless-Chicken-wings-192x192.png",
            "Images/coke.png",
            "Images/burger.png",
            "Images/white.png",
            "Images/delivery.png",
            "Images/pick.png"
        ]
        
        print("=== Image File Check ===")
        missing_files = []
        for file_path in image_files:
            if os.path.exists(file_path):
                print(f"✓ Found: {file_path}")
            else:
                print(f"✗ Missing: {file_path}")
                missing_files.append(file_path)
        
        if missing_files:
            print(f"\nMissing {len(missing_files)} image files out of {len(image_files)}")
        else:
            print(f"\nAll {len(image_files)} image files found!")
        print("========================\n")
        return missing_files

#--  page 1------
    def main(sf):
        # Check images first
        sf.check_images()
        
        try:
            sf.scr.destroy()
            sf.scr=Tk()
        except:
            try:
                sf.scr=Tk()
            except:
                pass

        sf.scr.geometry("1366x768")
        sf.scr.title("PIZZA SAFARI")
        
        # Handle missing icon file
        try:
            sf.scr.iconbitmap('p.ico')
            print("✓ Icon loaded successfully")
        except Exception as e:
            print(f"✗ Icon loading failed: {e}")
        
        sf.mainf1=Frame(sf.scr,height=150,width=1366,bg="#0b1335")
        
        # Handle missing logo image
        try:
            sf.logo=PhotoImage(file="Images/shru.png")
            sf.l=Label(sf.mainf1,image=sf.logo)
            print("✓ Logo loaded successfully")
        except Exception as e:
            print(f"✗ Logo loading failed: {e}")
            sf.l=Label(sf.mainf1,text="PIZZA SAFARI",font=("Cooper Black",24),bg="#0b1335",fg="white")
        
        sf.l.place(x=0,y=0)
        sf.mainf1.pack(fill=BOTH,expand=1)
        sf.mainf2=Frame(sf.scr,height=618,width=1366)
        sf.c=Canvas(sf.mainf2,height=618,width=1366,bg="#d3ede6")
        sf.c.pack()
        
        # Handle missing background image
        try:
            sf.back=PhotoImage(file="Images/pizzamain.png")
            sf.c.create_image(683,284,image=sf.back)
            print("✓ Background loaded successfully")
        except Exception as e:
            print(f"✗ Background loading failed: {e}")
            sf.c.configure(bg="#d3ede6")
        
        sf.lab=Button(sf.mainf2,text= "Click Here to enter the World of Pizzas",command=lambda:sf.Login(),cursor="hand2", bd=10 ,font=("cooper black",30, 'bold'),fg="white",bg="#0b1335")
        sf.lab.place(x=250,y=250)
        sf.mainf2.pack(fill=BOTH,expand=1)
        sf.scr.mainloop()

#------ page 2------
    def Login(sf):
        sf.cartlist=[]
        sf.amount=0
        sf.scr.destroy()
        sf.scr=Tk()
        sf.scr.title("ShruShravu'sPizzeria")
        sf.scr.geometry("1366x768")
        sf.loginf1=Frame(sf.scr,height=150,width=1366,bg="#0b1335")
        
        try:
            sf.logo=PhotoImage(file="Images/shru.png")
            sf.ba=Label(sf.loginf1,image=sf.logo,height=150).place(x=0,y=0)
            print("✓ Login logo loaded successfully")
        except Exception as e:
            print(f"✗ Login logo loading failed: {e}")
            sf.ba=Label(sf.loginf1,text="ShruShravu's Pizzeria",font=("Cooper Black",20),bg="#0b1335",fg="white",height=150).place(x=0,y=0)
        
        sf.home=Button(sf.loginf1,text="Home",command=lambda:sf.main(),bg="#0b1335",cursor="hand2",bd=4,fg="white",font=("cooper black",16))
        sf.home.place(x=800,y=100)
        sf.abt=Button(sf.loginf1,text="About Us",bg="#0b1335",cursor="hand2",bd=4,fg="white",font=("cooper black",16))
        sf.abt.config(command=lambda:sf.about())
        sf.abt.place(x=1210,y=100)
        sf.loginf1.pack(fill=BOTH,expand=1)
        sf.loginf2=Frame(sf.scr,height=618,width=1366)
        sf.c=Canvas(sf.loginf2,height=618,width=1366,bg="#d3ede6")
        sf.c.pack()
        
        sf.c.create_rectangle(50,100,700,450,fill="#d3ede6",outline="white",width=6)
        sf.log=Label(sf.loginf2,text="LOGIN",fg="white",bg="#0b1335",width=26,font=("cooper black",27))
        sf.log.place(x=59,y=105)
        sf.lab1=Label(sf.loginf2,text="UserName",bg="#d3ede6",font=("cooper black",22))
        sf.lab1.place(x=100,y=180)
        sf.user=Entry(sf.loginf2,bg="white",font=("cooper black",22),bd=6 ,justify='left')
        sf.user.place(x=320,y=180)
        sf.lab2=Label(sf.loginf2,text="Password",bg="#d3ede6",font=("cooper black",22))
        sf.lab2.place(x=105,y=250)
        sf.pasd=Entry(sf.loginf2,bg="white",font=("cooper black",22),bd=6 ,justify='left',show="*")
        sf.pasd.place(x=320,y=250)
        sf.lg=Button(sf.loginf2,text="Login",cursor="hand2",command=lambda:sf.logindatabase(),fg="white",bg="#0b1335",font=("cooper black",20),bd=4)
        sf.lg.place(x=180,y=320)
        
        def clear():
            sf.user.delete(0,END)
            sf.pasd.delete(0,END)
            
        sf.cl=Button(sf.loginf2,text="Clear",cursor="hand2",command=lambda:clear(),fg="white",bg="#0b1335",font=("cooper black",20),bd=4)
        sf.cl.place(x=450,y=320)
        sf.rg=Button(sf.loginf2,text="New to ShruShravu'sPizzaeria",command=lambda:sf.Register(),fg="white",cursor="hand2",bg="#8c68c1",font=("cooper black",20),bd=6)
        sf.rg.place(x=200,y=390)
        sf.loginf2.pack(fill=BOTH,expand=1)
        sf.scr.mainloop()
        
    def resultlog(sf):
        sf.loguser=sf.user.get()
        sf.logpass=sf.pasd.get()
        return sf.loguser,sf.logpass

    def about(sf):
        sf.scr1=Tk()
        sf.scr1.geometry("400x300")
        sf.scr1.title("About Us")
        sf.L=Label(sf.scr1,text="ShruShravu's Pizzeria\n\nA modern pizza ordering system\nbuilt with Python and Tkinter\n\nEnjoy our delicious pizzas!",
                   font=("Arial",14),justify=CENTER)
        sf.L.pack(pady=50)
        close_btn=Button(sf.scr1,text="Close",command=sf.scr1.destroy,bg="#0b1335",fg="white",font=("Arial",12))
        close_btn.pack()
        sf.scr1.mainloop()

#--  page 4------
    def Register(sf):
        sf.scr.destroy()
        sf.scr=Tk()
        sf.scr.title("ShruShravu's Pizzeria")
        sf.scr.geometry("1366x768")
        sf.regf1=Frame(sf.scr,height=150,width=1366,bg="#0b1335")
        
        try:
            sf.logo=PhotoImage(file="Images/shru.png")
            sf.ba=Label(sf.regf1,image=sf.logo,height=150).place(x=0,y=0)
        except Exception as e:
            print(f"✗ Register logo loading failed: {e}")
            sf.ba=Label(sf.regf1,text="ShruShravu's Pizzeria",font=("Cooper Black",20),bg="#0b1335",fg="white",height=150).place(x=0,y=0)
        
        sf.home=Button(sf.regf1,text="Home",command=lambda:sf.main(),bg="#0b1335",cursor="hand2",fg="white",font=("default",16))
        sf.home.place(x=800,y=100)
        sf.abt=Button(sf.regf1,text="About Us",command=lambda:sf.about(),bg="#0b1335",cursor="hand2",fg="white",font=("default",16))
        sf.abt.place(x=1210,y=100)
        sf.regf1.pack(fill=BOTH,expand=1)
        
        sf.regf2=Frame(sf.scr,height=618,width=1366)
        sf.c=Canvas(sf.regf2,height=618,width=1366,bg="#d3ede6")
        sf.c.pack()
        sf.c.create_rectangle(150,100,1216,450,fill="#d3ede6",outline="white",width=6)
        sf.log=Label(sf.regf2,text="REGISTRATION",fg="white",bg="#0b1335",width=20,font=("cooper black",27))
        sf.log.place(x=480,y=120)
        
        sf.lab1=Label(sf.regf2,text="FirstName",bg="#d3ede6",font=("cooper black",18))
        sf.lab1.place(x=190,y=200)
        sf.first=Entry(sf.regf2,bg="white",width=15,font=("cooper black",18),bd=5)
        sf.first.place(x=430,y=200)
        sf.lab2=Label(sf.regf2,text="LastName",bg="#d3ede6",font=("cooper black",18))
        sf.lab2.place(x=730,y=200)
        sf.last=Entry(sf.regf2,bg="white",width=15,font=("cooper black",18),bd=5)
        sf.last.place(x=920,y=200)
        sf.lab3=Label(sf.regf2,text="Username",bg="#d3ede6",font=("cooper black",18))
        sf.lab3.place(x=190,y=250)
        sf.usern=Entry(sf.regf2,bg="white",width=15,font=("cooper black",18),bd=5)
        sf.usern.place(x=430,y=250)
        sf.lab4=Label(sf.regf2,text="Password",bg="#d3ede6",font=("cooper black",18))
        sf.lab4.place(x=730,y=250)
        sf.passd=Entry(sf.regf2,bg="white",width=15,font=("cooper black",18),bd=5,show="*")
        sf.passd.place(x=920,y=250)
        sf.lab5=Label(sf.regf2,text="Email",bg="#d3ede6",font=("cooper black",18))
        sf.lab5.place(x=190,y=300)
        sf.email=Entry(sf.regf2,bg="white",width=15,font=("cooper black",18),bd=5)
        sf.email.place(x=430,y=300)
        sf.lab6=Label(sf.regf2,text="Mobile No.",bg="#d3ede6",font=("cooper black",18))
        sf.lab6.place(x=730,y=300)
        sf.mob=Entry(sf.regf2,bg="white",width=15,font=("cooper black",18),bd=5)
        sf.mob.place(x=920,y=300)
        
        sf.bc=Button(sf.regf2,text="Back",cursor="hand2",command=lambda:sf.Login(),fg="white",bg="#0b1335",font=("cooper black",18),bd=5)
        sf.bc.place(x=370,y=370)
        sf.rg=Button(sf.regf2,text="Register",cursor="hand2",fg="white",bg="#0b1335",command=lambda:sf.Regdatabase(),font=("cooper black",18),bd=5)
        sf.rg.place(x=610,y=370)
        
        def clear():
            sf.usern.delete(0,END)
            sf.passd.delete(0,END)
            sf.first.delete(0,END)
            sf.last.delete(0,END)
            sf.email.delete(0,END)
            sf.mob.delete(0,END)
            
        sf.cl=Button(sf.regf2,text="Clear",cursor="hand2",fg="white",bg="#0b1335",command=lambda:clear(),font=("cooper black",18),bd=5)
        sf.cl.place(x=910,y=370)
        sf.regf2.pack(fill=BOTH,expand=1)
        sf.scr.mainloop()
        
    def resultreg(sf):
        sf.reguser=sf.usern.get()
        sf.regpasd=sf.passd.get()
        sf.firstname=sf.first.get()
        sf.lastname=sf.last.get()
        sf.Email=sf.email.get()
        sf.Mob=sf.mob.get()
        return sf.reguser,sf.regpasd,sf.firstname,sf.lastname,sf.Email,sf.Mob

#--  page 7------
    def pizmain(sf):
        sf.scr.destroy()
        sf.scr=Tk()
        sf.scr.title("ShruShravu'sPizzeria")
        sf.scr.geometry("1366x768")
        sf.pizf1=Frame(sf.scr,height=150,width=1366,bg="#f2e8b8")
        sf.c=Canvas(sf.pizf1,height=150,bg="#f2e8b8",width=1366)
        sf.c.pack()
        
        try:
            sf.logo=PhotoImage(file="Images/shru.png")
            sf.c.create_image(683,75,image=sf.logo)
        except Exception as e:
            print(f"✗ Main page logo loading failed: {e}")
            sf.c.create_text(683,75,text="ShruShravu's Pizzeria",fill="black",font=("Cooper Black",24))
        
        sf.out=Button(sf.pizf1,text="Log Out",command=lambda:sf.Login(),bg="#0b1335",cursor="hand2",fg="white",font=("default",16))
        sf.out.place(x=1200,y=100)
        sf.pizf1.pack(fill=BOTH,expand=1)

        sf.pizf2=Frame(sf.scr,height=618,width=1366)
        sf.c=Canvas(sf.pizf2,height=618,width=1366,bg="#d3ede6")
        sf.c.pack()
        sf.c.create_rectangle(400,120,966,470,fill="#d3ede6",outline="white",width=2)
        
        # Try to load delivery and pickup images
        try:
            sf.deli=PhotoImage(file="Images/delivery.png")
            sf.c.create_image(540,260,image=sf.deli)
            print("✓ Delivery image loaded")
        except Exception as e:
            print(f"✗ Delivery image loading failed: {e}")
            sf.c.create_rectangle(405,125,678,465,outline="black",width=2,fill="#f0f0f0")
            sf.c.create_text(541,200,text="DELIVERY",font=("Cooper Black",20),fill="black")
        
        try:
            sf.pic=PhotoImage(file="Images/pick.png")
            sf.c.create_image(825,260,image=sf.pic)
            print("✓ Pickup image loaded")
        except Exception as e:
            print(f"✗ Pickup image loading failed: {e}")
            sf.c.create_rectangle(688,125,960,465,outline="black",width=2,fill="#f0f0f0")
            sf.c.create_text(824,200,text="PICKUP",font=("Cooper Black",20),fill="black")
        
        sf.de=Button(sf.pizf2,text="Delivery",cursor="hand2",fg="white",command=lambda:sf.menulist("deli"),bg="#0b1335",font=("default",20),bd=5)
        sf.de.place(x=480,y=400)
        sf.pu=Button(sf.pizf2,text="Pick Up",cursor="hand2",fg="white",command=lambda:sf.menulist("pick"),bg="#0b1335",font=("default",20),bd=5)
        sf.pu.place(x=770,y=400)
        sf.pizf2.pack(fill=BOTH,expand=1)
        sf.scr.mainloop()

#--  page 6------        
    def menulist(sf,x):
        sf.x=x
        sf.scr.destroy()
        sf.scr=Tk()
        sf.scr.title("ShruShravu'sPizzeria")
        sf.scr.geometry("1366x768")
        sf.menuf1=Frame(sf.scr,height=150,width=1366,bg="#f2e8b8")
        sf.c=Canvas(sf.menuf1,height=150,width=1366,bg="#f2e8b8")
        sf.c.pack()
        
        try:
            sf.logo=PhotoImage(file="Images/shru.png")
            sf.c.create_image(683,75,image=sf.logo)
        except Exception as e:
            print(f"✗ Menu logo loading failed: {e}")
            sf.c.create_text(683,75,text="ShruShravu's Pizzeria",fill="black",font=("Cooper Black",24))
        
        sf.home=Button(sf.menuf1,text="Log Out",command=lambda:sf.Login(),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",16,'bold'))
        sf.home.place(x=1000,y=90)
        sf.localtime=time.asctime(time.localtime(time.time()))
        sf.c.create_text(1000,50,text=sf.localtime,fill="black",font=("default",16))
        sf.menuf1.pack(fill=BOTH,expand=1)

        sf.menuf2=Frame(sf.scr,height=618,width=1366)
        sf.c=Canvas(sf.menuf2,height=618,width=1366,bg="#d3ede6")
        sf.c.pack()
        sf.c.create_rectangle(50, 140, 1316, 420,fill="#d3ede6",outline="white",width=6)
        
        # Load menu category images
        try:
            sf.veg=PhotoImage(file="Images/veg.png")
            sf.c.create_image(230,250,image=sf.veg)
            print("✓ Veg pizza image loaded")
        except Exception as e:
            print(f"✗ Veg pizza image loading failed: {e}")
            sf.c.create_rectangle(100,180,360,320,fill="#90EE90",outline="black",width=2)
            sf.c.create_text(230,250,text="VEG\nPIZZA",font=("Cooper Black",16),fill="black")
        
        sf.vegbut=Button(sf.menuf2,text="Veg Pizza",cursor="hand2",fg="white",command=lambda:sf.vegpizza(sf.x),bg="#0b1335",bd=5,font=("default",18,'bold'))
        sf.vegbut.place(x=170,y=350)
        
        try:
            sf.nonveg=PhotoImage(file="Images/Non.png")
            sf.c.create_image(530,250,image=sf.nonveg)
            print("✓ Non-veg pizza image loaded")
        except Exception as e:
            print(f"✗ Non-veg pizza image loading failed: {e}")
            sf.c.create_rectangle(400,180,660,320,fill="#FFB6C1",outline="black",width=2)
            sf.c.create_text(530,250,text="NON-VEG\nPIZZA",font=("Cooper Black",16),fill="black")
        
        sf.nonvegbut=Button(sf.menuf2,text="Non-Veg Pizza",cursor="hand2",fg="white",command=lambda:sf.nonvegpiz(sf.x),bg="#0b1335",bd=5,font=("default",18,'bold'))
        sf.nonvegbut.place(x=440,y=350)
        
        try:
            sf.chi=PhotoImage(file="Images/chiken.png")
            sf.c.create_image(830,250,image=sf.chi)
            print("✓ Chicken image loaded")
        except Exception as e:
            print(f"✗ Chicken image loading failed: {e}")
            sf.c.create_rectangle(700,180,960,320,fill="#FFA500",outline="black",width=2)
            sf.c.create_text(830,250,text="SPECIAL\nCHICKEN",font=("Cooper Black",16),fill="black")
        
        sf.chibut=Button(sf.menuf2,text="Special Chicken",cursor="hand2",fg="white",command=lambda:sf.SpecialChi(sf.x),bg="#0b1335",bd=5,font=("default",18,'bold'))
        sf.chibut.place(x=730,y=350)
        
        try:
            sf.side=PhotoImage(file="Images/extra.png")
            sf.c.create_image(1130,250,image=sf.side)
            print("✓ Sides image loaded")
        except Exception as e:
            print(f"✗ Sides image loading failed: {e}")
            sf.c.create_rectangle(1000,180,1260,320,fill="#87CEEB",outline="black",width=2)
            sf.c.create_text(1130,250,text="SIDES &\nBEVERAGES",font=("Cooper Black",16),fill="black")
        
        sf.sidebut=Button(sf.menuf2,text="Sides and Beverages",cursor="hand2",fg="white",command=lambda:sf.sidebev(sf.x),bg="#0b1335",bd=5,font=("default",18,'bold'))
        sf.sidebut.place(x=1000,y=350)
        sf.menuf2.pack(fill=BOTH,expand=1)
        sf.scr.mainloop()

#--  page 8------
    def vegpizza(sf,x):
        sf.x=x
        sf.scr.destroy()
        sf.scr=Tk()
        sf.scr.title("ShruShravu'sPizzeria")
        sf.scr.geometry("1366x768")
        sf.vegf1=Frame(sf.scr,height=150,width=1366,bg="#f2e8b8")
        sf.c=Canvas(sf.vegf1,height=150,width=1366,bg="#f2e8b8")
        sf.c.pack()
        
        try:
            sf.logo=PhotoImage(file="Images/shru.png")
            sf.c.create_image(683,75,image=sf.logo)
        except Exception as e:
            print(f"✗ Veg pizza logo loading failed: {e}")
            sf.c.create_text(683,75,text="ShruShravu's Pizzeria",fill="black",font=("Cooper Black",24))
        
        sf.home=Button(sf.vegf1,text="Log Out",command=lambda:sf.Login(),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",16,'bold'))
        sf.home.place(x=1000,y=90)
        sf.vegf1.pack(fill=BOTH,expand=1)

        sf.vegf2=Frame(sf.scr,height=618,width=1366)
        sf.c=Canvas(sf.vegf2,height=618,width=1366,bg="#d3ede6")
        sf.c.pack()
        sf.log=Label(sf.vegf2,text="VEG PIZZA",bg="#9db1f2",font=("Cooper Black",22))
        sf.log.place(x=600,y=4)
        sf.c.create_rectangle(400, 40, 966, 540,fill="#d3ede6",outline="white",width=6)
        
        sf.q1=StringVar()
        sf.q2=StringVar()
        sf.q3=StringVar()
        sf.q4=StringVar()
        sf.q1.set("0")
        sf.q2.set("0")
        sf.q3.set("0")
        sf.q4.set("0")
        
        # Pizza items with proper image loading
        pizza_data = [
            ("Deluxe Veggie", "₹450/₹650/₹250", sf.q1, 450, 650, 250, "Images/deluxe.png"),
            ("Veg Vaganza", "₹400/₹600/₹250", sf.q2, 400, 600, 250, "Images/extravaganza.png"),
            ("5 Pepper", "₹385/₹550/₹225", sf.q3, 385, 550, 225, "Images/5-pepper-veg-pizza.png"),
            ("Margherita", "₹195/₹385/₹99", sf.q4, 195, 385, 99, "Images/Margherit.png")
        ]
        
        y_pos = 50
        sf.radio_vars = []
        sf.pizza_images = []
        
        for i, (name, price, qty_var, med_price, lg_price, reg_price, img_path) in enumerate(pizza_data):
            # Create rectangle for pizza item
            sf.c.create_rectangle(405, y_pos, 960, y_pos+120, width=2, fill="#f0f0f0")
            
            # Try to load pizza image
            try:
                pizza_img = PhotoImage(file=img_path)
                sf.pizza_images.append(pizza_img)  # Keep reference to prevent garbage collection
                sf.c.create_image(470, y_pos+60, image=pizza_img)
                print(f"✓ {name} image loaded from {img_path}")
            except Exception as e:
                print(f"✗ {name} image loading failed from {img_path}: {e}")
                # Create a colored rectangle as fallback
                colors = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4"]
                sf.c.create_rectangle(420, y_pos+20, 520, y_pos+100, fill=colors[i], outline="black")
                sf.c.create_text(470, y_pos+60, text=name[:3], font=("Arial", 12, "bold"))
            
            sf.c.create_text(650, y_pos+30, text=name, fill="#000000", font=("Cooper Black",20))
            sf.c.create_text(860, y_pos+30, text=price, fill="#ff3838", font=("default",17,'bold'))
            
            # Size selection
            radio_var = IntVar()
            radio_var.set(10)  # Default to medium
            sf.radio_vars.append(radio_var)
            
            r1 = Radiobutton(sf.vegf2, text="Medium", value=10, variable=radio_var)
            r1.place(x=550, y=y_pos+50)
            r2 = Radiobutton(sf.vegf2, text="Large", value=20, variable=radio_var)
            r2.place(x=650, y=y_pos+50)
            r3 = Radiobutton(sf.vegf2, text="Regular", value=30, variable=radio_var)
            r3.place(x=750, y=y_pos+50)
            
            # Quantity
            sf.c.create_text(590, y_pos+100, text="Quantity : ", fill="#000000", font=("default",12))
            qty_entry = Entry(sf.vegf2, textvariable=qty_var, bg="#aae2d7", font=("default",12), width=4)
            qty_entry.place(x=650, y=y_pos+90)
            
            # Add button with proper closure
            def make_add_func(idx, pizza_name, med_p, lg_p, reg_p):
                def add_func():
                    size_val = sf.radio_vars[idx].get()
                    qty_str = pizza_data[idx][2].get()
                    
                    if qty_str and qty_str.isdigit() and int(qty_str) > 0:
                        if size_val == 10:
                            size = "Medium"
                            price = med_p
                        elif size_val == 20:
                            size = "Large"
                            price = lg_p
                        else:
                            size = "Regular"
                            price = reg_p
                        
                        total_price = price * int(qty_str)
                        sf.addlist([pizza_name, size, qty_str, total_price])
                    else:
                        messagebox.showwarning("Invalid Quantity", "Please enter a valid quantity")
                return add_func
            
            add_btn = Button(sf.vegf2, text="ADD", command=make_add_func(i, name, med_price, lg_price, reg_price),
                           bg="#0b1335", cursor="hand2", fg="white", bd=4, font=("default",12,'bold'))
            add_btn.place(x=850, y=y_pos+70)
            
            y_pos += 120

        sf.con=Button(sf.vegf2,text="Confirm Order",command=lambda:sf.Orderde(sf.x),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",18,'bold'))
        sf.con.place(x=1050,y=250)
        sf.more=Button(sf.vegf2,text="Add More..",command=lambda:sf.menulist(sf.x),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",18,'bold'))
        sf.more.place(x=1050,y=350)
        sf.vegf2.pack(fill=BOTH,expand=1)
        sf.scr.mainloop()

##----page 9 ------
    def addlist(sf,q):
        if len(q) >= 3 and str(q[2]).isdigit() and int(q[2]) > 0:
            sf.cartlist.append(q)
            sf.amount = sf.amount + q[-1]
            messagebox.showinfo("Cart","Item Successfully added")
        else:
            messagebox.showwarning("Cart","Enter Valid Quantity to add")
        print(f"Cart: {sf.cartlist}, Total: {sf.amount}")

#--  page 10------
    def nonvegpiz(sf,x):
        sf.x=x
        sf.scr.destroy()
        sf.scr=Tk()
        sf.scr.title("ShruShravu'sPizzeria")
        sf.scr.geometry("1366x768")
        sf.nonvegf1=Frame(sf.scr,height=150,width=1366,bg="#f2e8b8")
        sf.c=Canvas(sf.nonvegf1,height=150,width=1366,bg="#f2e8b8")
        sf.c.pack()
        
        try:
            sf.logo=PhotoImage(file="Images/shru.png")
            sf.c.create_image(683,75,image=sf.logo)
        except Exception as e:
            print(f"✗ Non-veg pizza logo loading failed: {e}")
            sf.c.create_text(683,75,text="ShruShravu's Pizzeria",fill="black",font=("Cooper Black",24))
        
        sf.home=Button(sf.nonvegf1,text="Log Out",command=lambda:sf.Login(),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",16,'bold'))
        sf.home.place(x=1000,y=90)
        sf.nonvegf1.pack(fill=BOTH,expand=1)

        sf.nonvegf2=Frame(sf.scr,height=618,width=1366)
        sf.c=Canvas(sf.nonvegf2,height=618,width=1366,bg="#d3ede6")
        sf.c.pack()
        sf.log=Label(sf.nonvegf2,text="NON-VEG PIZZA",bg="#9db1f2",font=("Cooper Black",22))
        sf.log.place(x=580,y=4)
        sf.c.create_rectangle(400, 40, 966, 540,fill="#d3ede6",outline="white",width=6)
        
        sf.q5=StringVar()
        sf.q6=StringVar()
        sf.q7=StringVar()
        sf.q8=StringVar()
        sf.q5.set("0")
        sf.q6.set("0")
        sf.q7.set("0")
        sf.q8.set("0")
        
        # Non-veg pizzas
        pizza_data = [
            ("Non-Veg Supreme", "₹450/₹650/₹250", sf.q5, 450, 650, 250, "Images/Non-Veg_Supreme.png"),
            ("Chicken Tikka", "₹400/₹600/₹250", sf.q6, 400, 600, 250, "Images/nonChicken_Tikka.png"),
            ("Chicken Sausage", "₹385/₹550/₹225", sf.q7, 385, 550, 225, "Images/non-Chicken_Sausage.png"),
            ("Chicken Peri", "₹195/₹385/₹99", sf.q8, 195, 385, 99, "Images/no-LoadedL.png")
        ]
        
        y_pos = 50
        sf.radio_vars = []
        sf.pizza_images = []
        
        for i, (name, price, qty_var, med_price, lg_price, reg_price, img_path) in enumerate(pizza_data):
            sf.c.create_rectangle(405, y_pos, 960, y_pos+120, width=2, fill="#f0f0f0")
            
            # Try to load pizza image
            try:
                pizza_img = PhotoImage(file=img_path)
                sf.pizza_images.append(pizza_img)
                sf.c.create_image(470, y_pos+60, image=pizza_img)
                print(f"✓ {name} image loaded from {img_path}")
            except Exception as e:
                print(f"✗ {name} image loading failed from {img_path}: {e}")
                colors = ["#FF8A80", "#FF5722", "#E65100", "#BF360C"]
                sf.c.create_rectangle(420, y_pos+20, 520, y_pos+100, fill=colors[i], outline="black")
                sf.c.create_text(470, y_pos+60, text=name[:3], font=("Arial", 12, "bold"))
            
            sf.c.create_text(650, y_pos+30, text=name, fill="#000000", font=("Cooper Black",20))
            sf.c.create_text(860, y_pos+30, text=price, fill="#ff3838", font=("default",17,'bold'))
            
            radio_var = IntVar()
            radio_var.set(10)
            sf.radio_vars.append(radio_var)
            
            r1 = Radiobutton(sf.nonvegf2, text="Medium", value=10, variable=radio_var)
            r1.place(x=550, y=y_pos+50)
            r2 = Radiobutton(sf.nonvegf2, text="Large", value=20, variable=radio_var)
            r2.place(x=650, y=y_pos+50)
            r3 = Radiobutton(sf.nonvegf2, text="Regular", value=30, variable=radio_var)
            r3.place(x=750, y=y_pos+50)
            
            sf.c.create_text(590, y_pos+100, text="Quantity : ", fill="#000000", font=("default",12))
            qty_entry = Entry(sf.nonvegf2, textvariable=qty_var, bg="#aae2d7", font=("default",12), width=4)
            qty_entry.place(x=650, y=y_pos+90)
            
            def make_add_func(idx, pizza_name, med_p, lg_p, reg_p):
                def add_func():
                    size_val = sf.radio_vars[idx].get()
                    qty_str = pizza_data[idx][2].get()
                    
                    if qty_str and qty_str.isdigit() and int(qty_str) > 0:
                        if size_val == 10:
                            size = "Medium"
                            price = med_p
                        elif size_val == 20:
                            size = "Large"
                            price = lg_p
                        else:
                            size = "Regular"
                            price = reg_p
                        
                        total_price = price * int(qty_str)
                        sf.addlist([pizza_name, size, qty_str, total_price])
                    else:
                        messagebox.showwarning("Invalid Quantity", "Please enter a valid quantity")
                return add_func
            
            add_btn = Button(sf.nonvegf2, text="ADD", command=make_add_func(i, name, med_price, lg_price, reg_price),
                           bg="#0b1335", cursor="hand2", fg="white", bd=4, font=("default",12,'bold'))
            add_btn.place(x=850, y=y_pos+70)
            
            y_pos += 120

        sf.con=Button(sf.nonvegf2,text="Confirm Order",command=lambda:sf.Orderde(sf.x),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",18,'bold'))
        sf.con.place(x=1050,y=250)
        sf.more=Button(sf.nonvegf2,text="Add More..",command=lambda:sf.menulist(sf.x),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",18,'bold'))
        sf.more.place(x=1050,y=350)
        sf.nonvegf2.pack(fill=BOTH,expand=1)
        sf.scr.mainloop()

#--  page 11------
    def SpecialChi(sf,x):
        sf.x=x
        sf.scr.destroy()
        sf.scr=Tk()
        sf.scr.title("ShruShravu'sPizzeria")
        sf.scr.geometry("1366x768")
        sf.spef1=Frame(sf.scr,height=150,width=1366,bg="#f2e8b8")
        sf.c=Canvas(sf.spef1,height=150,width=1366,bg="#f2e8b8")
        sf.c.pack()
        
        try:
            sf.logo=PhotoImage(file="Images/shru.png")
            sf.c.create_image(683,75,image=sf.logo)
        except Exception as e:
            print(f"✗ Special chicken logo loading failed: {e}")
            sf.c.create_text(683,75,text="ShruShravu's Pizzeria",fill="black",font=("Cooper Black",24))
        
        sf.home=Button(sf.spef1,text="Log Out",command=lambda:sf.Login(),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",16,'bold'))
        sf.home.place(x=1000,y=90)
        sf.spef1.pack(fill=BOTH,expand=1)

        sf.spef2=Frame(sf.scr,height=618,width=1366)
        sf.c=Canvas(sf.spef2,height=618,width=1366,bg="#d3ede6")
        sf.c.pack()
        sf.log=Label(sf.spef2,text="SPECIALTY CHICKEN",bg="#9db1f2",font=("Cooper Black",22))
        sf.log.place(x=540,y=4)
        sf.c.create_rectangle(400, 40, 966, 420,fill="#d3ede6",outline="white",width=6)
        
        sf.q9=StringVar()
        sf.q10=StringVar()
        sf.q11=StringVar()
        sf.q9.set("0")
        sf.q10.set("0")
        sf.q11.set("0")
        
        # Special chicken items
        items_data = [
            ("Roasted Chicken", "₹109", sf.q9, 109, "Images/roasted.png"),
            ("Chicken Meatballs", "₹99", sf.q10, 99, "Images/chicken-meatballs.jpg"),
            ("Boneless Chicken", "₹139", sf.q11, 139, "Images/Boneless-Chicken-wings-192x192.png")
        ]
        
        y_pos = 50
        sf.chicken_images = []
        
        for i, (name, price, qty_var, item_price, img_path) in enumerate(items_data):
            sf.c.create_rectangle(405, y_pos, 960, y_pos+120, width=2, fill="#f0f0f0")
            
            # Try to load chicken image
            try:
                chicken_img = PhotoImage(file=img_path)
                sf.chicken_images.append(chicken_img)
                sf.c.create_image(470, y_pos+60, image=chicken_img)
                print(f"✓ {name} image loaded from {img_path}")
            except Exception as e:
                print(f"✗ {name} image loading failed from {img_path}: {e}")
                colors = ["#FFA726", "#FF7043", "#FF5722"]
                sf.c.create_rectangle(420, y_pos+20, 520, y_pos+100, fill=colors[i], outline="black")
                sf.c.create_text(470, y_pos+60, text=name[:4], font=("Arial", 12, "bold"))
            
            sf.c.create_text(650, y_pos+30, text=name, fill="#000000", font=("Cooper Black",20))
            sf.c.create_text(875, y_pos+30, text=price, fill="#ff3838", font=("default",17,'bold'))
            sf.c.create_text(590, y_pos+70, text="Quantity : ", fill="#000000", font=("default",12))
            
            qty_entry = Entry(sf.spef2, textvariable=qty_var, bg="#aae2d7", font=("default",12), width=4)
            qty_entry.place(x=650, y=y_pos+60)
            
            def make_add_func(item_name, item_p, qty_v):
                def add_func():
                    qty_str = qty_v.get()
                    if qty_str and qty_str.isdigit() and int(qty_str) > 0:
                        total_price = item_p * int(qty_str)
                        sf.addlist([item_name, qty_str, total_price])
                    else:
                        messagebox.showwarning("Invalid Quantity", "Please enter a valid quantity")
                return add_func
            
            add_btn = Button(sf.spef2, text="ADD", command=make_add_func(name, item_price, qty_var),
                           bg="#0b1335", cursor="hand2", fg="white", bd=4, font=("default",12,'bold'))
            add_btn.place(x=850, y=y_pos+70)
            
            y_pos += 120

        sf.con=Button(sf.spef2,text="Confirm Order",command=lambda:sf.Orderde(sf.x),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",18,'bold'))
        sf.con.place(x=600,y=430)
        sf.more=Button(sf.spef2,text="Add More..",command=lambda:sf.menulist(sf.x),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",16,'bold'))
        sf.more.place(x=630,y=500)
        sf.spef2.pack(fill=BOTH,expand=1)
        sf.scr.mainloop()

#--  page 12------
    def sidebev(sf,x):
        sf.x=x
        sf.scr.destroy()
        sf.scr=Tk()
        sf.scr.title("ShruShravu'sPizzeria")
        sf.scr.geometry("1366x768")
        sf.sidef1=Frame(sf.scr,height=150,width=1366,bg="#f2e8b8")
        sf.c=Canvas(sf.sidef1,height=150,width=1366,bg="#f2e8b8")
        sf.c.pack()
        
        try:
            sf.logo=PhotoImage(file="Images/shru.png")
            sf.c.create_image(683,75,image=sf.logo)
        except Exception as e:
            print(f"✗ Sides logo loading failed: {e}")
            sf.c.create_text(683,75,text="ShruShravu's Pizzeria",fill="black",font=("Cooper Black",24))
        
        sf.home=Button(sf.sidef1,text="Log Out",command=lambda:sf.Login(),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",16,'bold'))
        sf.home.place(x=1000,y=90)
        sf.sidef1.pack(fill=BOTH,expand=1)

        sf.sidef2=Frame(sf.scr,height=618,width=1366)
        sf.c=Canvas(sf.sidef2,height=618,width=1366,bg="#d3ede6")
        sf.c.pack()
        sf.log=Label(sf.sidef2,text="SIDES & BEVERAGES",bg="#9db1f2",font=("Cooper Black",22))
        sf.log.place(x=520,y=4)
        sf.c.create_rectangle(400, 40, 966, 420,fill="#d3ede6",outline="white",width=6)
        
        sf.q12=StringVar()
        sf.q13=StringVar()
        sf.q14=StringVar()
        sf.q12.set("0")
        sf.q13.set("0")
        sf.q14.set("0")
        
        # Sides and beverages
        items_data = [
            ("Coke Mobile", "₹45", sf.q12, 45, "Images/coke.png"),
            ("Burger Pizza", "₹99", sf.q13, 99, "Images/burger.png"),
            ("White Pasta", "₹135", sf.q14, 135, "Images/white.png")
        ]
        
        y_pos = 50
        sf.sides_images = []
        
        for i, (name, price, qty_var, item_price, img_path) in enumerate(items_data):
            sf.c.create_rectangle(405, y_pos, 960, y_pos+120, width=2, fill="#f0f0f0")
            
            # Try to load sides image
            try:
                sides_img = PhotoImage(file=img_path)
                sf.sides_images.append(sides_img)
                sf.c.create_image(470, y_pos+60, image=sides_img)
                print(f"✓ {name} image loaded from {img_path}")
            except Exception as e:
                print(f"✗ {name} image loading failed from {img_path}: {e}")
                colors = ["#42A5F5", "#66BB6A", "#FFCA28"]
                sf.c.create_rectangle(420, y_pos+20, 520, y_pos+100, fill=colors[i], outline="black")
                sf.c.create_text(470, y_pos+60, text=name[:4], font=("Arial", 12, "bold"))
            
            sf.c.create_text(650, y_pos+30, text=name, fill="#000000", font=("Cooper Black",20))
            sf.c.create_text(875, y_pos+30, text=price, fill="#ff3838", font=("default",17,'bold'))
            sf.c.create_text(590, y_pos+70, text="Quantity : ", fill="#000000", font=("default",12))
            
            qty_entry = Entry(sf.sidef2, textvariable=qty_var, bg="#aae2d7", font=("default",12), width=4)
            qty_entry.place(x=650, y=y_pos+60)
            
            def make_add_func(item_name, item_p, qty_v):
                def add_func():
                    qty_str = qty_v.get()
                    if qty_str and qty_str.isdigit() and int(qty_str) > 0:
                        total_price = item_p * int(qty_str)
                        sf.addlist([item_name, qty_str, total_price])
                    else:
                        messagebox.showwarning("Invalid Quantity", "Please enter a valid quantity")
                return add_func
            
            add_btn = Button(sf.sidef2, text="ADD", command=make_add_func(name, item_price, qty_var),
                           bg="#0b1335", cursor="hand2", fg="white", bd=4, font=("default",12,'bold'))
            add_btn.place(x=850, y=y_pos+70)
            
            y_pos += 120

        sf.con=Button(sf.sidef2,text="Confirm Order",command=lambda:sf.Orderde(sf.x),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",18,'bold'))
        sf.con.place(x=600,y=430)
        sf.more=Button(sf.sidef2,text="Add More..",command=lambda:sf.menulist(sf.x),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",16,'bold'))
        sf.more.place(x=630,y=500)
        sf.sidef2.pack(fill=BOTH,expand=1)
        sf.scr.mainloop()

#--  page 13------
    def Address(sf,x):
        sf.x=x
        sf.scr.destroy()
        sf.scr=Tk()
        sf.scr.title("ShruShravu'sPizzeria")
        sf.scr.geometry("1366x768")
        sf.addf1=Frame(sf.scr,height=150,width=1366,bg="#f2e8b8")
        sf.c=Canvas(sf.addf1,height=150,width=1366,bg="#f2e8b8")
        sf.c.pack()
        
        try:
            sf.logo=PhotoImage(file="Images/shru.png")
            sf.c.create_image(683,75,image=sf.logo)
        except Exception as e:
            print(f"✗ Address logo loading failed: {e}")
            sf.c.create_text(683,75,text="ShruShravu's Pizzeria",fill="black",font=("Cooper Black",24))
        
        sf.out=Button(sf.addf1,text="Log Out",command=lambda:sf.Login(),bg="#0b1335",cursor="hand2",fg="white",font=("default",16))
        sf.out.place(x=1200,y=100)
        sf.addf1.pack(fill=BOTH,expand=1)

        sf.addf2=Frame(sf.scr,height=618,width=1366)
        sf.c=Canvas(sf.addf2,height=618,width=1366,bg="#d3ede6")
        sf.c.pack()
        sf.log=Label(sf.addf2,text="Address",fg="white",bg="#0b1335",width=20,font=("default",27))
        sf.log.place(x=480,y=110)
        sf.c.create_rectangle(150,100,1216,450,fill="#d3ede6",outline="white",width=6)
        
        sf.lab1=Label(sf.addf2,text="City",bg="#d3ede6",font=("cooper black",18))
        sf.lab1.place(x=190,y=200)
        sf.city=Entry(sf.addf2,bg="white",width=15,font=("default",18),bd=5)
        sf.city.place(x=430,y=200)
        sf.lab2=Label(sf.addf2,text="Locality",bg="#d3ede6",font=("cooper black",18))
        sf.lab2.place(x=730,y=200)
        sf.loc=Entry(sf.addf2,bg="white",width=15,font=("default",18),bd=5)
        sf.loc.place(x=918,y=200)
        sf.lab3=Label(sf.addf2,text="Building Name",bg="#d3ede6",font=("cooper black",18))
        sf.lab3.place(x=190,y=250)
        sf.buil=Entry(sf.addf2,bg="white",width=15,font=("default",18),bd=5)
        sf.buil.place(x=430,y=250)
        sf.lab4=Label(sf.addf2,text="House No.",bg="#d3ede6",font=("cooper black",18))
        sf.lab4.place(x=730,y=250)
        sf.hou=Entry(sf.addf2,bg="white",width=15,font=("default",18),bd=5)
        sf.hou.place(x=918,y=250)
        sf.lab5=Label(sf.addf2,text="Landmark",bg="#d3ede6",font=("cooper black",18))
        sf.lab5.place(x=190,y=300)
        sf.lan=Entry(sf.addf2,bg="white",width=15,font=("default",18),bd=5)
        sf.lan.place(x=430,y=300)
        
        sf.bc=Button(sf.addf2,text="Back",command=lambda:sf.Orderde(sf.x),cursor="hand2",fg="white",bg="#0b1335",font=("default",18),bd=5)
        sf.bc.place(x=370,y=370)
        sf.rg=Button(sf.addf2,text="Order Now",command=lambda:sf.orderpay(sf.x),cursor="hand2",fg="white",bg="#0b1335",font=("default",18),bd=5)
        sf.rg.place(x=610,y=370)
        
        def clear():
            sf.city.delete(0,END)
            sf.loc.delete(0,END)
            sf.buil.delete(0,END)
            sf.hou.delete(0,END)
            sf.lan.delete(0,END)
            
        sf.cl=Button(sf.addf2,text="Clear",command=lambda:clear(),cursor="hand2",fg="white",bg="#0b1335",font=("default",18),bd=5)
        sf.cl.place(x=910,y=370)
        sf.addf2.pack(fill=BOTH,expand=1)
        sf.scr.mainloop()

#--  page 14------
    def Orderde(sf,x):
        sf.x=x
        sf.scr.destroy()
        sf.scr=Tk()
        sf.scr.title("ShruShravu'sPizzeria")
        sf.scr.geometry("1366x768")
        sf.ordf1=Frame(sf.scr,height=150,width=1366,bg="#f2e8b8")
        sf.c=Canvas(sf.ordf1,height=150,width=1366,bg="#f2e8b8")
        sf.c.pack()
        
        try:
            sf.logo=PhotoImage(file="Images/shru.png")
            sf.c.create_image(683,75,image=sf.logo)
        except Exception as e:
            print(f"✗ Order logo loading failed: {e}")
            sf.c.create_text(683,75,text="ShruShravu's Pizzeria",fill="black",font=("Cooper Black",24))
        
        sf.home=Button(sf.ordf1,text="Log Out",command=lambda:sf.Login(),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",16,'bold'))
        sf.home.place(x=1000,y=90)
        sf.ordf1.pack(fill=BOTH,expand=1)
        
        sf.ordf2=Frame(sf.scr,height=618,width=1366)
        sf.c=Canvas(sf.ordf2,height=618,width=1366,bg="#d3ede6")
        sf.c.pack()
        sf.log=Label(sf.ordf2,text="YOUR ORDER",bg="#9db1f2",font=("Cooper Black",22))
        sf.log.place(x=450,y=4)
        sf.c.create_rectangle(250, 50, 800, 500,fill="#d3ede6",outline="white",width=6)
        
        sf.amt=sf.amount
        sf.text="Total : ₹"+str(sf.amt)
        sf.tot=Label(sf.ordf2,text=sf.text,bg="#f2da9d",width=12,font=("Cooper Black",22))
        sf.tot.place(x=900,y=250)
        
        if sf.x=="deli":
            sf.y=sf.Address
        if sf.x=="pick":
            sf.y=sf.orderpay
            
        sf.pay=Button(sf.ordf2,text="Pay",command=lambda:sf.y(sf.x),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",18,'bold'))
        sf.pay.place(x=900,y=300)
        sf.exi=Button(sf.ordf2,text="Add more",command=lambda:sf.menulist(sf.x),bg="#0b1335",cursor="hand2",fg="white",bd=5,font=("default",18,'bold'))
        sf.exi.place(x=1070,y=300)
        
        # Display cart items with proper string formatting
        sf.c.create_text(525,80,text="Items\t\tSize\tQty\tPrice",font=("cooper black",16))
        sf.c.create_text(525,90,text="_"*50,font=("cooper black",16))
        y=110
        for i in sf.cartlist:
            if len(i) == 4:  # Pizza with size
                s = f"{i[0]}\t{i[1]}\t{i[2]}\t₹{i[3]}"
            else:  # Special items without size
                s = f"{i[0]}\t\t\t{i[1]}\t₹{i[2]}"
            sf.c.create_text(525,y,text=s,font=("default",14))
            y += 25
            
        sf.ordf2.pack(fill=BOTH,expand=1)
        sf.scr.mainloop()

    def orderpay(sf,x):
        messagebox.showinfo("Payment", "Order placed successfully! Payment method will be implemented soon.")
        sf.cartlist = []
        sf.amount = 0
        sf.Login()

 #-----  database-------               
    def logindatabase(sf):
        sf.credlog=sf.resultlog()
        sf.con=connect("pizza.db")
        sf.cur=sf.con.cursor()
        try:
            sf.cur.execute("create table customer(username varchar(50) not null,password varchar(50) not null,first varchar(50) not null,last varchar(50) not null,email varchar(50),mob varchar(50) not null)")
            sf.con.commit()
        except:
            pass
        
        x=sf.cur.execute("select count(*) from customer where username=? and password=?",(sf.credlog[0],sf.credlog[1]))
        if list(x)[0][0]==0:
            if sf.credlog[0]=="" or sf.credlog[1]=="":
                messagebox.showinfo("Login","Empty Entry is not allowed")
            else:
                messagebox.showinfo("Login","You are Not Registered Yet")
        else:
            messagebox.showinfo("Login","You have Successfully Log In\nWelcome to the ShruShravu'sPizzeria")            
            sf.pizmain()
        sf.con.close()

    def Regdatabase(sf):
        sf.credreg=sf.resultreg()
        sf.con=connect("pizza.db")
        sf.cur=sf.con.cursor()
        try:
            sf.cur.execute("create table customer(username varchar(50) not null,password varchar(50) not null,first varchar(50) not null,last varchar(50) not null,email varchar(50),mob varchar(50) not null)")
            sf.con.commit()
        except:
            pass
        
        x=sf.cur.execute("select count(*) from customer where username=? or mob=?",(sf.credreg[0],sf.credreg[5]))
        if list(x)[0][0]==0:
            if sf.credreg[0]=="" or sf.credreg[1]=="" or sf.credreg[2]=="" or sf.credreg[3]=="" or sf.credreg[5]=="":
                messagebox.showinfo("Register","Empty Entry is not Allowed (except Email)")
            else:
                sf.cur.execute("insert into customer values(?,?,?,?,?,?)",(sf.credreg[0],sf.credreg[1],sf.credreg[2],sf.credreg[3],sf.credreg[4],sf.credreg[5]))
                sf.con.commit()
                messagebox.showinfo("Register","You are Successfully Registered")
                sf.con.close()
                sf.Login()
        else:
            messagebox.showinfo("Register","Username or Mobile Number Already Exists\nEnter New Details")
            sf.con.close()

# Run the application
if __name__ == "__main__":
    x = Pizza()
    x.main()