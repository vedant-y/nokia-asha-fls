meta:
  id: asha_fls
  title: Nokia Asha flash file container
  file-extension: fls
  endian: le
seq:
  - id: header
    type: header
  - id: records
    type: record
    repeat: until
    repeat-until: _.type == record_type::trailer
types:
  header:
    seq:
      - id: magic
        contents: [0x91, 0x64, 0x1d, 0xed]
      - id: idk_04
        size: 37
      - id: length
        type: u1
        valid: 101
      - id: idk_2a
        size: 4
      - id: len_records
        type: u4be
        valid: _io.size - length
      - id: idk_32
        size: 51
  record:
    seq:
      - id: type
        type: u4
        enum: record_type
      - id: length
        type: u4
        valid:
          min: 8
          max: _io.size - _io.pos + 8
      - id: value
        type:
          switch-on: type
          cases:
            'record_type::payload': record_payload
            'record_type::trailer': record_trailer
            _: record_idk
    instances:
      payload:
        value: value.as<record_payload>
        if: type == record_type::payload
      trailer:
        value: value.as<record_trailer>
        if: type == record_type::trailer
  record_payload:
    seq:
      - id: gid
        type: u4
      - id: uid
        type: u4
      - id: idk_08
        size: 8
      - id: checksum
        type: u4
      - id: len_stream
        type: u4
        valid: _parent.length - 40
      - id: idk_18
        type: u4
      - id: ofs_stream
        type: u4
        valid: _io.pos - _root.header.length
      - id: stream
        size: len_stream
  record_trailer:
    seq:
      - id: idk_00
        type: u4
        valid:
          expr: _parent.length == 12 and _io.eof
  record_idk:
    seq:
      - id: stream
        size: _parent.length - 8
enums:
  record_type:
    0x02: trailer
    0x0c: payload
    0x0f: group_descriptor
    0x10: component_directory
