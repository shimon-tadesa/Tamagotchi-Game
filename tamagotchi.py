import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout
from PyQt5.QtGui import QFont
from PyQt5.QtCore import QTimer, Qt
import random


class Tamagotchi(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("הטמגוצ'י של שימון")
        self.setStyleSheet("background-color: #d0f0ff;")
        self.setFixedSize(400, 500)

        self.hunger = 50
        self.energy = 50
        self.happiness = 50
        self.face_state = "😐"

        # תוויות
        self.stats_label = QLabel()
        self.stats_label.setFont(QFont("Arial", 16))
        self.stats_label.setAlignment(Qt.AlignCenter)

        self.face_label = QLabel(self.face_state)
        self.face_label.setFont(QFont("Arial", 64))
        self.face_label.setAlignment(Qt.AlignCenter)

        # כפתורים
        self.feed_button = QPushButton("🍔 תאכיל אותי")
        self.feed_button.clicked.connect(self.feed)

        self.play_button = QPushButton("🎮 שחק איתי")
        self.play_button.clicked.connect(self.play)

        self.sleep_button = QPushButton("😴 תן לי לישון")
        self.sleep_button.clicked.connect(self.sleep)

        self.reset_button = QPushButton("🔄 התחל מחדש")
        self.reset_button.clicked.connect(self.reset)

        # תצוגה
        layout = QVBoxLayout()
        layout.addWidget(self.stats_label)
        layout.addWidget(self.face_label)
        layout.addWidget(self.feed_button)
        layout.addWidget(self.play_button)
        layout.addWidget(self.sleep_button)
        layout.addWidget(self.reset_button)
        self.setLayout(layout)

        # טיימרים
        self.stat_timer = QTimer()
        self.stat_timer.timeout.connect(self.decrease_stats)
        self.stat_timer.start(3000)

        self.animation_timer = QTimer()
        self.animation_timer.timeout.connect(self.animate_face)
        self.animation_timer.start(1000)

        self.update_ui()

    def feed(self):
        self.hunger = min(100, self.hunger + 10)
        self.update_ui()

    def play(self):
        self.happiness = min(100, self.happiness + 10)
        self.energy = max(0, self.energy - 5)
        self.update_ui()

    def sleep(self):
        self.energy = min(100, self.energy + 15)
        self.hunger = max(0, self.hunger - 5)
        self.update_ui()

    def reset(self):
        self.hunger = 50
        self.happiness = 50
        self.energy = 50
        self.update_ui()

    def decrease_stats(self):
        self.hunger = max(0, self.hunger - 2)
        self.energy = max(0, self.energy - 2)
        self.happiness = max(0, self.happiness - 1)
        self.update_ui()

    def animate_face(self):
        # מחזור של פרצופים רקעיים
        faces = ["😐", "😮", "😏", "😑", "😬"]
        self.face_state = random.choice(faces)
        self.update_ui()

    def update_ui(self):
        self.stats_label.setText(
            f"😋 רעב: {self.hunger} | 😃 שמחה: {self.happiness} | ⚡ אנרגיה: {self.energy}"
        )

        if self.hunger < 20 or self.energy < 20 or self.happiness < 20:
            self.face_label.setText("🥺")
        elif self.hunger > 80 and self.energy > 80 and self.happiness > 80:
            self.face_label.setText("🤩")
        else:
            self.face_label.setText(self.face_state)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Tamagotchi()
    window.show()
    sys.exit(app.exec_())
