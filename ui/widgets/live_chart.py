import pyqtgraph as pg



class LiveChart(pg.PlotWidget):


    def __init__(self,title):

        super().__init__()


        self.setTitle(title)


        self.data=[]


        self.curve=self.plot()



    def update_value(self,value):


        self.data.append(value)


        if len(self.data)>60:

            self.data.pop(0)


        self.curve.setData(
            self.data
        )