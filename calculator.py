import sys, os
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.properties import ObjectProperty
from kivy.lang import Builder
from kivy.core.window import Window
import re

# Set window size
Window.size = (500, 700)

# Load .kv file safely for both dev mode and PyInstaller exe
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # When running from the bundled exe
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))  # Normal dev run
    return os.path.join(base_path, relative_path)

# Load KV layout file
Builder.load_file(resource_path('calculator.kv'))


class PracticeLayout(Widget):
    def clear(self):
        self.ids.cal.text = '0'

    def posneg(self):
        prior = self.ids.cal.text

        #CASE 1: just a single number
        if re.fullmatch(r'-?\d+', prior):
            if prior.startswith('-'):
                self.ids.cal.text = prior[1:]
            else:
                self.ids.cal.text = (f'-{prior}')
            return


        
        #CASE 2: expression ending with operator + number
        for i in range(len(prior)-1, -1, -1):
            if prior[i] in '+-*/':
                op = prior[i]
                num = prior[i+1:]
                before = prior[:i]
                break
        else:
            return
        
        if not num:
            return
        
        if op in '*/':
            new_part = op + '-' + num
        else:
            if op == '+':
                new_op = '-'
            else:
                new_op = '+'

            if new_op == '+' and before[-1] in '*/':
                new_part = num.lstrip('-')
            else:
                new_part = new_op + num
        
        self.ids.cal.text = before + new_part
        


    
    def numpress(self, button):
        prior = self.ids.cal.text

        if 'Error' in prior:    #if error on the screen
            prior = ''
        
        if prior == '0':
            self.ids.cal.text = ''
            self.ids.cal.text = f'{button}'
        else:
            self.ids.cal.text = f'{prior}{button}'

    def backspace(self):
        prior = self.ids.cal.text
        self.ids.cal.text = prior[:-1]

    def percentage(self):
        prior = self.ids.cal.text
        per = float(prior)/100
        self.ids.cal.text = str(per)
        
    def dot(self):
        prior = self.ids.cal.text
        # self.ids.cal.text = f'{prior}.'
        parts = re.split(r'[+\-\*\/]',prior)
        last_number = parts[-1]

        if '.' not in last_number:
            self.ids.cal.text = f'{prior}.'
        else: 
            return
    
    def operation(self, button):
        prior = self.ids.cal.text
        
        if self.ids.cal.text == '0':
            self.ids.cal.text = button

        elif button == '*' and prior[-1] not in '+-/':  #allow **
            self.ids.cal.text = (f'{prior}{button}')

        elif button == '/' and prior[-1] not in '+-*':  #allow //
            self.ids.cal.text = (f'{prior}{button}')

        elif button == '-' and prior[-1] not in '+/*':  #allow --
            self.ids.cal.text = (f'{prior}{button}')
        
        elif button == '+' and prior[-1] not in '-*/':
            self.ids.cal.text = (f'{prior}{button}')

    def equal(self):
        prior = self.ids.cal.text
        try:
            answer = eval(prior)
            self.ids.cal.text = str(answer)
        except:
                self.ids.cal.text = 'Error'
            



class default(App):
    def build(self):
        return PracticeLayout()
        
default().run()
