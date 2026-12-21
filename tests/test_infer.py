from pathlib import Path
from unittest.mock import MagicMock, Mock

import cv2
import numpy as np
import pytest
import torch

from infer import predict_image
from rsna.common import read_json
from rsna.preprocess import transform


@pytest.mark.parametrize("num_boxes", [0, 1])
def test_m63_draws_on_processed_image(num_boxes):
    info = read_json(Path(__file__).resolve().parents[1] / "runs/m06/M6_3_M5_M2/run.json")
    gray = np.tile(np.arange(256, dtype=np.uint8), (128, 1))
    expected = transform(gray, info["preprocess"])
    assert not np.array_equal(gray, expected)

    boxes = MagicMock()
    boxes.xyxy = torch.tensor([[30, 40, 90, 100]])[:num_boxes]
    boxes.conf = torch.tensor([0.8])[:num_boxes]
    boxes.__len__.return_value = num_boxes
    model = Mock()
    model.predict.return_value = [Mock(boxes=boxes)]

    processed, annotated, count = predict_image(model, gray, info, 0.25, "cpu")

    expected_bgr = cv2.cvtColor(expected, cv2.COLOR_GRAY2BGR)
    np.testing.assert_array_equal(processed, expected)
    np.testing.assert_array_equal(model.predict.call_args.args[0], expected_bgr)
    assert count == num_boxes
    if num_boxes:
        np.testing.assert_array_equal(annotated[40, 60], [43, 143, 255])
        np.testing.assert_array_equal(annotated[:, 128:], expected_bgr[:, 128:])
    else:
        np.testing.assert_array_equal(annotated, expected_bgr)
