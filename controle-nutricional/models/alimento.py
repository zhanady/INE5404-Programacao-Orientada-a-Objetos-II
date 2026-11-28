# Classe que representa um alimento com suas informações nutricionais
class Alimento:
    def __init__(self, nome, quantidade_gramas, calorias, macronutriente):
        # Inicializa os atributos do alimento com os dados fornecidos
        self.nome = nome                            # Nome do alimento (ex: arroz)
        self.quantidade = quantidade_gramas         # Quantidade do alimento em gramas
        self.calorias = calorias                    # Valor energético do alimento em kcal
        self.macronutriente = macronutriente        # Principal macronutriente (ex: carboidrato, proteína)

    # Método que retorna uma string resumida com nome e calorias
    def info(self):
        return f"{self.nome} - {self.calorias} kcal"
