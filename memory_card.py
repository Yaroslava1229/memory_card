from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QtWidget, QPushButton, QHBoxLayout, QVBoxLayout, QLabel, QMessageBox, QRadioButton, QGroupBox
def show_win():
    print('1')
    main_win.hide()
    new_win.show()
    button_bot.clicked.disconnect()
    button_bot.clicked.connect(new_question)
def new_question():
    print('2')
    new_win.hide()
    new_win.show()
    button_bot.clicked.disconnect()
    button_bot.clicked.connect(show_win)


class Question():
    ''' содержит вопрос, правильный ответ и три неправельных'''
    def __init__(self,question,right_answer,wrong1,wrong2,wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3



app = QApplication([]) # создание приложения

btn_OK = QPushButton('Ответить') # кнопка ответа
lb_Question = QLabel('Самый сложный вопрос в мире!') # текст вопроса


RadioGroupBox = QGroupBox('Варианты ответов')

rbtn_answer1 = QRadioButton('Вариант 1') # варианты ответов
rbtn_answer2 = QRadioButton('Вариант 2')
rbtn_answer3 = QRadioButton('Вариант 3')
rbtn_answer4 = QRadioButton('Вариант 4')

RadioGroup = QRadioGroup()
RadioGroup.addButton(rbtn_answer1)
RadioGroup.addButton(rbtn_answer2)
RadioGroup.addButton(rbtn_answer3)
RadioGroup.addButton(rbtn_answer4)

layout_answer1 = QHBoxLayout()
layout_answer2 = QVBoxLayout()
layout_answer3 = QVBoxLayout()
layout_answer2.addWidget(rbtn_answer1)
layout_answer2.addWidget(rbtn_answer2)
layout_answer3.addWidget(rbtn_answer3)
layout_answer3.addWidget(rbtn_answer4)


layout_answer1.addLayout(layout_answer2)
layout_answer1.addLeft(layout_answer3)


RadioGroupBox.setLayout(layout_answer1)

AnsGroupBox = QGroupBox('Результаты теста')
lb_Result = QLabel('прав ты или нет?')
lb_Correct = QLabel('ответ здесь')


layout_res = QVBoxLayout()
layout_res.addWidget(lb_Result, aligment = (Qt.AlignLeft Qt.AlignTop))
layout_res.addWidget(lb_Correct, aligment = Qt.AligHCenter, stretch=2)
AnsGroupBox.setLayout(layout_res)
layout_line1 = QHBoxLayout()
layout_line2 = QHBoxLayout()
layout_line3 = QHBoxLayout()



layout_line1.addWidget(lb_Result, aligment = (Qt.AlignLeft Qt.AlignTop))
layout_line2.addWidget(RadioGroupBox)
layout_line2.addWidget(AnsGroupBox)
AnsGroupBox.hide()



layout_line3.addStretch(1)
layout_line3.addWidget(btn_OK, stretch=2)
layout_line3.addStretch(1)


layout_card = QVBoxLayout()


layout_card.addLayout(layout_line1, stretch=2)
layout_card.addLayout(layout_line2, stretch=8)
layout_card.addStretch(1)
layout_card.addLayout(layout_line3, stretch=1)
layout_card.setSpacing(5)

def show_question():
    ''' панель вопросов '''
    RadioGroupBox.show()
    AnsGroupBox.hide()
    btn_OK.setText('Ответить')
    RadioGroup.setExclusive(False)
    rbtn_answer1.setChecked(False)
    rbtn_answer2.setChecked(False)
    rbtn_answer3.setChecked(False)
    rbtn_answer4.setChecked(False)
    RadioGroup.setExclusive(True)


answers = [rbtn_answer1, rbtn_answer2, rbtn_answer3, rbtn_answer4]


def ask(q: Question):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    lb_Question.setText(q.question)
    lb_Correct.setText(q.right_answer)
    show_question()

def show_correct(res):
    lb_Result.setText(res)
    show_result()




main_win.show()
app.exec_()

