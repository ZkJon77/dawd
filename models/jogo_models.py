# Importa o objeto db de 'db', que fornece as funcionalidades do SQLAlchemy para interagir com o banco de dados
from db import db  

# Define a classe Carro que representa a tabela 'carros' no banco de dados
class jogo(db.Model):  
    # Define o nome da tabela no banco de dados
    __tablename__ = 'jogo'  

    # Define as colunas da tabela 'carros'
    id = db.Column(db.Integer, primary_key=True)  # Coluna para o ID do carro, chave primária
    titulo = db.Column(db.String(80), nullable=False)  # Coluna para o modelo do carro, não pode ser nulo
    genero = db.Column(db.String(80), nullable=False)  # Coluna para a marca do carro, não pode ser nulo
    desenvolvedor = db.Column(db.String(80), nullable=False)  # Coluna para o ano do carro, não pode ser nulo
    plataforma = db.Column(db.String(80), nullable=False)

    # Método para retornar os dados do carro como um dicionário
    def json(self):  
        return {
            'id': self.id,  # ID do jogo
            'titulo': self.titulo, 
            'genero': self.genero,  
            'desenvolvedor': self.desenvolvedor,  
            'plataforma': self.plataforma 
        }
