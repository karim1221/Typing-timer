import tkinter as tk
from tkinter import ttk
from controller import Controller


def update(*args):
    controller.updateEntryString(entryVariable.get())

    if not controller.isTyping:
        endGame()


def endGame():
    startButton.config(state="enabled")
    entryField.config(state="disabled")
    resultsVariable.set(f"Completed in : {controller.endTime}")
    textLabel.config(textvariable=resultsVariable)


def startGame():
    startButton.config(state="disabled")
    entryField.config(state="enabled")
    entryField.focus()
    controller.StartGame()
    entryVariable.set("")
    labelVariable.set(controller.labelVariable)
    textLabel.config(textvariable=labelVariable)


window = tk.Tk()
window.title("Typing TImer")
window.geometry("400x150")

controller = Controller()
entryVariable = tk.StringVar(value="")
resultsVariable = tk.StringVar()
labelVariable = tk.StringVar(value=controller.labelVariable)

textLabel = ttk.Label(window, textvariable=labelVariable)
entryField = ttk.Entry(window, textvariable=entryVariable, justify="center")
entryField.config(state="disabled")
startButton = ttk.Button(window, text="Start", command=startGame)


textLabel.pack(pady="10.0")
entryField.pack(fill="x", pady='10.0')
startButton.pack()

entryVariable.trace_add("write", update)

window.mainloop()
