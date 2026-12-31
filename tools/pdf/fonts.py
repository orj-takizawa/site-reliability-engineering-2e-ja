"""組版に使うフォントを、公式の配布元から取得する。

どれも SIL Open Font License で公開されている。版と SHA-256 を固定しているので、
いつ、どの環境で取得しても同じ字形で組める。
"""

import hashlib
import io
import os
import sys
import urllib.error
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

GITHUB = "https://github.com"
HARANO_AJI = "https://raw.githubusercontent.com/trueroad/HaranoAjiFonts/20250811"

# 配布元の URL と、そこから取り出すファイルの SHA-256
SOURCES = {
    f"{HARANO_AJI}/HaranoAjiMincho-Regular.otf": {
        "HaranoAjiMincho-Regular.otf": "66ef3270e68690612e8bf982acfad0e8b40212ce64661cce2bb6d3a98ac84717",
    },
    f"{HARANO_AJI}/HaranoAjiGothic-Regular.otf": {
        "HaranoAjiGothic-Regular.otf": "fb846296a5af628d5eaa5ac28838723a099b421c9b4f0d871413d2ad41893518",
    },
    f"{HARANO_AJI}/HaranoAjiGothic-Bold.otf": {
        "HaranoAjiGothic-Bold.otf": "0daf46b82128d54d1cc32ab07c4ef512feb9504c076ad78bbd554ef1be735182",
    },
    f"{GITHUB}/alerque/libertinus/releases/download/v7.051/Libertinus-7.051.zip": {
        "LibertinusSerif-Regular.otf": "fcf06307a77367394fcb0ccb241e59eea70dba3d732be309647611224679c733",
        "LibertinusSerif-Italic.otf": "9a393d63d6e05f620d3dc0190dfd35a8ede58c0808cf0fc9de7fcb9c723e4c24",
        "LibertinusSerif-Bold.otf": "0264914210ed51b3231ebc92ce529e9f2e166ba9eebf0cd4a579558690a27b64",
        "LibertinusSerif-BoldItalic.otf": "47a665259f09f554f5d133d7718cdad43ff462c6a6b2328f38023465e62d57ce",
        "LibertinusSans-Regular.otf": "8f897bcf5b209f7c4b2a18a688dab10b723961b87690cbf54c927d7a68e0c442",
        "LibertinusSans-Bold.otf": "51bdd322b60ceabd9e137225273b2eb493acd7ca9abd2b2395c4a5dd67c39cc9",
        "LibertinusMath-Regular.otf": "ded714b0d3808af527438ed7a85f16933133f66a12104c4a83db4cc248888011",
    },
    f"{GITHUB}/yuru7/BIZTER/releases/download/v0.0.2/BIZTER_v0.0.2.zip": {
        "BIZTER-Bold.ttf": "4c22628d7de01f514e4a6c26114294a4c7fdd785337b675775a42e53b3571394",
    },
    f"{GITHUB}/yuru7/PlemolJP/releases/download/v3.0.0/PlemolJP_HS_v3.0.0.zip": {
        "PlemolJPConsoleHS-Regular.ttf": "de583b2a81e5bf991ae54523dc11ef7588d4d0fe9b9de5a67d1dfeb56dfa0f43",
        "PlemolJPConsoleHS-Bold.ttf": "11af5bc2a756fca43db9268ce3b7ba537e811c08d5a71084956c635d23dd40b8",
        "PlemolJPConsoleHS-Italic.ttf": "3c76dac3bae9225b0bfb95c4bd542703a958c3f23ecbe8f38c3dc49e896dfb9e",
        "PlemolJPConsoleHS-BoldItalic.ttf": "d41d803713955ef0751eca64593b77b30bfe3217dcbfd300cef7e5c9ac94c4b4",
    },
}


class RemoteFile(io.RawIOBase):
    """HTTP の部分取得で読むファイル。

    PlemolJP の zip は 200MB を超えるので、丸ごと落とさずに必要なところだけを読む。
    """

    def __init__(self, url: str) -> None:
        self.url = url
        self.position = 0
        with self.request("bytes=0-0") as response:
            self.size = int(response.headers["Content-Range"].rpartition("/")[2])

    def request(self, byte_range: str):
        request = urllib.request.Request(self.url, headers={"Range": byte_range})
        response = urllib.request.urlopen(request, timeout=60)
        if response.status != 206:
            response.close()
            raise OSError("配布元が部分取得に対応していません")
        return response

    def readable(self) -> bool:
        return True

    def seekable(self) -> bool:
        return True

    def tell(self) -> int:
        return self.position

    def seek(self, offset: int, whence: int = io.SEEK_SET) -> int:
        base = {io.SEEK_SET: 0, io.SEEK_CUR: self.position, io.SEEK_END: self.size}[whence]
        self.position = base + offset
        return self.position

    def readinto(self, buffer) -> int:
        end = min(self.position + len(buffer), self.size)
        if self.position >= end:
            return 0
        with self.request(f"bytes={self.position}-{end - 1}") as response:
            data = response.read()
        buffer[: len(data)] = data
        self.position += len(data)
        return len(data)


def save(data: bytes, digest: str, target: Path) -> None:
    """中身を確かめてから保存する。途中で止まっても、壊れたファイルは残らない。"""
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"{target.name} の SHA-256 が一致しません")
    temporary = target.with_name(f".{target.name}.{os.getpid()}")
    temporary.write_bytes(data)
    temporary.replace(target)
    print(f"  {target.name}", file=sys.stderr)


def fetch(url: str, files: dict[str, str], directory: Path) -> None:
    files = {name: digest for name, digest in files.items() if not (directory / name).is_file()}
    if not files:
        return
    if not url.endswith(".zip"):
        (name, digest), = files.items()
        with urllib.request.urlopen(url, timeout=60) as response:
            save(response.read(), digest, directory / name)
        return
    with zipfile.ZipFile(io.BufferedReader(RemoteFile(url), 1 << 20)) as archive:
        members = {Path(name).name: name for name in archive.namelist()}
        for name, digest in files.items():
            save(archive.read(members[name]), digest, directory / name)


def ensure(directory: Path) -> None:
    """directory に足りないフォントがあれば取得する。"""
    names = [name for files in SOURCES.values() for name in files]
    if all((directory / name).is_file() for name in names):
        return
    print(f"フォントを {directory} に取得します", file=sys.stderr)
    directory.mkdir(parents=True, exist_ok=True)
    failed = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs = {url: pool.submit(fetch, url, files, directory) for url, files in SOURCES.items()}
        for url, job in jobs.items():
            try:
                job.result()
            except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
                failed.append(f"  {url}\n    {error}")
    if failed:
        sys.exit("\n".join([
            "取得できなかったフォントがあります。もう一度実行すると、残りだけを取得します", *failed,
        ]))
