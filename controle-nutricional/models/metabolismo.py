# Define uma classe utilitária para cálculo do metabolismo basal (TMB)
class CalculadoraMetabolismo:
    
    @staticmethod
    def calcular_tmb(peso, altura_cm, idade, sexo):
        """
        Calcula a Taxa de Metabolismo Basal (TMB) com base na fórmula de Harris-Benedict.
        Parâmetros:
            - peso: em kg
            - altura_cm: altura em centímetros
            - idade: em anos
            - sexo: "masculino" ou "feminino"
        Retorna:
            - Valor da TMB em kcal/dia
        """

        # Fórmula para homens
        if sexo.lower() == "masculino":
            return 10 * peso + 6.25 * altura_cm - 5 * idade + 5
        else:
            # Fórmula para mulheres
            return 10 * peso + 6.25 * altura_cm - 5 * idade - 161
