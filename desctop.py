#pip install pyqt5
from PyQt5.QtWidgets import QApplication ,QWidget, QLabel ,QPushButton ,QVBoxLayout
import random
app = QApplication([])
window =QWidget()
window.resize(400 ,400)
window.setWindowTitle('Number generator')
label_winner = QLabel('Победитель:')
label_number =QLabel('?')
button_winner = QPushButton('Сгенерировать')
layout=QVBoxLayout()
layout.addWidget(label_winner)
layout.addWidget(label_number)
layout.addWidget(button_winner)

def generate_winner():
                number = random.randint(1,100)
                label_number.setText(str(number))
                                        
button_winner.clicked.connect(generate_winner)
window.setLayout(layout)
window.show()
app.exec()