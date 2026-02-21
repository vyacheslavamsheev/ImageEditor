from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QHBoxLayout, QVBoxLayout, QListWidget,QPushButton, QFileDialog
from PyQt5.QtCore import Qt
import os
from PIL import Image
from PyQt5.QtGui import QPixmap
from PIL import ImageFilter
from PIL.ImageFilter import SHARPEN

app = QApplication([])
window = QWidget()
window.resize(700, 500)
window.setWindowTitle('Easy Editor')

#Создание виджетов
btn_direct = QPushButton('Папка')
picture_list = QListWidget()
picture = QLabel('Картинка')

btn_left = QPushButton('Лево')
btn_right = QPushButton('Право')
btn_mirror = QPushButton('Зеркало')
btn_sharp = QPushButton('Резкость')
btn_bw = QPushButton('Ч/Б')

#создание и наполнение лэйаутов
col1 = QVBoxLayout()
col2 = QVBoxLayout()
row1 = QHBoxLayout()
row2 = QHBoxLayout()
col1.addWidget(btn_direct)
col1.addWidget(picture_list)
col2.addWidget(picture)
row2.addWidget(btn_left)
row2.addWidget(btn_right)
row2.addWidget(btn_mirror)
row2.addWidget(btn_sharp)
row2.addWidget(btn_bw)
col2.addLayout(row2)

row1.addLayout(col1, 20)
row1.addLayout(col2, 80)
window.setLayout(row1)


workdir = ''
def chooseWorkdir():
    global workdir
    workdir = QFileDialog.getExistingDirectory()
    
def filter(files, extensions):
    result = []
    for file_name in files:
        for extension in extensions:
            if file_name.endswith(extension):
                result.append(file_name)
    return result


def showFilenamesList():
    extensions = ['.jpg', '.png', '.gif', '.jpeg']
    chooseWorkdir()
    file_names = filter(os.listdir(workdir), extensions)
    picture_list.clear()
    for file in file_names:
        picture_list.addItem(file)



class ImageProcessor():
    def __init__(self):
        self.image = None
        self.file_name = None
        self.save_dir = 'Modified/'
    
    def loadImage(self, file_name):
        self.file_name = file_name
        image_path = os.path.join(workdir, file_name)
        self.image = Image.open(image_path)

    def show_Image(self, path):
        pixmapimage = QPixmap(path)
        label_width, label_height = picture.width(), picture.height()
        scaled_pixmap = pixmapimage.scaled(label_width, label_height, Qt.KeepAspectRatio)
        picture.setPixmap(scaled_pixmap)
        picture.setVisible(True)

    def saveImage(self):
        path = os.path.join(workdir, self.save_dir)
        if not(os.path.exists(path) or os.path.isdir(path)):
            os.mkdir(path)  #создаем папку по указанному пути
        image_path = os.path.join(path, self.file_name)
        self.image.save(image_path)
    
    def do_bw(self):
        self.image = self.image.convert('L')
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.file_name)
        self.show_Image(image_path)
    
    def do_left(self):
        self.image = self.image.transpose(Image.ROTATE_90)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.file_name)
        self.show_Image(image_path)

    def do_right(self):
        self.image = self.image.transpose(Image.ROTATE_270)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.file_name)
        self.show_Image(image_path)

    def mirror(self):
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.file_name)
        self.show_Image(image_path)

    def sharpen(self):
        self.image = self.image.filter(SHARPEN)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.file_name)
        self.show_Image(image_path)

def showChosenImage():
    if picture_list.currentRow() >= 0:
        file_name = picture_list.currentItem().text()
        workImage.loadImage(file_name)
        image_path = os.path.join(workdir, file_name)
        workImage.show_Image(image_path)

workImage = ImageProcessor()

btn_direct.clicked.connect(showFilenamesList)
picture_list.currentRowChanged.connect(showChosenImage)
btn_bw.clicked.connect(workImage.do_bw)
btn_left.clicked.connect(workImage.do_left)
btn_right.clicked.connect(workImage.do_right)
btn_mirror.clicked.connect(workImage.mirror)
btn_sharp.clicked.connect(workImage.sharpen)

window.show()
app.exec_()
