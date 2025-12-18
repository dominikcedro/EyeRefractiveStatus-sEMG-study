from psychopy import visual, core, event

TEKST, y_pos= 'holmes.txt', -29.8 # TEKST 1
TEKST, y_pos = 'pozory.txt', -16.4 # TEKST 2
TEKST, y_pos = 'kopciuszek.txt', -20 # TEKST 3

win = visual.Window(fullscr=True, color='white', screen=1)

cross = visual.TextStim(win, text='+', color='black', height=0.1)

cross.draw()
win.flip()
core.wait(3)

for i in range(5, -1, -1):
    countdown = visual.TextStim(win, text=str(i), color='black', height=0.2)
    countdown.draw()
    win.flip()
    core.wait(1)

cross.draw()
win.flip()
core.wait(70)

with open(TEKST, 'r', encoding='utf-8', errors='replace') as f:
    text = f.read()

scroll = visual.TextStim(win, text=text, color='black', height=0.05, wrapWidth=1.5)

scroll_speed = 0.1
timer = core.Clock()
while timer.getTime() < 300:
    y_pos += scroll_speed * 0.005
    scroll.pos = (0, y_pos)
    scroll.draw()
    win.flip()

cross.draw()
win.flip()
core.wait(70)

win.close()
