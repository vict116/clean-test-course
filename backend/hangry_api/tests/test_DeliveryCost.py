from types import SimpleNamespace
from api.controllers import DEFAULT_DELIVERY_FEE, Delivery

def test_LotsOfItems():
  #Arrange
  order = [SimpleNamespace(quantity=5) for _ in range(3)]
  delivery_distance = 6
  #Act
  cost = Delivery.calculate(order,delivery_distance)
  #Assert
  assert cost == 7.5

def test_MiddleOfTheRoadItems():
  #Arrange
  order = [SimpleNamespace(quantity=2) for _ in range(3)]
  delivery_distance = 4
  #Act
  cost = Delivery.calculate(order,delivery_distance)
  #Assert
  assert cost == 5

def test_LittleItems():
  #Arrange
  order = [SimpleNamespace(quantity=3), SimpleNamespace(quantity=1)]
  del_dist = 2
  #Act
  cost = Delivery.calculate(order, del_dist)
  #Assert
  assert cost == DEFAULT_DELIVERY_FEE
