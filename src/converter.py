import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageOps


class VectorizerEngine:

    def __init__(self):
        self.process = None
        self.cancelled = False

    def cancel(self):
        self.cancelled = True
        if self.process:
            self.process.terminate()

    def _run_with_progress(self, cmd, progress_callback=None):
        self.process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True
        )

        while True:
            if self.cancelled:
                break

            line = self.process.stderr.readline()
            if not line:
                break

            if progress_callback:
                progress_callback(line)

        self.process.wait()

        if self.process.returncode != 0 and not self.cancelled:
            raise RuntimeError("Error en proceso externo.")

    def _png_to_pbm(self, input_png, output_pbm, threshold=140):
        with Image.open(input_png) as im:
            im = im.convert("L")
            im = ImageOps.autocontrast(im)
            bw = im.point(lambda p: 255 if p > threshold else 0, mode="1")
            bw.save(output_pbm)

    def vectorize(self, input_path, progress_callback=None):

        input_path = Path(input_path)
        ext = input_path.suffix.lower()

        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)

            png_file = tmp / "input.png"
            pbm_file = tmp / "input.pbm"
            svg_file = input_path.with_suffix(".svg")

            # 🔥 SOPORTE PDF
            if ext == ".pdf":
                self._run_with_progress([
                    "magick",
                    "-density", "300",
                    f"{input_path}[0]",
                    str(png_file)
                ], progress_callback)
            else:
                with Image.open(input_path) as im:
                    im.save(png_file)

            if self.cancelled:
                return None

            self._png_to_pbm(png_file, pbm_file)

            self._run_with_progress([
                "potrace",
                str(pbm_file),
                "-s",
                "-o",
                str(svg_file)
            ], progress_callback)

        return svg_file