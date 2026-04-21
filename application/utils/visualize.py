import plotly.express as px
import pandas as pd

LABELS = [
    'airplane', 'automobile', 'bird', 'cat', 'deer',
    'dog', 'frog', 'horse', 'ship', 'truck'
]


def confidence_chart(predictions):
    """Create a horizontal bar chart of prediction confidence for all 10 classes.

    Args:
        predictions: numpy array of shape (1, 10) — model output probabilities.

    Returns:
        A Plotly Figure with horizontal bars, sorted ascending by confidence.
    """
    df = pd.DataFrame({
        'Class': LABELS,
        'Confidence': predictions[0] * 100
    })
    df = df.sort_values('Confidence', ascending=True)

    fig = px.bar(
        df,
        x='Confidence',
        y='Class',
        orientation='h',
        color_discrete_sequence=['#c96442'],
        range_x=[0, 100]
    )

    fig.update_layout(
        showlegend=False,
        height=350,
        margin=dict(l=0, r=0, t=0, b=0)
    )

    return fig
