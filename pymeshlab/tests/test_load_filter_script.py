import pymeshlab as ml
import pytest


def test_load_missing_filter_script(tmp_path):
    mesh_set = ml.MeshSet()
    with pytest.raises(ml.PyMeshLabException, match="absent[.]mlx"):
        mesh_set.load_filter_script(str(tmp_path / "absent.mlx"))


def test_load_saved_filter_script(tmp_path):
    mesh_set = ml.MeshSet()
    script = str(tmp_path / "valid.mlx")
    mesh_set.save_filter_script(script)
    mesh_set.load_filter_script(script)
    mesh_set.apply_filter_script()
