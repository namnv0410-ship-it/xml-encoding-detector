from honda_accounting.motorcycle_catalog import (
    MotorcycleCatalog,
)


def test_catalog_create():
    catalog = MotorcycleCatalog()

    assert catalog is not None