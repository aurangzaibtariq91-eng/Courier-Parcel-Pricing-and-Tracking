
from abc import ABC, abstractmethod


class DeliveryType(ABC):

    def __init__(self, weight):
        self.weight = weight

    @abstractmethod
    def calculate_charges(self):
        pass


class StandardDelivery(DeliveryType):

    def __init__(self, weight):
        super().__init__(weight)

    def calculate_charges(self):
        return 150 + (self.weight * 50)


class ExpressDelivery(DeliveryType):

    def __init__(self, weight):
        super().__init__(weight)

    def calculate_charges(self):
        return 250 + (self.weight * 50)
