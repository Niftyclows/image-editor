from PyQt5.QtWidgets import *
import os
from PyQt5.QtGui import QPixmap
directory = None
def chooseWorkDirectory():
    global directory 
    directory = QFileDialog.getExistingDirectory(window, 'Выберите папку' , os.getcwd())
    exts = ('.png', '.jpg' , '.jpeg', '.jfif', '.webp', '.gif', '.bmp')
    files = os.listdir(directory)
    images = list( filter(lambda file: file.endswith(exts),files))
    list_images.addItems(images)

def showImage():
    if directory is None:
        return 
    filename = list_images.selectedItems()[0].text()
    path = os.path.join(directory,filename)
    piximage = QPixmap(path)
    w, h = picture.width(), picture.height()
    piximage = piximage.scaled(w, h)
    picture.setPixmap(piximage)

    


app = QApplication([]) 
window = QWidget()
window.resize(800,600)
window.setWindowTitle('Image Editotr')
list_images = QListWidget()
picture = QLabel("Картинка")
btn_1 = QPushButton('лево')
btn_2 = QPushButton('Право')
btn_3 = QPushButton('Зеркало')
btn_4 = QPushButton('Резкость')
btn_5 = QPushButton("Ч/Б")
btn_6 = QPushButton("Папка")
btn_6.clicked.connect(chooseWorkDirectory)
main_line = QHBoxLayout()
h_line = QHBoxLayout()
v_line_1 = QVBoxLayout()
v_line_2 = QVBoxLayout()
list_images.itemClicked.connect(showImage)

h_line.addWidget(btn_1)
h_line.addWidget(btn_2)
h_line.addWidget(btn_3)
h_line.addWidget(btn_4)
h_line.addWidget(btn_5)
h_line.addWidget(btn_6)

v_line_1.addWidget(picture)
v_line_1.addLayout(h_line)
v_line_2.addWidget(btn_6)
v_line_2.addWidget(list_images)

main_line.addLayout(v_line_2, 20)
main_line.addLayout(v_line_1, 80)

window.setLayout(main_line)




window.show()
app.exec()