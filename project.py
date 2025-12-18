import wx
import random
from collections import Counter

# Theme colours
NAVY = wx.Colour(10, 20, 60)
NEON = wx.Colour(0, 120, 255)
NEON_HOVER = wx.Colour(0, 180, 255)
BTN_TEXT = wx.Colour(255, 255, 255)



# Rock Paper Scissors
class RPSGame(wx.Frame):
    CHOICES = ["Rock", "Paper", "Scissors"]
    BEATS = {"Rock": "Scissors", "Paper": "Rock", "Scissors": "Paper"}

    def __init__(self):
        wx.Frame.__init__(self, None, title="Rock Paper Scissors", size=(480, 360))
        panel = wx.Panel(self)
        panel.SetBackgroundColour(wx.Colour(35, 40, 60))

        title = wx.StaticText(panel, label="Rock — Paper — Scissors")
        title_font = wx.Font(18, wx.FONTFAMILY_SWISS, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        title.SetFont(title_font)
        title.SetForegroundColour(wx.Colour(240, 240, 245))

        self.result = wx.StaticText(panel, label="Make your move!")
        self.result.SetFont(wx.Font(12, wx.FONTFAMILY_SWISS, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        self.result.SetForegroundColour(wx.Colour(200, 220, 255))

        self.score = {"You": 0, "Comp": 0, "Tie": 0}
        self.score_text = wx.StaticText(panel, label="You:0  Comp:0  Tie:0")
        self.score_text.SetForegroundColour(wx.Colour(200, 220, 255))

        btn_row = wx.BoxSizer(wx.HORIZONTAL)
        # colored buttons for clarity
        colors = {"Rock": wx.Colour(200, 50, 50), "Paper": wx.Colour(60, 180, 75), "Scissors": wx.Colour(70, 130, 240)}
        for choice in self.CHOICES:
            b = wx.Button(panel, label=choice, size=(120, 60))
            b.Bind(wx.EVT_BUTTON, lambda evt, ch=choice: self.play(ch))
            b.SetBackgroundColour(colors[choice])
            b.SetForegroundColour(wx.Colour(255,255,255))
            b.SetFont(wx.Font(12, wx.FONTFAMILY_SWISS, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
            btn_row.Add(b, 0, wx.ALL, 8)

        reset_btn = wx.Button(panel, label="Reset Score")
        reset_btn.Bind(wx.EVT_BUTTON, lambda evt: self.reset_score())
        reset_btn.SetBackgroundColour(wx.Colour(120, 120, 140))
        reset_btn.SetForegroundColour(wx.Colour(255,255,255))

        main = wx.BoxSizer(wx.VERTICAL)
        main.Add(title, 0, wx.ALL | wx.ALIGN_CENTER, 12)
        main.Add(btn_row, 0, wx.ALIGN_CENTER)
        main.Add(self.result, 0, wx.ALL | wx.ALIGN_CENTER, 12)
        main.Add(self.score_text, 0, wx.ALL | wx.ALIGN_CENTER, 6)
        main.Add(reset_btn, 0, wx.ALL | wx.ALIGN_CENTER, 8)

        panel.SetSizer(main)
        self.Centre()
        self.Show()

    def play(self, choice):
        comp = random.choice(self.CHOICES)
        if choice == comp:
            outcome = "Tie"
        elif self.BEATS[choice] == comp:
            outcome = "You"
        else:
            outcome = "Comp"
        self.score[outcome] += 1
        # richer result display
        self.result.SetLabel(f"You: {choice}  |  Comp: {comp}  →  {outcome} wins")
        self.result.SetForegroundColour(wx.Colour(255, 230, 180) if outcome == 'You' else (wx.Colour(220,220,220) if outcome=='Tie' else wx.Colour(255,180,180)))
        self.score_text.SetLabel(f"You:{self.score['You']}  Comp:{self.score['Comp']}  Tie:{self.score['Tie']}")

    def reset_score(self):
        self.score = {"You": 0, "Comp": 0, "Tie": 0}
        self.result.SetLabel("Make your move!")
        self.score_text.SetLabel("You:0  Comp:0  Tie:0")

    def play(self, choice):
        comp = random.choice(self.CHOICES)
        if choice == comp:
            outcome = "Tie"
        elif self.BEATS[choice] == comp:
            outcome = "You"
        else:
            outcome = "Comp"
        self.score[outcome] += 1
        self.result.SetLabel(f"You: {choice}  |  Comp: {comp}  →  {outcome} win")
        self.score_text.SetLabel(f"You:{self.score['You']}  Comp:{self.score['Comp']}  Tie:{self.score['Tie']}")

    def reset_score(self):
        self.score = {"You": 0, "Comp": 0, "Tie": 0}
        self.result.SetLabel("Make your move!")
        self.score_text.SetLabel("You:0  Comp:0  Tie:0")
#Dice Simulator
class DiceGame(wx.Frame):
    def __init__(self):
        wx.Frame.__init__(self, None, title="Dice Simulator", size=(520, 420))
        panel = wx.Panel(self)
        panel.SetBackgroundColour(wx.Colour(30, 32, 50))

        self.counts = Counter()
        self.total = 0

        title = wx.StaticText(panel, label="🎲 Dice Simulator")
        title.SetFont(wx.Font(20, wx.FONTFAMILY_SWISS, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        title.SetForegroundColour(wx.Colour(230, 230, 240))

        sides_label = wx.StaticText(panel, label="Sides:")
        sides_label.SetForegroundColour(wx.Colour(200,200,220))
        self.sides = wx.SpinCtrl(panel, value="6", min=2, max=100)
        self.sides.SetMinSize((80, -1))

        rolls_label = wx.StaticText(panel, label="Rolls:")
        rolls_label.SetForegroundColour(wx.Colour(200,200,220))
        self.rolls = wx.SpinCtrl(panel, value="1", min=1, max=1000)
        self.rolls.SetMinSize((80, -1))

        roll_btn = wx.Button(panel, label="Roll", size=(120,40))
        roll_btn.Bind(wx.EVT_BUTTON, self.on_roll)
        roll_btn.SetBackgroundColour(wx.Colour(80,160,255))
        roll_btn.SetForegroundColour(wx.Colour(255,255,255))
        roll_btn.SetFont(wx.Font(11, wx.FONTFAMILY_SWISS, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))

        reset_btn = wx.Button(panel, label="Reset", size=(120,40))
        reset_btn.Bind(wx.EVT_BUTTON, self.on_reset)
        reset_btn.SetBackgroundColour(wx.Colour(200,100,120))
        reset_btn.SetForegroundColour(wx.Colour(255,255,255))
        reset_btn.SetFont(wx.Font(11, wx.FONTFAMILY_SWISS, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))

        stats_label = wx.StaticText(panel, label="Counts (face : count):")
        stats_label.SetForegroundColour(wx.Colour(200,200,220))
        self.stats_box = wx.TextCtrl(panel, style=wx.TE_MULTILINE | wx.TE_READONLY)
        self.stats_box.SetBackgroundColour(wx.Colour(20, 22, 35))
        self.stats_box.SetForegroundColour(wx.Colour(200,220,255))

        total_label = wx.StaticText(panel, label="Total rolls:")
        total_label.SetForegroundColour(wx.Colour(200,200,220))
        self.total_text = wx.StaticText(panel, label="0")
        self.total_text.SetForegroundColour(wx.Colour(220,220,240))

        top = wx.BoxSizer(wx.HORIZONTAL)
        top.Add(sides_label, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 6)
        top.Add(self.sides, 0, wx.ALL, 6)
        top.Add(rolls_label, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 6)
        top.Add(self.rolls, 0, wx.ALL, 6)
        top.Add(roll_btn, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 6)
        top.Add(reset_btn, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 6)

        bottom = wx.BoxSizer(wx.HORIZONTAL)
        bottom.Add(total_label, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 6)
        bottom.Add(self.total_text, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 6)

        main = wx.BoxSizer(wx.VERTICAL)
        main.Add(title, 0, wx.ALL | wx.ALIGN_CENTER, 10)
        main.Add(top, 0, wx.EXPAND | wx.ALL, 6)
        main.Add(stats_label, 0, wx.LEFT | wx.TOP, 6)
        main.Add(self.stats_box, 1, wx.ALL | wx.EXPAND, 6)
        main.Add(bottom, 0, wx.EXPAND | wx.ALL, 6)

        panel.SetSizer(main)
        self.Centre()
        self.Show()

    def on_roll(self, event):
        sides = self.sides.GetValue()
        rolls = self.rolls.GetValue()
        for _ in range(rolls):
            face = random.randint(1, sides)
            self.counts[face] += 1
            self.total += 1
        self.update_stats()

    def update_stats(self):
        if not self.counts:
            self.stats_box.SetValue("")
            self.total_text.SetLabel("0")
            return
        lines = [f"{f} : {self.counts[f]}" for f in sorted(self.counts.keys())]
        self.stats_box.SetValue("\n".join(lines))
        self.total_text.SetLabel(str(self.total))

    def on_reset(self, event):
        self.counts = Counter()
        self.total = 0
        self.update_stats()
#Number guessing game
class GuessingGame(wx.Frame):

    def __init__(self):
        super().__init__(None, title="Number Guessing Game", size=(600, 450))

        self.panel = wx.Panel(self)
        self.panel.SetBackgroundColour(wx.Colour(20, 20, 35))   # dark background

        self.target = random.randint(1, 100)
        self.guess_count = 0

        vbox = wx.BoxSizer(wx.VERTICAL)

        # Title ----------------------
        title = wx.StaticText(self.panel, label="🎯 Guess the Number (1 - 100)")
        title_font = wx.Font(20, wx.FONTFAMILY_SWISS, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        title.SetFont(title_font)
        title.SetForegroundColour(wx.Colour(200, 230, 255))
        vbox.Add(title, 0, wx.ALIGN_CENTER | wx.TOP, 30)

        # Input box ------------------
        self.input = wx.TextCtrl(self.panel, style=wx.TE_CENTER, size=(180, 35))
        self.input.SetFont(wx.Font(14, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL))
        vbox.Add(self.input, 0, wx.ALIGN_CENTER | wx.TOP, 25)

        # Guess button ----------------
        guess_btn = wx.Button(self.panel, label="Submit Guess", size=(160, 40))
        guess_btn.Bind(wx.EVT_BUTTON, self.check_guess)
        vbox.Add(guess_btn, 0, wx.ALIGN_CENTER | wx.TOP, 20)

        # Message text ----------------
        self.msg = wx.StaticText(self.panel, label="")
        self.msg.SetFont(wx.Font(14, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        self.msg.SetForegroundColour(wx.Colour(255, 255, 180))
        vbox.Add(self.msg, 0, wx.ALIGN_CENTER | wx.TOP, 20)

        # New Game / Reset controls
        controls = wx.BoxSizer(wx.HORIZONTAL)
        new_game_btn = wx.Button(self.panel, label="New Game")
        new_game_btn.Bind(wx.EVT_BUTTON, lambda evt: self.start_new())
        controls.Add(new_game_btn, 0, wx.ALL, 6)

        quit_btn = wx.Button(self.panel, label="Close")
        quit_btn.Bind(wx.EVT_BUTTON, lambda evt: self.Close())
        controls.Add(quit_btn, 0, wx.ALL, 6)

        vbox.Add(controls, 0, wx.ALIGN_CENTER | wx.TOP, 12)

        self.panel.SetSizer(vbox)
        self.Centre()
        self.Show()

    def check_guess(self, event):
        user_input = self.input.GetValue()

        try:
            guess = int(user_input)
        except:
            self.msg.SetLabel("❌ Enter a valid number!")
            return

        self.guess_count += 1

        if guess < self.target:
            self.msg.SetLabel("⬆️ Too Low! Try again.")
        elif guess > self.target:
            self.msg.SetLabel("⬇️ Too High! Try again.")
        else:
            self.show_win_screen()

    def show_win_screen(self):
        dlg = wx.MessageDialog(
            None,
            f"🎉 Correct! You guessed the number {self.target}\n\nAttempts: {self.guess_count}",
            "You Win!",
            wx.OK | wx.ICON_INFORMATION
        )
        dlg.ShowModal()
        dlg.Destroy()

        # Restart Game
        self.target = random.randint(1, 100)
        self.guess_count = 0
        self.msg.SetLabel("")
        self.input.SetValue("")

    def start_new(self):
        self.target = random.randint(1, 100)
        self.guess_count = 0
        self.msg.SetLabel("New game started! Try to guess.")
        self.input.SetValue("")


# ------------------------------
# Simple Number Guess Game (old one)
# ------------------------------
class GuessGame(wx.Frame):
    def __init__(self):
        wx.Frame.__init__(self, None, title="Number Guessing", size=(420, 260))
        panel = wx.Panel(self)
        info = wx.StaticText(panel, label="I'm thinking of a number 1–100")
        guess_label = wx.StaticText(panel, label="Your guess:")
        self.guess_ctrl = wx.SpinCtrl(panel, value="50", min=1, max=100)
        guess_btn = wx.Button(panel, label="Guess")
        guess_btn.Bind(wx.EVT_BUTTON, self.on_guess)

        self.hint = wx.StaticText(panel, label="")
        self.attempts_label = wx.StaticText(panel, label="Attempts: 0")

        new_game_btn = wx.Button(panel, label="New Game")
        new_game_btn.Bind(wx.EVT_BUTTON, lambda evt: self.start_new())

        row = wx.BoxSizer(wx.HORIZONTAL)
        row.Add(guess_label, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 6)
        row.Add(self.guess_ctrl, 0, wx.ALL, 6)
        row.Add(guess_btn, 0, wx.ALL, 6)

        main = wx.BoxSizer(wx.VERTICAL)
        main.Add(info, 0, wx.ALL, 8)
        main.Add(row, 0, wx.EXPAND)
        main.Add(self.hint, 0, wx.ALL, 8)
        main.Add(self.attempts_label, 0, wx.ALL, 6)
        main.Add(new_game_btn, 0, wx.ALL | wx.ALIGN_CENTER, 6)

        panel.SetSizer(main)
        self.start_new()
        self.Centre()
        self.Show()

    def start_new(self):
        self.target = random.randint(1, 100)
        self.attempts = 0
        self.hint.SetLabel("New game started! Try to guess.")
        self.attempts_label.SetLabel("Attempts: 0")

    def on_guess(self, event):
        guess = self.guess_ctrl.GetValue()
        self.attempts += 1

        if guess == self.target:
            self.hint.SetLabel(f"Correct! It was {self.target}.")
            wx.MessageBox(f"You guessed it in {self.attempts} tries!", "Well done", wx.OK | wx.ICON_INFORMATION)
        elif guess < self.target:
            self.hint.SetLabel("Too low — try a higher number.")
        else:
            self.hint.SetLabel("Too high — try a lower number.")

        self.attempts_label.SetLabel(f"Attempts: {self.attempts}")

# ------------------------------
# GameHub: NAVY BLUE main menu (game-themed)
# ------------------------------
class GameHub(wx.Frame):
    def __init__(self):
        wx.Frame.__init__(self, None, title="Guess, Roll and Clash", size=(1100, 700))

        panel = wx.Panel(self)
        panel.SetBackgroundColour(NAVY)

        title = wx.StaticText(panel, label="Guess, Roll and Clash")
        title.SetForegroundColour(wx.WHITE)
        title.SetFont(wx.Font(34, wx.FONTFAMILY_SWISS, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))

        def make_game_button(parent, label):
            btn = wx.Button(parent, label=label, size=(300, 80))
            btn.SetBackgroundColour(NEON)
            btn.SetForegroundColour(BTN_TEXT)
            btn.SetFont(wx.Font(14, wx.FONTFAMILY_SWISS, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
            btn.SetWindowStyleFlag(wx.BORDER_NONE)

            btn.Bind(wx.EVT_ENTER_WINDOW, lambda evt, b=btn: _on_hover(b))
            btn.Bind(wx.EVT_LEAVE_WINDOW, lambda evt, b=btn: _on_leave(b))
            btn.Bind(wx.EVT_BUTTON, lambda evt, b=btn: _on_click_feedback(evt, b))

            return btn

        def _on_hover(b):
            b.SetBackgroundColour(NEON_HOVER)
            b.Refresh()

        def _on_leave(b):
            b.SetBackgroundColour(NEON)
            b.Refresh()

        def _on_click_feedback(evt, b):
            original = b.GetBackgroundColour()
            darker = wx.Colour(max(0, original.Red - 40),
                               max(0, original.Green - 40),
                               max(0, original.Blue - 40))
            b.SetBackgroundColour(darker)
            b.Refresh()
            wx.CallLater(120, lambda: (b.SetBackgroundColour(original), b.Refresh()))
            evt.Skip()

        # NOTE: include Dice Simulator, Guessing Game (dark) and Rock Paper Scissors
        guess_btn = make_game_button(panel, "Guessing Game")
        dice_btn = make_game_button(panel, "Dice Simulator")
        rps_btn = make_game_button(panel, "Rock Paper Scissors")

        # Bind buttons to their windows
        guess_btn.Bind(wx.EVT_BUTTON, lambda e: GuessingGame())
        dice_btn.Bind(wx.EVT_BUTTON, lambda e: DiceGame())
        rps_btn.Bind(wx.EVT_BUTTON, lambda e: RPSGame())

        v = wx.BoxSizer(wx.VERTICAL)
        v.AddStretchSpacer(1)
        v.Add(title, 0, wx.ALIGN_CENTER | wx.ALL, 20)

        h = wx.BoxSizer(wx.HORIZONTAL)
        h.AddStretchSpacer(1)
        h.Add(guess_btn, 0, wx.ALL, 12)
        h.Add(dice_btn, 0, wx.ALL, 12)
        h.Add(rps_btn, 0, wx.ALL, 12)
        h.AddStretchSpacer(1)

        v.Add(h, 0, wx.EXPAND)
        v.AddStretchSpacer(2)

        panel.SetSizer(v)
        self.Centre()
        self.Show()


if __name__ == "__main__":
    app = wx.App(False)
    GameHub()
    app.MainLoop()
