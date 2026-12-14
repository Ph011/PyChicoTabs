from datetime import datetime

semana = ("SEG", "TER", "QUA", "QUI", "SEX", "SAB", "DOM")
mes = ("JAN","FEV","MAR","ABR","MAI","JUN","JUL","AGO","SET","OUT","NOV","DEZ")
class DiaHorario:
    """
    Classe responsavel por retornar Dias e Horarios

    Métodos:
    data() -> Retorna str(Dia/Mês/Ano)
    horario() -> Retorna str(Horas:Minutos:Segundos)
    relogio() -> Exibe o horário atual continuadamente
    dia() -> Retorna o dia formatado DOM 12 DEZ 2026.
    """

    @staticmethod
    def data():
        """Retorna a data atual em 'Dia/Mês/Ano'."""
        return datetime.now().strftime("%d/%m/%Y")

    @staticmethod
    def horario():
        """Retorna o horario atual em 'Horas:Minutos:Segundos'."""
        return datetime.now().strftime("%H:%M")

    @staticmethod
    def relogio():
        """Exibe o horário atual continuadamente.

        while True -> Faz ser constante.
        if/else -> verifica se os segundos estão cravados em '00'.
        while =! '00' -> Espera segundo a segundo até cravar em '00', apos isso retorna a cada 60 segundos.
        """
        from time import sleep
        while True:
            if datetime.now().strftime("%S") == "00":
                print(datetime.now().strftime("%H:%M:%S"))
                sleep(60)
            else:
                while datetime.now().strftime("%S") != "00":
                    sleep(1)

    @staticmethod
    def dia():
        """Retorna o dia formatado DOM 12 DEZ 2026."""
        agora = datetime.now()
        return f"{semana[agora.weekday()]} {agora.strftime('%d')} {mes[agora.month - 1]} {agora.strftime('%Y')}"