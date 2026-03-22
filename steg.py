# %%
"""
LSB python steg.py encode --in cover.png --file secret.txt --out stego.png (binary payload in images)

Usage:
  steg.py encode --in <carrier> --file <payload> --out <stego_out>
  steg.py decode --in <stego>   --out <extracted_out>
  steg.py (-h | --help)
  steg.py --version

Options:
  --in <path>        Input image path (carrier for encode, stego for decode).
  --file <path>      File to hide (binary allowed) [encode only].
  --out <path>       Output path (image for encode, file for decode).
  -h --help          Show help.
  --version          Show version.
Notes:
  • Prefer lossless formats (PNG) for output. JPEG will corrupt hidden bits.
"""

import cv2
import numpy as np
from docopt import docopt


class SteganographyException(Exception):
    pass


class LSBSteg:
    def __init__(self, im: np.ndarray):
        if im is None or im.ndim != 3 or im.shape[2] < 3:
            raise SteganographyException("Expecting a color image (H×W×3).")
        self.image = im
        self.height, self.width, self.nbchannels = im.shape
        self.size = self.width * self.height

        # Bit masks for successive bit-planes (LSB -> MSB)
        self.maskONEValues = [1, 2, 4, 8, 16, 32, 64, 128]
        self.maskONE = self.maskONEValues.pop(0)

        self.maskZEROValues = [254, 253, 251, 247, 239, 223, 191, 127]
        self.maskZERO = self.maskZEROValues.pop(0)

        self.curwidth = 0
        self.curheight = 0
        self.curchan = 0

    def put_binary_value(self, bits: str):
        for c in bits:
            val = list(self.image[self.curheight, self.curwidth])
            if int(c) == 1:
                val[self.curchan] = int(val[self.curchan]) | self.maskONE
            else:
                val[self.curchan] = int(val[self.curchan]) & self.maskZERO
            self.image[self.curheight, self.curwidth] = tuple(val)
            self.next_slot()

    def next_slot(self):
        if self.curchan == self.nbchannels - 1:
            self.curchan = 0
            if self.curwidth == self.width - 1:
                self.curwidth = 0
                if self.curheight == self.height - 1:
                    self.curheight = 0
                    if self.maskONE == 128:
                        raise SteganographyException("No available slot remaining (image filled).")
                    else:
                        self.maskONE = self.maskONEValues.pop(0)
                        self.maskZERO = self.maskZEROValues.pop(0)
                else:
                    self.curheight += 1
            else:
                self.curwidth += 1
        else:
            self.curchan += 1

    def read_bit(self) -> str:
        val = self.image[self.curheight, self.curwidth][self.curchan]
        val = int(val) & self.maskONE
        self.next_slot()
        return "1" if val > 0 else "0"

    def read_bits(self, nb: int) -> str:
        return "".join(self.read_bit() for _ in range(nb))

    def read_byte(self) -> str:
        return self.read_bits(8)

    @staticmethod
    def binary_value(val: int, bitsize: int) -> str:
        binval = bin(val)[2:]
        if len(binval) > bitsize:
            raise SteganographyException("binary value larger than expected size")
        return binval.zfill(bitsize)

    def byteValue(self, val: int) -> str:
        return self.binary_value(val, 8)

    # ---- Binary payload API (recommended) ----
    def encode_binary(self, data: bytes) -> np.ndarray:
        l = len(data)
        capacity_bits = self.width * self.height * self.nbchannels * len([1,2,4,8,16,32,64,128])
        # We consume bit-planes progressively, but to keep it simple we check minimally:
        if self.width * self.height * self.nbchannels < l + 64:
            raise SteganographyException("Carrier image not big enough for payload.")
        self.put_binary_value(self.binary_value(l, 64))
        for byte in data:
            self.put_binary_value(self.byteValue(int(byte)))
        return self.image

    def decode_binary(self) -> bytes:
        l = int(self.read_bits(64), 2)
        out = bytearray()
        for _ in range(l):
            out.append(int(self.read_byte(), 2))
        return bytes(out)


def _force_png_if_lossy(path: str) -> str:
    lossy = {".jpg", ".jpeg"}
    lower = path.lower()
    for ext in lossy:
        if lower.endswith(ext):
            return lower[: -len(ext)] + ".png"
    return path


def main():
    args = docopt(__doc__, version="0.2")

    in_path = args["--in"]
    out_path = args["--out"]

    img = cv2.imread(in_path, cv2.IMREAD_COLOR)
    if img is None:
        raise SteganographyException(f"Cannot read image: {in_path}")

    steg = LSBSteg(img)

    if args["encode"]:
        out_path = _force_png_if_lossy(out_path)
        data = open(args["--file"], "rb").read()
        res = steg.encode_binary(data)
        if not cv2.imwrite(out_path, res):
            raise SteganographyException(f"Failed to write: {out_path}")
        print(f"Encoded {len(data)} bytes → {out_path}")

    elif args["decode"]:
        raw = steg.decode_binary()
        with open(out_path, "wb") as f:
            f.write(raw)
        # Diagnostics about the recovered file
        import os, sys, subprocess, shutil
        abs_path = os.path.abspath(out_path)
        size = os.path.getsize(abs_path)
        print(f"Decoded {size} bytes → {abs_path}", flush=True)

    # Only attempt to run if user asked for it
        if args.get("--autorun"):
            # --- PYTHON auto-run ---
            if out_path.lower().endswith(".py"):
                py = sys.executable  # current interpreter (your venv)
                workdir = os.path.dirname(abs_path) or "."
                print(f"▶ Autorun enabled: executing Python script", flush=True)
                print(f"   Interpreter: {py}", flush=True)
                print(f"   Workdir:     {os.path.abspath(workdir)}", flush=True)

                # Optional: peek the first line to ensure it's a python script
                try:
                    with open(abs_path, "r", encoding="utf-8", errors="replace") as fh:
                        head = fh.readline().rstrip("\n")[:120]
                    print(f"   First line:  {head}", flush=True)
                except Exception as e:
                    print(f"   (couldn't read first line: {e})", flush=True)

                result = subprocess.run(
                    [py, abs_path],
                    cwd=workdir,
                    capture_output=True,
                    text=True
                )
                print("---- Program STDOUT ----")
                print(result.stdout, end="")
                print("---- Program STDERR ----")
                print(result.stderr, end="")
                print(f"---- Exit code: {result.returncode} ----", flush=True)
                if result.returncode == 0:
                    print("✅ Program finished successfully.", flush=True)
                else:
                    print("❌ Program failed. See STDERR above.", flush=True)


if __name__ == "__main__":
    main()



