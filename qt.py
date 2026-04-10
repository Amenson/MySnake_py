import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow,
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QLabel, QLineEdit, QTextEdit, QMessageBox)
from PyQt6.QtGui import QFont, QColor
from PyQt6.QtCore import Qt

class FenetreNotes(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Bloc-notes Pro')
        self.setMinimumSize(700, 500)

        # Widget central
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # Barre de titre
        titre = QLabel('📒 Bloc-notes')
        titre.setFont(QFont('Arial', 18, QFont.Weight.Bold))
        titre.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(titre)

        # Zone de texte principale
        self.editeur = QTextEdit()
        self.editeur.setFont(QFont('Courier New', 11))
        self.editeur.setPlaceholderText('Commencez à écrire…')
        layout.addWidget(self.editeur)

        # Barre de boutons
        barre = QHBoxLayout()
        for texte, couleur, action in [
            ('💾 Sauvegarder', '#2E75B6', self.sauvegarder),
            ('🗑 Effacer',      '#dc3545', self.effacer),
            ('ℹ️ À propos',     '#6c757d', self.a_propos),
        ]:
            btn = QPushButton(texte)
            btn.setStyleSheet(f'background:{couleur};color:white;padding:6px 12px;'
                              f'border-radius:4px;font-size:13px;')
            btn.clicked.connect(action)
            barre.addWidget(btn)
        layout.addLayout(barre)

    def sauvegarder(self):
        texte = self.editeur.toPlainText()
        with open('notes.txt', 'w', encoding='utf-8') as f:
            f.write(texte)
        QMessageBox.information(self, 'Succès', 'Notes sauvegardées !')

    def effacer(self):
        if QMessageBox.question(self, 'Confirmer',
                'Effacer tout le contenu ?') == QMessageBox.StandardButton.Yes:
            self.editeur.clear()

    def a_propos(self):
        QMessageBox.about(self, 'À propos',
            'Bloc-notes Pro v1.0\nDéveloppé avec Python + PyQt6')

if __name__ == '__main__':
    app = QApplication(sys.argv)
    fenetre = FenetreNotes()
    fenetre.show()
    sys.exit(app.exec())

