from .xml_parser import (
    XmlParser,
)

from .pgh_parser import (
    PghParser,
)

from .vehicle_mapper import (
    VehicleMapper,
)

from .vehicle_validator import (
    VehicleValidator,
)

from .validation_report_writer import (
    ValidationReportWriter,
)

from pathlib import Path

from .import_result import (
    ImportResult,
)

from .nk_builders import (
    NkBuilder,
)

from .nk_excel_exporter import (
    NkExcelExporter,
)



class MotorcycleImportService:

    def __init__(
        self,
        xml_parser: XmlParser,
        pgh_parser: PghParser,
        catalog_loader,
        vehicle_mapper: VehicleMapper,
        validator: VehicleValidator,
    ):
        self._xml_parser = xml_parser

        self._pgh_parser = pgh_parser

        self._catalog_loader = catalog_loader

        self._vehicle_mapper = vehicle_mapper

        self._validator = validator

        self._report_writer = (
            ValidationReportWriter()
        )

    def generate(
        self,
        xml_file,
        pgh_file,
        catalog_file,
    ):

        invoice = (
            self._xml_parser
            .parse(xml_file)
        )

        vehicles = (
            self._pgh_parser
            .parse(pgh_file)
        )

        catalog = (
            self._catalog_loader
            .load(catalog_file)
        )

        mapping_results = [
            self._vehicle_mapper.map(
                vehicle
            )
            for vehicle in vehicles
        ]

        validation_report = None

        mapped_vehicles = [
            result.mapped_vehicle
            for result in mapping_results
            if result.mapping_success
        ]

        report = (
            self._validator
            .validate(
                mapped_vehicles,
                invoice,
            )
        )

        self._report_writer.write(
            report,
            Path(
                "output/validation_report.txt"
            ),
        )

        return ImportResult(
            report=report,
        )

        if report.has_errors:

            return ImportResult(
                report=report,
            )

        nk_xm_rows = (
            NkBuilder.build_nk_xm_rows(
                invoice,
                mapped_vehicles,
            )
        )

        nk_mqc_rows = (
            NkBuilder.build_nk_mqc_rows(
                invoice,
                mapped_vehicles,
            )
        )

        nk_xm_file = (
            Path(
                "output/NK_XM.xlsx"
            )
        )

        nk_mqc_file = (
            Path(
                "output/NK_MQC_XM.xlsx"
            )
        )

        NkExcelExporter.export_nk_xm(
            nk_xm_rows,
            nk_xm_file,
        )

        NkExcelExporter.export_nk_mqc(
            nk_mqc_rows,
            nk_mqc_file,
        )

        return ImportResult(
            report=report,
            nk_xm_file=nk_xm_file,
            nk_mqc_file=nk_mqc_file,
        )