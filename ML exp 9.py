import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
x = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]).reshape(-1, 1)
y = np.array([1, 4, 9, 16, 25, 36, 49, 64, 81, 100])
linear_model = LinearRegression()
linear_model.fit(x, y)
y_linear = linear_model.predict(x)
poly = PolynomialFeatures(degree=2)
x_poly = poly.fit_transform(x)
poly_model = LinearRegression()
poly_model.fit(x_poly, y)
y_poly = poly_model.predict(x_poly)
print("Linear Regression MSE:", mean_squared_error(y, y_linear))
print("Polynomial Regression MSE:", mean_squared_error(y, y_poly))
print("\nLinear Regression Predictions:")
print(y_linear)
print("\nPolynomial Regression Predictions:")
print(y_poly)
