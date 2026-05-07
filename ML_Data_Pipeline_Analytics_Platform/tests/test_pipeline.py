from backend.pipeline.run_pipeline import transform_data
import pandas as pd

def test_transform_data_creates_engagement_score():
    df = pd.DataFrame({
        "event_id": [1],
        "user_id": ["U1"],
        "session_duration": [120],
        "pages_viewed": [5],
        "cart_value": [1000],
        "previous_purchases": [2],
        "converted": [1],
        "traffic_source": ["organic"],
        "device": ["mobile"]
    })

    result = transform_data(df)

    assert "engagement_score" in result.columns
    assert len(result) == 1
