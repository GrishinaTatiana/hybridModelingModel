

# ИНТЕРФЕЙСНЫЙ СЛОЙ (BRIDGE)
class BankBridge:
    def __init__(self, bank):
        self.bank = bank


    def start_service(self, agent, duration):
        self.bank.env.process(self.bank.service_process(agent, duration))

    def sync(self, until_time):
        if self.bank.env.now < until_time:
            self.bank.env.run(until=until_time)