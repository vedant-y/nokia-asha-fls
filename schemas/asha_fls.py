# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import KaitaiStruct, KaitaiStream, BytesIO
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class AshaFls(KaitaiStruct):

    class RecordType(IntEnum):
        trailer = 2
        payload = 12
        group_descriptor = 15
        component_directory = 16
    def __init__(self, _io, _parent=None, _root=None):
        super(AshaFls, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self
        self._read()

    def _read(self):
        self.header = AshaFls.Header(self._io, self, self._root)
        self.records = []
        i = 0
        while True:
            _ = AshaFls.Record(self._io, self, self._root)
            self.records.append(_)
            if _.type == AshaFls.RecordType.trailer:
                break
            i += 1


    def _fetch_instances(self):
        pass
        self.header._fetch_instances()
        for i in range(len(self.records)):
            pass
            self.records[i]._fetch_instances()


    class Header(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(AshaFls.Header, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.magic = self._io.read_bytes(4)
            if not self.magic == b"\x91\x64\x1D\xED":
                raise kaitaistruct.ValidationNotEqualError(b"\x91\x64\x1D\xED", self.magic, self._io, u"/types/header/seq/0")
            self.idk_04 = self._io.read_bytes(37)
            self.length = self._io.read_u1()
            if not self.length == 101:
                raise kaitaistruct.ValidationNotEqualError(101, self.length, self._io, u"/types/header/seq/2")
            self.idk_2a = self._io.read_bytes(4)
            self.len_records = self._io.read_u4be()
            if not self.len_records == self._io.size() - self.length:
                raise kaitaistruct.ValidationNotEqualError(self._io.size() - self.length, self.len_records, self._io, u"/types/header/seq/4")
            self.idk_32 = self._io.read_bytes(51)


        def _fetch_instances(self):
            pass


    class Record(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(AshaFls.Record, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.type = KaitaiStream.resolve_enum(AshaFls.RecordType, self._io.read_u4le())
            self.length = self._io.read_u4le()
            if not self.length >= 8:
                raise kaitaistruct.ValidationLessThanError(8, self.length, self._io, u"/types/record/seq/1")
            if not self.length <= (self._io.size() - self._io.pos()) + 8:
                raise kaitaistruct.ValidationGreaterThanError((self._io.size() - self._io.pos()) + 8, self.length, self._io, u"/types/record/seq/1")
            _on = self.type
            if _on == AshaFls.RecordType.payload:
                pass
                self.value = AshaFls.RecordPayload(self._io, self, self._root)
            elif _on == AshaFls.RecordType.trailer:
                pass
                self.value = AshaFls.RecordTrailer(self._io, self, self._root)
            else:
                pass
                self.value = AshaFls.RecordIdk(self._io, self, self._root)


        def _fetch_instances(self):
            pass
            _on = self.type
            if _on == AshaFls.RecordType.payload:
                pass
                self.value._fetch_instances()
            elif _on == AshaFls.RecordType.trailer:
                pass
                self.value._fetch_instances()
            else:
                pass
                self.value._fetch_instances()

        @property
        def payload(self):
            if hasattr(self, '_m_payload'):
                return self._m_payload

            if self.type == AshaFls.RecordType.payload:
                pass
                self._m_payload = self.value

            return getattr(self, '_m_payload', None)

        @property
        def trailer(self):
            if hasattr(self, '_m_trailer'):
                return self._m_trailer

            if self.type == AshaFls.RecordType.trailer:
                pass
                self._m_trailer = self.value

            return getattr(self, '_m_trailer', None)


    class RecordIdk(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(AshaFls.RecordIdk, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.stream = self._io.read_bytes(self._parent.length - 8)


        def _fetch_instances(self):
            pass


    class RecordPayload(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(AshaFls.RecordPayload, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.gid = self._io.read_u4le()
            self.uid = self._io.read_u4le()
            self.idk_08 = self._io.read_bytes(8)
            self.checksum = self._io.read_u4le()
            self.len_stream = self._io.read_u4le()
            if not self.len_stream == self._parent.length - 40:
                raise kaitaistruct.ValidationNotEqualError(self._parent.length - 40, self.len_stream, self._io, u"/types/record_payload/seq/4")
            self.idk_18 = self._io.read_u4le()
            self.ofs_stream = self._io.read_u4le()
            if not self.ofs_stream == self._io.pos() - self._root.header.length:
                raise kaitaistruct.ValidationNotEqualError(self._io.pos() - self._root.header.length, self.ofs_stream, self._io, u"/types/record_payload/seq/6")
            self.stream = self._io.read_bytes(self.len_stream)


        def _fetch_instances(self):
            pass


    class RecordTrailer(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(AshaFls.RecordTrailer, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.idk_00 = self._io.read_u4le()
            _ = self.idk_00
            if not  ((self._parent.length == 12) and (self._io.is_eof())) :
                raise kaitaistruct.ValidationExprError(self.idk_00, self._io, u"/types/record_trailer/seq/0")


        def _fetch_instances(self):
            pass



