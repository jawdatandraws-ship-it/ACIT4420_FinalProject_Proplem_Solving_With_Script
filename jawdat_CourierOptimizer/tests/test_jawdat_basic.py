# very simple pytest tests
from jawdat_CourierOptimizer.jawdat_utils import jawdat_haversine, jawdat_validate_row

def test_jawdat_haversine_zero():
    assert round(jawdat_haversine(0,0,0,0), 6) == 0.0

def test_jawdat_validate_ok():
    row = {"customer":"A","latitude":"59.9","longitude":"10.7","priority":"High","weight_kg":"1.0"}
    ok, reason = jawdat_validate_row(row)
    assert ok and reason == ""
