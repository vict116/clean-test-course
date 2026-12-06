from api.controllers import DEFAULT_DELIVERY_FEE, Tax

def test_SimpleTax():
  #Arrange
  subtotal = 15
  deliveryFee = DEFAULT_DELIVERY_FEE
  #Act
  tax = Tax.calculate(subtotal, deliveryFee)
  #Assert
  assert tax == 1.53
