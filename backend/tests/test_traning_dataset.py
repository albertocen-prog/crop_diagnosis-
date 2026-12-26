import pytest

from app.training.dataset import grouped_train_test_split


def test_grouped_split_is_deterministic_and_keeps_images_separate():
    examples = [
        {"image_ref": "image-a", "label": "rust", "feedback_status": "approved"},
        {"image_ref": "image-a", "label": "rust", "feedback_status": "approved"},
        {"image_ref": "image-b", "label": "blight", "feedback_status": "approved"},
        {"image_ref": "image-c", "label": "rust", "feedback_status": "approved"},
    ]
    train, test = grouped_train_test_split(examples, seed="test")
    train_images = {row["image_ref"] for row in train}
    test_images = {row["image_ref"] for row in test}
    assert train_images.isdisjoint(test_images)
    assert {row["image_ref"] for row in train + test} == {
        row["image_ref"] for row in examples
    }
    assert (train, test) == grouped_train_test_split(examples, seed="test")


def test_grouped_split_rejects_unreviewed_examples():
    with pytest.raises(ValueError, match="approved feedback"):
        grouped_train_test_split([
            {"image_ref": "image-a", "label": "rust", "feedback_status": "pending"},
            {"image_ref": "image-b", "label": "blight", "feedback_status": "approved"},
        ])
