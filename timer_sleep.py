import subprocess
import datetime

def schedule_shutdown(target_time_str):
    """
    Calcula a diferença em segundos entre o horário atual e o horário alvo (HH:mm)
    e agenda o desligamento do sistema.
    
    :param target_time_str: Horário alvo no formato "HH:mm" (24 horas).
    """
    try:
        # Obtém o horário atual
        now = datetime.datetime.now()
        
        # Analisa a string de horário alvo
        target_hour, target_minute = map(int, target_time_str.split(':'))
        
        # Cria um objeto datetime para o horário alvo hoje
        target_time = now.replace(hour=target_hour, minute=target_minute, second=0, microsecond=0)
        
        # Se o horário alvo já passou hoje, assume que é para amanhã
        if target_time <= now:
            target_time += datetime.timedelta(days=1)
            
        # Calcula a diferença em segundos
        time_diff = target_time - now
        seconds_remaining = int(time_diff.total_seconds())
        
        print(f"Horário atual: {now.strftime('%H:%M:%S')}")
        print(f"Agendando desligamento para: {target_time.strftime('%d/%m/%Y %H:%M:%S')}")
        print(f"Tempo restante: {seconds_remaining} segundos ({time_diff})")
        
        # Executa o comando de shutdown
        # /s = shutdown, /t = tempo em segundos
        subprocess.run(["shutdown", "/s", "/t", str(seconds_remaining)], check=True)
        
    except ValueError:
        print("Erro: Formato de horário inválido. Use 'HH:mm'.")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")

def cancel_shutdown():
    """
    Cancela qualquer agendamento de desligamento pendente.
    """
    try:
        print("Cancelando agendamento de desligamento...")
        # /a = abort (cancela o desligamento)
        result = subprocess.run(["shutdown", "/a"], capture_output=True)
        if result.returncode == 0:
            print("Agendamento cancelado com sucesso.")
        else:
            print("Não foi possível cancelar (talvez não houvesse agendamento ou erro de permissão).")
    except Exception as e:
        print(f"Erro ao cancelar: {e}")

def main_menu():
    while True:
        print("\n--- Menu de Agendamento de Desligamento ---")
        print("1. Agendar Desligamento")
        print("2. Cancelar Desligamento Agendado")
        print("3. Sair")
        
        choice = input("Escolha uma opção: ")
        
        if choice == '1':
            time_str = input("Digite o horário para desligar (HH:mm): ")
            schedule_shutdown(time_str)
        elif choice == '2':
            cancel_shutdown()
        elif choice == '3':
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main_menu()
