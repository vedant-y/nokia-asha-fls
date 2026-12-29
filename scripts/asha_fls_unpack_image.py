#!/usr/bin/env python3
"""Extract a FAT16 volume from a Nokia Asha IMAGE flash file."""

import argparse
import io
import struct
import warnings
from pathlib import Path
from kaitaistruct import KaitaiStructError

with warnings.catch_warnings():
    # TODO: delete this asap
    warnings.filterwarnings("ignore", "pkg_resources is deprecated", module="fs")
    from fs.copy import copy_fs
    from fs.errors import FSError
    from fs.osfs import OSFS
    from pyfatfs import PyFATException
    from pyfatfs.PyFatFS import PyFatBytesIOFS

from schemas.asha_dat_fat16 import AshaDatFat16
from schemas.asha_fls import AshaFls


class Fat16Volume(io.RawIOBase):
    BOOT_SIGNATURE = 0xaa55
    SECTOR_SIZE = 512

    def __init__(self, data, num_sectors, offsets=None):
        self.data = memoryview(data)
        self.offsets = offsets
        self.size = num_sectors * self.SECTOR_SIZE
        if offsets is None:
            self.size = min(self.size, len(data))
        self.pos = 0

    def readable(self):
        return True

    def seekable(self):
        return True

    def seek(self, offset, whence=io.SEEK_SET):
        self._checkClosed()
        if whence == io.SEEK_CUR:
            offset += self.pos
        elif whence == io.SEEK_END:
            offset += self.size
        elif whence != io.SEEK_SET:
            raise ValueError(f"seriously? whence={whence}")
        if offset < 0:
            raise ValueError(f"seriously? offset={offset}")
        self.pos = offset
        return offset

    def readinto(self, buffer):
        self._checkClosed()
        count = max(0, min(len(buffer), self.size - self.pos))
        if self.offsets is None:
            buffer[:count] = self.data[self.pos:self.pos + count]
            self.pos += count
            return count

        written = 0
        while written < count:
            sector, skip = divmod(self.pos + written, self.SECTOR_SIZE)
            offset = self.offsets.get(sector)
            if offset is None:
                if written:
                    break
                raise RuntimeError(f"where is the sector {sector}")
            start = offset + skip
            length = min(self.SECTOR_SIZE - skip, count - written)
            buffer[written:written + length] = self.data[start:start + length]
            written += length
        self.pos += written
        return written


def open_volume(data):
    image = AshaDatFat16.from_bytes(data)
    boot = image.boot
    offsets = {} if image.ftl else None

    for block in image.blocks or ():
        if block.spare.signature != image.block_signature:
            pass  # idgaf

        for slot in block.slots:
            if slot.unused:
                continue
            if not slot.mapped:
                continue
            if slot.sector in offsets:
                raise RuntimeError(f"oh dear sector {slot.sector} is mapped twice")

            offsets[slot.sector] = slot.offset
            if slot.sector == 0:
                boot = slot.boot

    if boot is None:
        raise RuntimeError("oh darling there is no boot sector")
    if offsets is not None and max(offsets.keys()) >= boot.num_sectors:
        pass  # idgaf

    if (boot.signature != Fat16Volume.BOOT_SIGNATURE
        or boot.bytes_per_sector != Fat16Volume.SECTOR_SIZE):
        raise RuntimeError("oh darling the boot sector is invalid")

    return Fat16Volume(data, boot.num_sectors, offsets)


def extract_volume(volume, output_path):
    with warnings.catch_warnings():
        warnings.filterwarnings("error", "One or more FATs differ")
        with PyFatBytesIOFS(volume, encoding="cp437") as source:
            if source.fs.fat_type != 16:
                raise RuntimeError("oh man the fat fs is not 16")

            with OSFS(str(output_path), create=True) as target:
                try:
                    copy_fs(source, target)
                except (RuntimeError, IndexError) as error:
                    raise RuntimeError(f"oh man. {error}") from error


def unpack(input_path, output_path):
    if not input_path.is_file():
        raise RuntimeError("what kind of file is this")

    output_path.mkdir(parents=True, exist_ok=True)
    if not output_path.is_dir():
        raise RuntimeError("what kind of directory is this")
    if any(output_path.iterdir()):
        raise RuntimeError("how about emptying the directory first")

    payload = None
    with AshaFls.from_file(input_path) as fls:
        for record in fls.records:
            if record.payload is not None:
                if payload is not None:
                    raise RuntimeError("oh dear there are multiple payloads")
                payload = record.payload

    if payload is None:
        raise RuntimeError("where is the payload")

    with open_volume(payload.stream) as volume:
        extract_volume(volume, output_path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fls", type=Path)
    parser.add_argument("dir", type=Path)
    args = parser.parse_args()

    try:
        unpack(args.fls, args.dir)
    except (KaitaiStructError, EOFError) as error:
        parser.exit(1, f"it's the fls. {error}\n")
    except (PyFATException, struct.error) as error:
        parser.exit(1, f"it's the fat. {error}\n")
    except (RuntimeError, FSError, OSError, UserWarning) as error:
        parser.exit(1, f"it's you. {error}\n")
