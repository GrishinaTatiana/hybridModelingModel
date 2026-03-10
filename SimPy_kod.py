import simpy
from Mesa_Agents import ClientAgent


# SIMPY (ЛОГИКА ПРОЦЕССОВ)
class BankModule:
    def __init__(self, n_tellers=2):
        self.env = simpy.Environment()
        self.tellers = simpy.Resource(self.env, capacity=n_tellers)

    def service_process(self, agent, duration):
        arrival_time = self.env.now
        accumulated_discomfort = 0  # Накопленное недовольство

        with self.tellers.request() as req:
            # Цикл ожидания очереди
            while not req.triggered:
                # 1. Считаем дискомфорт за ЭТОТ шаг (зависит от текущей темп. модели)
                # Чем выше температура, тем быстрее растет дискомфорт
                current_temp = agent.model.temperature
                heat_factor = current_temp / 25.0
                accumulated_discomfort += 1.0 * heat_factor

                # 2. Проверяем: не превысил ли дискомфорт базовое терпение?
                if accumulated_discomfort >= agent.base_patience:
                    agent.status = "LEFT"
                    return  # Агент уходит из очереди, не дождавшись

                # 3. Ждем 1 шаг или освобождения кассы
                # yield req | self.env.timeout(1) — ждем что наступит раньше
                yield req | self.env.timeout(1)

            # Если вышли из цикла и req.triggered == True, значит касса свободна
            agent.status = "BEING_SERVED"
            yield self.env.timeout(duration)  # Само обслуживание
            agent.status = "SERVED"
