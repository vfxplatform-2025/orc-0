# package.py
# -*- coding: utf-8 -*-
name        = "orc"
version     = "0.4.34"

authors     = ["The Orc Developers"]
description = "Optimized run-time code generation library (ORC)"

build_requires = [
    "gcc-11.5.0",     # C 컴파일러
    "meson-1.3.0",    # Meson build system
    "ninja-1.11.1",   # Ninja backend
]

requires = [
    # 런타임 의존 없음
]

build_command = "python {root}/rezbuild.py install"

def commands():
    # 빌드/런타임 시 bin/lib 경로가 올라가도록
    env.PATH.prepend("{root}/bin")
    env.LD_LIBRARY_PATH.prepend("{root}/lib")
    env.PKG_CONFIG_PATH.prepend("{root}/lib/pkgconfig")
    env.CMAKE_PREFIX_PATH.append("{root}")

