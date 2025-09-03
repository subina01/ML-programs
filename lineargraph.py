import plotly.graph_objects as go
slope = 1.2
intercept = 7
x_values = []
y_values = []

for x in range(11):
  x_values.append(x)
  y_values.append(slope * x + intercept)

data = go.Figure(data= go.Scatter(x=x_values, y=y_values, mode ='lines'))

data.update_layout(title = f"Slope = {slope} intercept = {intercept}")
data.show()