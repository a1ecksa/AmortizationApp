import sys
import matplotlib.pyplot as plt
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QComboBox, QLineEdit, QPushButton, QMessageBox)


class AmortizationApp(QWidget):
    def __init__(self):
        super().__init__()
        self.assets_years = {
            "Комбайн": 25,
            "Трактор": 20,
            "Плуг": 15
        }
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Расчет годовой амортизации')
        self.setGeometry(300, 300, 450, 350)
        layout = QVBoxLayout()

        layout.addWidget(QLabel("Тип основного средства:"))
        self.type_combo = QComboBox()
        self.type_combo.addItems(self.assets_years.keys())
        self.type_combo.currentIndexChanged.connect(self.update_info)
        layout.addWidget(self.type_combo)

        self.years_label = QLabel(f"Срок эксплуатации: {self.assets_years['Комбайн']} лет")
        layout.addWidget(self.years_label)

        layout.addWidget(QLabel("Балансовая стоимость (тыс. руб.):"))
        self.cost_input = QLineEdit()
        layout.addWidget(self.cost_input)

        layout.addWidget(QLabel("Плановая амортизация:"))
        self.plan_input = QLineEdit()
        self.plan_input.setPlaceholderText("Введите плановое число")
        layout.addWidget(self.plan_input)

        layout.addWidget(QLabel("Результат:"))
        self.result_output = QLineEdit()
        self.result_output.setReadOnly(True)
        layout.addWidget(self.result_output)

        btn_layout = QHBoxLayout()
        self.calc_btn = QPushButton("Рассчитать сумму")
        self.calc_btn.clicked.connect(self.calculate_amortization)

        self.chart_btn = QPushButton("Показать гистограмму")
        self.chart_btn.clicked.connect(self.show_chart)

        btn_layout.addWidget(self.calc_btn)
        btn_layout.addWidget(self.chart_btn)
        layout.addLayout(btn_layout)

        self.setLayout(layout)

    def update_info(self):
        asset = self.type_combo.currentText()
        years = self.assets_years[asset]
        self.years_label.setText(f"Срок эксплуатации: {years} лет")

    def get_calculation(self):
        try:
            cost = float(self.cost_input.text())
            asset = self.type_combo.currentText()
            years = self.assets_years[asset]
            return cost / years
        except ValueError:
            QMessageBox.warning(self, "Ошибка", "Введите число в поле стоимости")
            return None

    def calculate_amortization(self):
        result = self.get_calculation()
        if result is not None:
            self.result_output.setText(f"{result:.2f}")

    def show_chart(self):
        actual = self.get_calculation()
        if actual is None: return

        try:
            planned = float(self.plan_input.text())
        except ValueError:
            QMessageBox.warning(self, "Ошибка", "Введите число в поле Плана для графика")
            return

        plt.figure("Анализ данных", figsize=(6, 5))
        plt.bar(['Факт (расчет)', 'План'], [actual, planned], color=['#4CAF50', '#FF9800'])
        plt.ylabel('Сумма (тыс. руб.)')
        plt.title('Сравнение фактической и введенной плановой амортизации')
        plt.show()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = AmortizationApp()
    ex.show()
    sys.exit(app.exec_())