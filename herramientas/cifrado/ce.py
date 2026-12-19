"""Cifrado de cartilla.enc y firma de php.pak / sitio.pak (Concursos del Estado).

Formato tomado de acceso/actualizar.php del servidor (el que lo descifra cada 5 min):

cartilla.enc = b"CE1" + iv(16) + mac(32) + ct
    ct  = AES-256-CBC(PKCS7) de gzip(cartilla.html), con iv
    ek  = sha256("enc" + CE_UPD_KEY)          (llave de cifrado, 32 bytes)
    mk  = sha256("mac" + CE_UPD_KEY)          (llave de firma)
    mac = HMAC-SHA256(mk, iv + ct)

php.pak   = b"CP1" + HMAC-SHA256(sha256("php"  + KEY), zip) + zip
sitio.pak = b"CS1" + HMAC-SHA256(sha256("site" + KEY), zip) + zip

La clave NO va en este repositorio: se lee de la variable de entorno CE_UPD_KEY.
"""
import gzip, hashlib, hmac, io, os, zipfile
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def _key():
    k = os.environ.get('CE_UPD_KEY', '').strip()
    if not k:
        raise SystemExit('Falta la variable de entorno CE_UPD_KEY')
    return k.encode()


def _h(prefix, key=None):
    return hashlib.sha256(prefix + (key or _key())).digest()


def dec_cartilla(raw: bytes) -> bytes:
    if raw[:3] != b'CE1':
        raise ValueError('formato inesperado')
    iv, mac, ct = raw[3:19], raw[19:51], raw[51:]
    if not hmac.compare_digest(hmac.new(_h(b'mac'), iv + ct, hashlib.sha256).digest(), mac):
        raise ValueError('firma invalida (clave equivocada o archivo dañado)')
    d = Cipher(algorithms.AES(_h(b'enc')), modes.CBC(iv)).decryptor()
    padded = d.update(ct) + d.finalize()
    u = padding.PKCS7(128).unpadder()
    return gzip.decompress(u.update(padded) + u.finalize())


def enc_cartilla(html: bytes, iv: bytes = None) -> bytes:
    iv = iv or os.urandom(16)
    p = padding.PKCS7(128).padder()
    data = p.update(gzip.compress(html, 9, mtime=0)) + p.finalize()
    e = Cipher(algorithms.AES(_h(b'enc')), modes.CBC(iv)).encryptor()
    ct = e.update(data) + e.finalize()
    mac = hmac.new(_h(b'mac'), iv + ct, hashlib.sha256).digest()
    return b'CE1' + iv + mac + ct


_PAK = {b'php': b'CP1', b'site': b'CS1'}


def verify_pak(raw: bytes, tag: bytes) -> bool:
    if raw[:3] != _PAK[tag]:
        return False
    return hmac.compare_digest(hmac.new(_h(tag), raw[35:], hashlib.sha256).digest(), raw[3:35])


def sign_pak(magic: bytes, tag: bytes, zipbytes: bytes) -> bytes:
    if magic != _PAK[tag]:
        raise ValueError('magic y tag no coinciden')
    return magic + hmac.new(_h(tag), zipbytes, hashlib.sha256).digest() + zipbytes


def rw(pak_path, tag, changes=None, adds=None):
    """Edita un .pak: changes={archivo: [(viejo, nuevo), ...]}, adds={archivo: bytes}."""
    raw = open(pak_path, 'rb').read()
    if not verify_pak(raw, tag):
        raise ValueError('firma del paquete invalida')
    zin = zipfile.ZipFile(io.BytesIO(raw[35:]))
    out = io.BytesIO()
    changes, adds = changes or {}, dict(adds or {})
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as zo:
        for info in zin.infolist():
            data = zin.read(info)
            if info.filename in adds:
                data = adds.pop(info.filename)
            for old, new in changes.get(info.filename, []):
                o, n = (old.encode(), new.encode()) if isinstance(old, str) else (old, new)
                if data.count(o) != 1:
                    raise ValueError(f'{info.filename}: el texto a reemplazar aparece {data.count(o)} veces')
                data = data.replace(o, n)
            zo.writestr(info, data)
        for name, data in adds.items():
            zo.writestr(name, data)
    open(pak_path, 'wb').write(sign_pak(raw[:3], tag, out.getvalue()))
