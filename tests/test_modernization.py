import struct
import tempfile
import unittest
from io import BytesIO
from pathlib import Path
from unittest.mock import patch

from remarkable_fs.documents import convert_document
from remarkable_fs.rM2svg import lines2cairo


class ConvertDocumentTests(unittest.TestCase):
    def test_pdf_and_epub_are_passed_through(self):
        pdf = b"%PDF-1.7\n"
        epub = b"PK\x03\x04"

        self.assertEqual(convert_document(pdf), ("pdf", pdf))
        self.assertEqual(convert_document(epub), ("epub", epub))

    def test_external_conversion_uses_argument_list_and_returns_output(self):
        converted_pdf = b"%PDF-1.7 converted\n"

        def fake_run(command, check):
            Path(command[-1]).write_bytes(converted_pdf)

        with patch("remarkable_fs.documents.subprocess.run", side_effect=fake_run) as run:
            result = convert_document(b"%!PS-Adobe test")

        self.assertEqual(result, ("pdf", converted_pdf))
        self.assertIsInstance(run.call_args.args[0], list)
        self.assertTrue(run.call_args.kwargs["check"])

    def test_unsupported_input_is_rejected(self):
        with self.assertRaises(OSError):
            convert_document(b"not a supported document")


class Rm2SvgTests(unittest.TestCase):
    def test_exports_with_fpdf2(self):
        header = b"reMarkable lines with selections and layers"
        lines_file = (
            struct.pack("<{}sI".format(len(header)), header, 1)
            + struct.pack("<BBH", 1, 0, 0)
            + struct.pack("<I", 1)
            + struct.pack("<IIIfI", 2, 0, 0, 1.0, 2)
            + struct.pack("<fffff", 1.0, 1.0, 0.5, 0.5, 0.0)
            + struct.pack("<fffff", 2.0, 2.0, 0.5, 0.5, 0.0)
        )

        with tempfile.TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "notes.pdf"
            lines2cairo(BytesIO(lines_file), str(output_path), None)
            self.assertTrue(output_path.read_bytes().startswith(b"%PDF"))


if __name__ == "__main__":
    unittest.main()
