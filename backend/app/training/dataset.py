from hashlib import sha256
from typing import Any


def grouped_train_test_split(
    examples: list[dict[str, Any]],
    *,
    test_fraction: float = 0.2,
    seed: str = "crop-diagnosis-v1",
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Split by image reference so duplicate observations never leak across splits."""
    if not 0 < test_fraction < 1:
        raise ValueError("test_fraction must be between 0 and 1")
    if len(examples) < 2:
        raise ValueError("At least two image groups are required for a train/test split")

    groups: dict[str, list[dict[str, Any]]] = {}
    for item in examples:
        image_ref = item.get("image_ref")
        label = item.get("label")
        if not image_ref or not label or item.get("feedback_status") != "approved":
            raise ValueError("Every training example must have an image_ref, label, and approved feedback")
        groups.setdefault(str(image_ref), []).append(item)

    if len(groups) < 2:
        raise ValueError("At least two distinct images are required to prevent leakage")

    ordered_groups = sorted(
        groups,
        key=lambda image_ref: sha256(f"{seed}:{image_ref}".encode("utf-8")).hexdigest(),
    )
    test_count = min(len(ordered_groups) - 1, max(1, round(len(ordered_groups) * test_fraction)))
    test_groups = set(ordered_groups[:test_count])
    train = [item for image_ref, items in groups.items() if image_ref not in test_groups for item in items]
    test = [item for image_ref, items in groups.items() if image_ref in test_groups for item in items]
    return train, test

__all__ = ["grouped_train_test_split"]
