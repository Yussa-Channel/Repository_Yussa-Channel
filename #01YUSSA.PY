import pyxel

class App:
    def __init__(self):
        pyxel.init(160,120,title="ゆっさゲームだ")
        pyxel.load("my_resource.pyxres")
        self.jp_font=pyxel.Font("umplus_j10r.bdf")
        self.jp_font2=pyxel.Font("umplus_j12r.bdf")
        pyxel.playm(0,loop=True)
        pyxel.run(self.update,self.draw)

    def update(self):
            if pyxel.btnp(pyxel.KEY_ESCAPE):
                pyxel.quit()

    def draw(self):
            pyxel.cls(pyxel.COLOR_DARK_BLUE)
            pyxel.text(70,60,"Start_いくよ!1_",pyxel.COLOR_YELLOW,self.jp_font)
            pyxel.text(70,80,"Start_いくよ!2_",pyxel.COLOR_YELLOW,self.jp_font2)

App()

