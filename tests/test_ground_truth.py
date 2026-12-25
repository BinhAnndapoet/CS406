import numpy as np
from streamlit.testing.v1 import AppTest

from app import BASE, SAMPLE, draw_ground_truth, sample_boxes


def test_overlay_preserves_predictions_and_scales_xy_separately():
    prediction = np.zeros((100, 200, 3), dtype=np.uint8)
    prediction[50, 100] = (43, 143, 255)
    overlay = draw_ground_truth(prediction, [[0.5, 0.5, 0.5, 0.6]])
    assert overlay[20, 50, 1] > 200
    assert overlay[80, 150, 1] > 200
    assert not prediction[20, 50].any()
    np.testing.assert_array_equal(overlay[50, 100], prediction[50, 100])


def test_sample_labels_do_not_follow_upload():
    assert len(sample_boxes(SAMPLE)) == 2
    app = AppTest.from_file(str(BASE / "app.py"), default_timeout=15).run()
    assert not app.segmented_control
    app.file_uploader[0].set_value(("upload.jpg", SAMPLE.read_bytes(), "image/jpeg")).run()
    assert not app.exception
    assert not app.segmented_control
    assert not any("vùng được gán nhãn" in c.value for c in app.caption)


def test_result_splits_prediction_and_ground_truth():
    app = AppTest.from_string("""
import numpy as np
import streamlit as st
from app import BASE, viewer

gray = np.zeros((100, 100), dtype=np.uint8)
prediction = np.zeros((100, 100, 3), dtype=np.uint8)
st.session_state.view_mode = "Kết quả"
viewer(gray, "sample", [BASE / "runs/m06/M0"], [(gray, prediction, 0, 10)],
       [[0.5, 0.5, 0.2, 0.2]])
""").run()
    assert not app.exception
    assert app.segmented_control[0].options == ["Ảnh gốc", "Sau xử lý", "Kết quả"]
    assert [button.key for button in app.button] == ["zoom_0", "zoom_1"]
    assert any("Không có vùng nào" in c.value for c in app.caption)
    app.toggle(key="overlay_gt").set_value(True).run()
    assert not app.exception
    assert [button.key for button in app.button] == ["zoom_0"]
