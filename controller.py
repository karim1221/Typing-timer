import datetime
from random import choice


class Controller:

    def __init__(self):
        self.labelVariable = ""
        self.entryVariable = ""
        self.isTyping = False
        self.startTime = ""
        self.endTime = ""

    def StartGame(self):
        self.startTime = datetime.datetime.now().replace(microsecond=0)
        self.isTyping = True
        self.labelVariable = self.sampleText()

    def updateEntryString(self, newString):
        if self.isTyping:
            self.entryVariable = newString
            self.compare()

    def compare(self):
        entry_value = self.entryVariable
        label_value = self.labelVariable

        if entry_value.lower() == label_value.lower():
            currentTime = datetime.datetime.now().replace(microsecond=0)
            self.endTime = currentTime - self.startTime

            self.isTyping = False

    def sampleText(self):
        sentences = [
            "The sky was painted in shades of pink and orange as the sun set.",
            "She opened the window to let the cool breeze in.",
            "A gentle rain began to fall, tapping softly on the roof.",
            "He couldn’t believe how fast the week had passed.",
            "The old library smelled of dust and forgotten stories.",
            "They decided to take a long walk by the river.",
            "A single candle flickered in the dark room.",
            "Music filled the air, making everyone smile.",
            "The cat jumped gracefully onto the windowsill.",
            "He packed his bag and left without saying a word.",
            "Her laughter echoed through the empty hallway.",
            "The ocean waves crashed rhythmically against the rocks.",
            "They watched the stars appear one by one in the night sky.",
            "He found a mysterious letter under his door.",
            "The coffee shop was warm and smelled like cinnamon.",
            "She wore a bright red coat that stood out in the crowd.",
            "Time seemed to move slower on rainy days.",
            "He took a deep breath and stepped onto the stage.",
            "The mountain peak was covered in fresh snow.",
            "She whispered a secret only the wind could hear.",
            "The dog wagged its tail happily when it saw its owner.",
            "They danced barefoot on the grass under the moonlight.",
            "A sudden knock at the door startled everyone.",
            "He wrote her name in the sand and watched the waves erase it.",
            "The clock ticked loudly in the silence of the room.",
            "She dreamed of traveling to distant lands someday.",
            "The fire crackled softly, filling the room with warmth.",
            "He smiled when he found the old photograph in the drawer.",
            "The streetlights flickered as the storm approached.",
            "She took one last look before walking away.",
        ]
        return choice(sentences)
