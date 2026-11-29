"""End-to-end motion and video-output contracts for the standalone experiment."""

import numpy as np
import pytest
import torch

from lgn_eye import LGNConfig, LGNPipeline
from lgn_eye.temporal import TemporalAttentionLayer


def test_default_pipeline_detects_motion_and_estimates_flow():
    pipeline = LGNPipeline(LGNConfig(device="cpu", width=160, height=120))
    detected = False
    flow = False
    for index in range(10):
        frame = np.zeros((120, 160, 3), dtype=np.uint8)
        x = 20 + index * 8
        frame[40:70, x:x + 30] = 255
        result = pipeline.process_frame(frame)
        detected |= bool(result["rois"])
        flow |= bool(np.any(result["flow_magnitude"] > 0))
    assert detected, "Default parameters must send moving regions to optical flow"
    assert flow, "The complete default pipeline must estimate nonzero optical flow"


def test_first_frame_initializes_history_without_motion():
    pipeline = LGNPipeline(LGNConfig(device="cpu", width=160, height=120))
    frame = np.random.default_rng(42).integers(0, 256, (120, 160, 3), dtype=np.uint8)
    result = pipeline.process_frame(frame)
    assert not np.any(result["temporal_diff"])
    assert not np.any(result["events"])
    assert not result["rois"]


def test_buffers_follow_the_resolved_device(monkeypatch):
    # The meta device exercises placement without requiring a CUDA device.
    monkeypatch.setattr(LGNConfig, "resolve_device", lambda self: torch.device("meta"))
    layer = TemporalAttentionLayer(LGNConfig(device="cpu"))
    assert layer.lum_weights.device.type == "meta"


class Capture:
    def __init__(self):
        self.frames = [np.zeros((121, 161, 3), dtype=np.uint8)]
        self.released = False

    def isOpened(self):
        return True

    def get(self, prop):
        import cv2
        return {
            cv2.CAP_PROP_FPS: 24.0,
            cv2.CAP_PROP_FRAME_WIDTH: 161,
            cv2.CAP_PROP_FRAME_HEIGHT: 121,
            cv2.CAP_PROP_FRAME_COUNT: 1,
        }.get(prop, 0)

    def read(self):
        if self.frames:
            return True, self.frames.pop(0)
        return False, None

    def release(self):
        self.released = True


class Writer:
    def __init__(self, size, opened=True):
        self.size = size
        self.opened = opened
        self.written = []
        self.released = False

    def isOpened(self):
        return self.opened

    def write(self, frame):
        assert self.size == (frame.shape[1], frame.shape[0])
        self.written.append(frame.copy())

    def release(self):
        self.released = True


@pytest.mark.parametrize("opened", [True, False])
def test_video_writer_uses_render_size_and_checks_open(monkeypatch, opened):
    import lgn_eye.pipeline as module
    capture = Capture()
    writers = []
    monkeypatch.setattr(module.cv2, "VideoCapture", lambda path: capture)

    def writer_factory(path, codec, fps, size):
        writer = Writer(size, opened)
        writers.append(writer)
        return writer

    monkeypatch.setattr(module.cv2, "VideoWriter", writer_factory)
    pipeline = LGNPipeline(LGNConfig(device="cpu", width=161, height=121))
    if opened:
        pipeline.run_video("input.mp4", "output.mp4")
        assert len(writers[0].written) == 1
    else:
        with pytest.raises(RuntimeError, match="output video"):
            pipeline.run_video("input.mp4", "output.mp4")
    assert capture.released
    assert writers[0].released
