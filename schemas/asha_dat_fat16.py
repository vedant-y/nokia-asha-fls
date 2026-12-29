# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import KaitaiStruct, KaitaiStream, BytesIO


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class AshaDatFat16(KaitaiStruct):
    def __init__(self, _io, _parent=None, _root=None):
        super(AshaDatFat16, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self
        self._read()

    def _read(self):
        pass


    def _fetch_instances(self):
        pass
        _ = self.block_signature
        if hasattr(self, '_m_block_signature'):
            pass

        _ = self.blocks
        if hasattr(self, '_m_blocks'):
            pass
            for i in range(len(self._m_blocks)):
                pass
                self._m_blocks[i]._fetch_instances()


        _ = self.boot
        if hasattr(self, '_m_boot'):
            pass
            self._m_boot._fetch_instances()


    class Block(KaitaiStruct):
        def __init__(self, index, _io, _parent=None, _root=None):
            super(AshaDatFat16.Block, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.index = index
            self._read()

        def _read(self):
            pass


        def _fetch_instances(self):
            pass
            _ = self.slots
            if hasattr(self, '_m_slots'):
                pass
                for i in range(len(self._m_slots)):
                    pass
                    self._m_slots[i]._fetch_instances()


            _ = self.spare
            if hasattr(self, '_m_spare'):
                pass
                self._m_spare._fetch_instances()


        @property
        def offset(self):
            if hasattr(self, '_m_offset'):
                return self._m_offset

            self._m_offset = self.index * 65536
            return getattr(self, '_m_offset', None)

        @property
        def slots(self):
            if hasattr(self, '_m_slots'):
                return self._m_slots

            _pos = self._io.pos()
            self._io.seek(self.offset + 63488)
            self._m_slots = []
            for i in range(124):
                self._m_slots.append(AshaDatFat16.Slot(i, self._io, self, self._root))

            self._io.seek(_pos)
            return getattr(self, '_m_slots', None)

        @property
        def spare(self):
            if hasattr(self, '_m_spare'):
                return self._m_spare

            _pos = self._io.pos()
            self._io.seek(self.offset + 65472)
            self._raw__m_spare = self._io.read_bytes(64)
            _io__raw__m_spare = KaitaiStream(BytesIO(self._raw__m_spare))
            self._m_spare = AshaDatFat16.Spare(_io__raw__m_spare, self, self._root)
            self._io.seek(_pos)
            return getattr(self, '_m_spare', None)


    class BootSector(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(AshaDatFat16.BootSector, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            pass


        def _fetch_instances(self):
            pass
            _ = self.bpb_num_sec16
            if hasattr(self, '_m_bpb_num_sec16'):
                pass

            _ = self.bpb_num_sec32
            if hasattr(self, '_m_bpb_num_sec32'):
                pass

            _ = self.bytes_per_sector
            if hasattr(self, '_m_bytes_per_sector'):
                pass

            _ = self.signature
            if hasattr(self, '_m_signature'):
                pass


        @property
        def bpb_num_sec16(self):
            if hasattr(self, '_m_bpb_num_sec16'):
                return self._m_bpb_num_sec16

            _pos = self._io.pos()
            self._io.seek(19)
            self._m_bpb_num_sec16 = self._io.read_u2le()
            self._io.seek(_pos)
            return getattr(self, '_m_bpb_num_sec16', None)

        @property
        def bpb_num_sec32(self):
            if hasattr(self, '_m_bpb_num_sec32'):
                return self._m_bpb_num_sec32

            _pos = self._io.pos()
            self._io.seek(32)
            self._m_bpb_num_sec32 = self._io.read_u4le()
            self._io.seek(_pos)
            return getattr(self, '_m_bpb_num_sec32', None)

        @property
        def bytes_per_sector(self):
            if hasattr(self, '_m_bytes_per_sector'):
                return self._m_bytes_per_sector

            _pos = self._io.pos()
            self._io.seek(11)
            self._m_bytes_per_sector = self._io.read_u2le()
            self._io.seek(_pos)
            return getattr(self, '_m_bytes_per_sector', None)

        @property
        def num_sectors(self):
            if hasattr(self, '_m_num_sectors'):
                return self._m_num_sectors

            self._m_num_sectors = (self.bpb_num_sec32 if self.bpb_num_sec16 == 0 else self.bpb_num_sec16)
            return getattr(self, '_m_num_sectors', None)

        @property
        def signature(self):
            if hasattr(self, '_m_signature'):
                return self._m_signature

            _pos = self._io.pos()
            self._io.seek(510)
            self._m_signature = self._io.read_u2le()
            self._io.seek(_pos)
            return getattr(self, '_m_signature', None)


    class Slot(KaitaiStruct):
        def __init__(self, index, _io, _parent=None, _root=None):
            super(AshaDatFat16.Slot, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.index = index
            self._read()

        def _read(self):
            self.sector = self._io.read_u4le()
            self.flags = self._io.read_bytes(12)


        def _fetch_instances(self):
            pass
            _ = self.boot
            if hasattr(self, '_m_boot'):
                pass
                self._m_boot._fetch_instances()


        @property
        def boot(self):
            if hasattr(self, '_m_boot'):
                return self._m_boot

            if self.sector == 0:
                pass
                _pos = self._io.pos()
                self._io.seek(self.offset)
                self._raw__m_boot = self._io.read_bytes(512)
                _io__raw__m_boot = KaitaiStream(BytesIO(self._raw__m_boot))
                self._m_boot = AshaDatFat16.BootSector(_io__raw__m_boot, self, self._root)
                self._io.seek(_pos)

            return getattr(self, '_m_boot', None)

        @property
        def mapped(self):
            if hasattr(self, '_m_mapped'):
                return self._m_mapped

            self._m_mapped = self.flags == b"\xFF\x00\xFF\xFF\xFF\xFF\xFF\xFF\xFF\xFF\xFF\xFF"
            return getattr(self, '_m_mapped', None)

        @property
        def offset(self):
            if hasattr(self, '_m_offset'):
                return self._m_offset

            self._m_offset = self._parent.offset + self.index * 512
            return getattr(self, '_m_offset', None)

        @property
        def unused(self):
            if hasattr(self, '_m_unused'):
                return self._m_unused

            self._m_unused = self.sector == 4294967295
            return getattr(self, '_m_unused', None)


    class Spare(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(AshaDatFat16.Spare, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            pass


        def _fetch_instances(self):
            pass
            _ = self.signature
            if hasattr(self, '_m_signature'):
                pass


        @property
        def signature(self):
            if hasattr(self, '_m_signature'):
                return self._m_signature

            _pos = self._io.pos()
            self._io.seek(48)
            self._m_signature = self._io.read_bytes(8)
            self._io.seek(_pos)
            return getattr(self, '_m_signature', None)


    @property
    def block_signature(self):
        if hasattr(self, '_m_block_signature'):
            return self._m_block_signature

        if  ((self._io.size() > 0) and (self._io.size() % 65536 == 0)) :
            pass
            _pos = self._io.pos()
            self._io.seek(65520)
            self._m_block_signature = self._io.read_bytes(8)
            self._io.seek(_pos)

        return getattr(self, '_m_block_signature', None)

    @property
    def blocks(self):
        if hasattr(self, '_m_blocks'):
            return self._m_blocks

        if self.ftl:
            pass
            _pos = self._io.pos()
            self._io.seek(0)
            self._m_blocks = []
            for i in range(self._io.size() // 65536):
                self._m_blocks.append(AshaDatFat16.Block(i, self._io, self, self._root))

            self._io.seek(_pos)

        return getattr(self, '_m_blocks', None)

    @property
    def boot(self):
        if hasattr(self, '_m_boot'):
            return self._m_boot

        if  (((not (self.ftl))) and (self._io.size() >= 512)) :
            pass
            _pos = self._io.pos()
            self._io.seek(0)
            self._raw__m_boot = self._io.read_bytes(512)
            _io__raw__m_boot = KaitaiStream(BytesIO(self._raw__m_boot))
            self._m_boot = AshaDatFat16.BootSector(_io__raw__m_boot, self, self._root)
            self._io.seek(_pos)

        return getattr(self, '_m_boot', None)

    @property
    def ftl(self):
        if hasattr(self, '_m_ftl'):
            return self._m_ftl

        self._m_ftl = self.block_signature == b"\xF0\xF0\x03\x00\x00\x00\xF0\xF0"
        return getattr(self, '_m_ftl', None)


