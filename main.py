import tkinter as tk
from tkinter import filedialog
from tkinter import Tk, Text, Button, Frame


class SimpleNotepad:
    def __init__(self, root:tk):
        self.root = root
        self.root.title('Note pad')
        
        #Text widget
        self.text_area: Text = Text(self.root, wrap='word')
        self.text_area.pack(expand=True, fill='both')

        #Frame
        self.button_frame:Frame = Frame(self.root)
        self.button_frame.pack()

        #Save button
        self.save_button: Button = Button(self.button_frame, text='Save', command=self.save_file, padx='7px', pady='7px')
        self.save_button.pack(side=tk.LEFT)

        #Load button
        self.load_button: Button = Button(self.button_frame, text='Load', command=self.load_file, padx='7px', pady='7px')
        self.load_button.pack(side=tk.LEFT)

    def save_file(self)->None:
        file_path: str = filedialog.asksaveasfilename(defaultextension='.txt',
                                                      filetypes=[('Text file', '*.txt')])

        with open(file_path, 'w') as file:
            file.write(self.text_area.get(1.0, tk.END))

        print(f'File saved to :{file_path}')


    def load_file(self)->None:
        file_path: str = filedialog.askopenfilename(defaultextension='.txt',
                                                      filetypes=[('Text file', '*.txt')])
        
        with open(file_path, 'r') as file:
            content: str = file.read()
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(tk.INSERT, content)

        print(f'File loaded from :{file_path}')
        

    def run(self)->None:
        self.root.mainloop()

def main()->None:
    root:Tk = tk.Tk()
    app:SimpleNotepad = SimpleNotepad(root=root)
    app.run()


if __name__ == '__main__':
    main()


"""
Homework:
1.Make it so that the save button saves the text to the current file if it already
exists, instead of asking the user to create a new file each time


"""