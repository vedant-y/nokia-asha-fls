meta:
  id: asha_dat_fat16
  title: Nokia Asha FAT16 volume
  endian: le
instances:
  blocks:
    pos: 0
    type: block(_index)
    repeat: expr
    repeat-expr: _io.size / 65536
    if: ftl
  block_signature:
    pos: 0xfff0
    size: 8
    if: _io.size > 0 and _io.size % 65536 == 0
  ftl:
    value: block_signature == [0xf0, 0xf0, 3, 0, 0, 0, 0xf0, 0xf0]
  boot:
    pos: 0
    size: 512
    type: boot_sector
    if: not ftl and _io.size >= 512
types:
  block:
    params:
      - id: index
        type: u4
    instances:
      offset:
        value: index * 65536
      slots:
        pos: offset + 0xf800
        type: slot(_index)
        repeat: expr
        repeat-expr: 124
      spare:
        pos: offset + 0xffc0
        size: 64
        type: spare
  slot:
    params:
      - id: index
        type: u1
    seq:
      - id: sector
        type: u4
      - id: flags
        size: 12
    instances:
      offset:
        value: _parent.offset + index * 512
      boot:
        pos: offset
        size: 512
        type: boot_sector
        if: sector == 0
      unused:
        value: sector == 0xffffffff
      mapped:
        value: flags == [0xff, 0, 0xff, 0xff, 0xff, 0xff, 0xff, 0xff, 0xff, 0xff, 0xff, 0xff]
  spare:
    instances:
      signature:
        pos: 0x30
        size: 8
  boot_sector:
    instances:
      bytes_per_sector:
        pos: 0x0b
        type: u2
      bpb_num_sec16:
        pos: 0x13
        type: u2
      bpb_num_sec32:
        pos: 0x20
        type: u4
      num_sectors:
        value: 'bpb_num_sec16 == 0 ? bpb_num_sec32 : bpb_num_sec16'
      signature:
        pos: 0x1fe
        type: u2
