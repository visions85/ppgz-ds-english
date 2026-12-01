#!/usr/bin/env python3
"""Apply the Powerpuff Girls Z (Nintendo DS) English translation patch.

    python3 apply_ppgz_patch.py <original rom .nds> <patch file> <output .nds>

Needs only Python 3 (standard library). The patch holds no game data of its own: it stores the bytes that
change inside the game's files *after* they are unpacked, so this script unpacks each file from your ROM,
applies the changes, packs it again and rebuilds the ROM's file table.
"""
import sys, struct, zlib, json, hashlib

MAGIC = b'PPGZEN1\0'

def crc16(data):
    crc = 0xFFFF
    for b in data:
        crc ^= b
        for _ in range(8): crc = (crc >> 1) ^ 0xA001 if crc & 1 else crc >> 1
    return crc

def file_table(rom):
    """-> (list of (start, end) per file id, {file id: name})"""
    fnt_off, _, fat_off, fat_size = struct.unpack_from('<4I', rom, 0x40)
    fat = [struct.unpack_from('<2I', rom, fat_off + 8 * i) for i in range(fat_size // 8)]
    names = {}
    def walk(dir_id, path):
        sub_off, first_id, _ = struct.unpack_from('<IHH', rom, fnt_off + 8 * (dir_id & 0xFFF))
        p = fnt_off + sub_off; fid = first_id
        while True:
            t = rom[p]; p += 1
            if t == 0: break
            n = t & 0x7F; name = rom[p:p + n].decode('ascii', 'replace'); p += n
            if t & 0x80:
                walk(struct.unpack_from('<H', rom, p)[0], path + name + '/'); p += 2
            else:
                names[fid] = path + name; fid += 1
    walk(0xF000, '')
    return fat, names

def unpack(f):
    if f[:2] == b'LZ' and f[6:8] == b'x\xda':
        d = zlib.decompress(f[6:])
        if len(d) != struct.unpack_from('<I', f, 2)[0]: raise ValueError('archive size mismatch')
        return d, True
    return f, False

def pack(d): return b'LZ' + struct.pack('<I', len(d)) + zlib.compress(d, 9)

def apply(rom, patch):
    try: raw = zlib.decompress(patch)
    except zlib.error: raw = b''
    if raw[:8] != MAGIC: raise SystemExit('Not a PPGZ-EN patch file.')
    jlen = struct.unpack_from('<I', raw, 8)[0]
    meta = json.loads(raw[12:12 + jlen]); blob = raw[12 + jlen:]
    if len(rom) != meta['source']['size'] or hashlib.sha1(rom).hexdigest() != meta['source']['sha1']:
        raise SystemExit('This is not the expected original ROM.\n  expected SHA-1 %s (%d bytes)\n  got      SHA-1 %s (%d bytes)'
                         % (meta['source']['sha1'], meta['source']['size'], hashlib.sha1(rom).hexdigest(), len(rom)))
    out = bytearray(rom)
    fat, names = file_table(rom)
    ids = {v: k for k, v in names.items()}
    files = {names[i]: bytes(rom[s:e]) for i, (s, e) in enumerate(fat)}
    # 1. changes below the file area (text in the executable, banner title)
    for off, boff, n in meta['head']: out[off:off + n] = blob[boff:boff + n]
    # 2. changes inside files, applied to their unpacked contents
    for name, f in meta['files'].items():
        data, packed = unpack(files[name])
        if packed != f['packed'] or len(data) != f['size']: raise SystemExit('Unexpected contents in ' + name)
        data = bytearray(data)
        for off, boff, n in f['runs']: data[off:off + n] = blob[boff:boff + n]
        if zlib.crc32(data) & 0xFFFFFFFF != f['crc']: raise SystemExit('Check failed after patching ' + name)
        files[name] = pack(bytes(data)) if packed else bytes(data)
    # 3. put every file back at its original offset, so the ROM header stays identical to the original's
    #    (loaders recognise the game by it). A file that does not fit pushes the following ones along.
    order = sorted(range(len(fat)), key=lambda i: fat[i][0])
    base = fat[order[0]][0]
    fat_off = struct.unpack_from('<I', rom, 0x48)[0]
    old_end = struct.unpack_from('<I', rom, 0x80)[0]
    out[base:] = b'\xff' * (len(rom) - base)
    pos = base
    for i in order:
        d = files[names[i]]
        start = max(fat[i][0], (pos + 0x1FF) & ~0x1FF)
        if start + len(d) > len(rom): raise SystemExit('Patched files do not fit in the ROM.')
        out[start:start + len(d)] = d
        struct.pack_into('<II', out, fat_off + 8 * i, start, start + len(d))
        pos = start + len(d)
    struct.pack_into('<I', out, 0x80, max(pos, old_end))
    bn = struct.unpack_from('<I', out, 0x68)[0]
    struct.pack_into('<H', out, bn + 2, crc16(out[bn + 0x20:bn + 0x840]))
    struct.pack_into('<H', out, 0x15E, crc16(out[:0x15E]))
    # 4. verify the result by content, independent of how this machine's zlib packs
    fat2, names2 = file_table(bytes(out))
    for i, (s, e) in enumerate(fat2):
        f = meta['files'].get(names2[i])
        if f and zlib.crc32(unpack(bytes(out[s:e]))[0]) & 0xFFFFFFFF != f['crc']: raise SystemExit('Verification failed for ' + names2[i])
    return bytes(out), meta

if __name__ == '__main__':
    if len(sys.argv) != 4: raise SystemExit(__doc__)
    rom = open(sys.argv[1], 'rb').read(); patch = open(sys.argv[2], 'rb').read()
    out, meta = apply(rom, patch)
    open(sys.argv[3], 'wb').write(out)
    sha = hashlib.sha1(out).hexdigest()
    print('%s %s applied: %d files changed, all verified.' % (meta['title'], meta['version'], len(meta['files'])))
    print('Output SHA-1: ' + sha)
    if sha != meta.get('reference_sha1'):
        print('(Differs from the reference build only in how this system compresses data; the contents were verified.)')
