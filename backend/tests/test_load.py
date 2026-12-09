from core.model_manager import model_manager
from core.preprocessing import build_ann_feature_vector, parse_signal_payload, validate_signal_187


def test_load_models_and_shapes():
    model_manager.load_all()

    status = model_manager.status()
    print(status)
    assert all(status.values())

    feature_vector = build_ann_feature_vector(
        {},
        model_manager.metadata["ann_features"]
    )

    print("ANN feature count:", len(feature_vector))
    print("ANN expected count:", len(model_manager.metadata["ann_features"]))
    assert len(feature_vector) == len(model_manager.metadata["ann_features"]) == 58

    signal = validate_signal_187(
        parse_signal_payload(",".join(["0"] * 187))
    )
    print("Validated ECG signal length:", len(signal))
    assert len(signal) == 187
