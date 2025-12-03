import customtkinter as ctk
#from CTkListbox import*
from tkinter import messagebox #popup box that blocks user interaction
from PIL import Image
import pyglet
pyglet.options['win32_gdi_font'] = True
pyglet.font.add_file('MilvenRegular.otf')

#images
cdHomeImg = "cdImage.jfif"
flower1HomeImg = "flower1.jfif"
butterflyHomeImg = "butterfly.jfif"

#load images
cdHomeImg = Image.open(cdHomeImg)
flower1Img = Image.open(flower1HomeImg)
butterflyImg = Image.open(butterflyHomeImg)

class pomodoroTimer:
    def __init__(self,root):
        self.root = root
        self.root.title("Pomodoro Timer")
        self.show_home_page()
        self.pause = False
        self.break_time_pause = False
    
    def clear_window(self):
        #remove all widgets from the window
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_home_page(self):
        global time_left
        time_left = 0
        self.pause = False
        self.clear_window()
        

        #Add title
        title = ctk.CTkLabel(self.root, text = "Pomodoro Timer",text_color="white",font=('Milven-Regular',65))
        title.pack(padx=10,pady=30)

        #add title img
        cdImageIcon = ctk.CTkImage(light_image=cdHomeImg, dark_image=cdHomeImg, size=(200,200))
        cdImageIconLabel = ctk.CTkLabel(self.root,image=cdImageIcon,text="")
        cdImageIconLabel.pack(pady=50,padx=20)

        #Start home pg btn
        self.startButton = ctk.CTkButton(self.root,text="Start", command=self.show_timer_page,height=50,width=100,border_color="white",fg_color="transparent",font=('Milven-Regular',25),text_color="white",border_width=2, hover_color="#23262d")
        self.startButton.pack(pady=40)
    
    def show_timer_page(self):
        global timer_label
        #display the tier page
        self.clear_window()

        #Add timer page title
        title = ctk.CTkLabel(self.root, text = "Timer Page",text_color="white",font=('Milven-Regular',50))
        title.pack(padx=10,pady=20)

        #add timer img
        flower1ImgIcon = ctk.CTkImage(light_image=flower1Img, dark_image=flower1Img, size=(150,150))
        flower1ImgIconLabel = ctk.CTkLabel(self.root,image=flower1ImgIcon,text="")
        flower1ImgIconLabel.pack(pady=20,padx=20)

        #timer display
        timer_label = ctk.CTkLabel(self.root, text="25:00", text_color="white", font=('Milven-Regular',80))
        timer_label.pack(pady=20)

        #timer buttons
        button_controll_frame = ctk.CTkFrame(self.root,fg_color="transparent")
        button_controll_frame.place(relx=.5, rely=.9, anchor="center")
        #button_controll_frame.pack(side="left",pady=15,padx=50)

        play_btn = ctk.CTkButton(button_controll_frame,text="▷", command=self.start_timer,height=60,width=20,fg_color="transparent",font=('Milven-Regular',25),text_color="white", hover_color="#23262d",border_width=0)
        pause_btn = ctk.CTkButton(button_controll_frame,text="| |", command=self.pauseTimer,height=60,width=20,fg_color="transparent",font=('Milven-Regular',25),text_color="white", hover_color="#23262d",border_width=0)
        #replay_btn = ctk.CTkButton(button_controll_frame,text="⟲", command=None,height=60,width=20,fg_color="transparent",font=('Milven-Regular',25),text_color="white", hover_color="#23262d",border_width=0)
        back_btn = ctk.CTkButton(button_controll_frame,text="←", command=self.show_home_page,height=60,width=20,fg_color="transparent",font=('Milven-Regular',25),text_color="white", hover_color="#23262d",border_width=0)
        break_btn= ctk.CTkButton(button_controll_frame,width=60,height=40,border_width=2,border_color="white",bg_color="transparent",text="Break",command=self.show_break_page,fg_color="transparent",font=('Milven-Regular',25),text_color="white", hover_color="#23262d")

        play_btn.pack(side='left')
        pause_btn.pack(side='left')
        #replay_btn.pack(side='left')
        back_btn.pack(side='left')
        break_btn.pack(side="right")


        #timer slider
        min_value = 25
        max_value = 50
        step_incr = 5
        num_steps = (max_value-min_value)//step_incr

        slider = ctk.CTkSlider(self.root, from_=min_value, to=max_value,number_of_steps=num_steps, command=self.update_counter)
        slider.place(relx=.5,rely=.8, anchor="center")


    def update_counter(self,value):
        mins = int(value) #getting the minutes of what the timer is set at, taskes the slider val & converts to an int
        #updating timer display on screen
        timer_label.configure(text=f"{mins}:00")

    def start_timer(self):
        global time_left
        self.break_time_left = 0
        try:
            time_left_str = timer_label.cget("text")
            mins, secs = map(int, time_left_str.split(':'))
            time_left = mins * 60 + secs
            self.countdown()
        except ValueError:
            messagebox.showerror("Invalid Input", "Please set a valid time")
    def countdown(self):
        global time_left
        if time_left>0 and self.pause!=True:
            mins, secs = divmod(time_left, 60)
            timer_label.configure(text=f"{mins:02d}:{secs:02d}")
            time_left -= 1
            self.root.after(1000, self.countdown)          
    def pauseTimer(self):
        #self.pause = True
        if self.pause!= True:
            self.pause = True
            
        else:
            self.pause = False
            self.countdown() #continue countdown

#break page

    def show_break_page(self):
        self.clear_window()
        global break_timer_label
        global break_time_left
        break_time_left = 0
        

        #Add break page title
        title = ctk.CTkLabel(self.root, text = "Breaktime",text_color="white",font=('Milven-Regular',50))
        title.pack(padx=10,pady=20)

        #add timer img
        butterflyImgIcon = ctk.CTkImage(light_image=butterflyImg, dark_image=butterflyImg, size=(150,150))
        butterflyImgIconLabel = ctk.CTkLabel(self.root,image=butterflyImgIcon,text="")
        butterflyImgIconLabel.pack(pady=20,padx=20)

        #timer display
        break_timer_label = ctk.CTkLabel(self.root, text="05:00", text_color="white", font=('Milven-Regular',80))
        break_timer_label.pack(pady=20)

        #timer buttons
        button_controll_frame = ctk.CTkFrame(self.root,fg_color="transparent")
        button_controll_frame.place(relx=.5, rely=.9, anchor="center")
        #button_controll_frame.pack(side="left",pady=15,padx=50)

        play_btn = ctk.CTkButton(button_controll_frame,text="▷", command=self.start_break_timer,height=60,width=20,fg_color="transparent",font=('Milven-Regular',25),text_color="white", hover_color="#23262d",border_width=0)
        pause_btn = ctk.CTkButton(button_controll_frame,text="| |", command=self.pause_break_timer,height=60,width=20,fg_color="transparent",font=('Milven-Regular',25),text_color="white", hover_color="#23262d",border_width=0)
        #replay_btn = ctk.CTkButton(button_controll_frame,text="⟲", command=None,height=60,width=20,fg_color="transparent",font=('Milven-Regular',25),text_color="white", hover_color="#23262d",border_width=0)
        back_btn = ctk.CTkButton(button_controll_frame,text="←", command=self.show_timer_page,height=60,width=20,fg_color="transparent",font=('Milven-Regular',25),text_color="white", hover_color="#23262d",border_width=0)
        #break_btn= ctk.CTkButton(button_controll_frame,width=60,height=40,border_width=2,border_color="white",bg_color="transparent",text="Break",command=None,fg_color="transparent",font=('Milven-Regular',25),text_color="white", hover_color="#23262d")

        play_btn.pack(side='left')
        pause_btn.pack(side='left')
        #replay_btn.pack(side='left')
        back_btn.pack(side='left')
        #break_btn.pack(side="right")


        #timer slider
        min_value = 5
        max_value = 15
        step_incr = 5
        num_steps = (max_value-min_value)//step_incr

        slider = ctk.CTkSlider(self.root, from_=min_value, to=max_value,number_of_steps=num_steps, command=self.update_break_counter)
        slider.place(relx=.5,rely=.8, anchor="center")

    def start_break_timer(self):
        global break_time_left
        try:
            break_time_left_str = break_timer_label.cget("text")
            mins, secs = map(int, break_time_left_str.split(':'))
            break_time_left = mins * 60 + secs
            self.break_countdown()
        except ValueError:
            messagebox.showerror("Invalid Input", "Please set a valid time")
    def break_countdown(self):
        global break_time_left
        if break_time_left>0 and self.break_time_pause!=True:
            mins, secs = divmod(break_time_left, 60)
            break_timer_label.configure(text=f"{mins:02d}:{secs:02d}")
            break_time_left -= 1
            self.root.after(1000, self.break_countdown)
        
    def pause_break_timer(self):
        #self.pause = True
        if self.break_time_pause!= True:
            self.break_time_pause = True
            
        else:
            self.break_time_pause = False
            self.break_countdown() #continue countdown
    def update_break_counter(self,value):
        global break_timer_label
        mins = int(value) #getting the minutes of what the timer is set at, taskes the slider val & converts to an int
        #updating timer display on screen
        break_timer_label.configure(text=f"{mins}:00")

        
if __name__ =="__main__":
    root = ctk.CTk()
    root.geometry("600x600")
    root.configure(fg_color = "black")
    pomodoroApp = pomodoroTimer(root)
    root.mainloop()