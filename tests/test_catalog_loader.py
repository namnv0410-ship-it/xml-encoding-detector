from honda_accounting.catalog_loader import (
    PartCatalog,
)


def test_catalog_create():
    catalog = PartCatalog()

    assert catalog is not None