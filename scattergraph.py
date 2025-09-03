import plotly.graph_objects as go
xArray = [50,60,70,80,90,100,110,120,130,140,150]
yArray = [7,8,8,9,9,9,10,11,14,14,15]

data = go.Figure(data=go.Scatter(x=xArray, y=yArray, mode='markers'))
data.update_layout(
    title="House Prices vs. Size",
    xaxis=dict(range=[40, 160], title="Square Meters"),
    yaxis=dict(range=[5, 16], title="Price in Millions"),
)
data.show()