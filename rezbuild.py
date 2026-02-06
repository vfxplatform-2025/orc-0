# rezbuild.py
# -*- coding: utf-8 -*-
import os
import sys
import shutil
import subprocess
import importlib.util

def run_cmd(cmd, cwd=None, env=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd, check=True, env=env)

def clean_build_dir(path):
    if os.path.isdir(path):
        print(f"🧹 Cleaning build dir (preserve *.rxt): {path}")
        for f in os.listdir(path):
            if f.endswith(".rxt"):
                continue
            p = os.path.join(path, f)
            if os.path.isdir(p):
                shutil.rmtree(p)
            else:
                os.remove(p)
    else:
        os.makedirs(path, exist_ok=True)

def clean_install_dir(path):
    if os.path.isdir(path):
        print(f"🧹 Removing install dir: {path}")
        shutil.rmtree(path, ignore_errors=True)

def get_version():
    # package.py에서 버전 불러오기
    pkg_path = os.path.join(os.getcwd(), "package.py")
    spec = importlib.util.spec_from_file_location("pkg", pkg_path)
    pkg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pkg)
    return pkg.version

def copy_package_py(source_path, install_root):
    src = os.path.join(source_path, "package.py")
    dst = os.path.join(install_root, "package.py")
    print(f"📄 Copying package.py → {dst}")
    shutil.copy(src, dst)

def write_marker(build_path):
    m = os.path.join(build_path, "build.rxt")
    print(f"📝 Touching build marker: {m}")
    open(m, "a").close()

def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION") or get_version()
    src_dir = os.path.join(source_path, "source", f"orc-{version}")

    # install 시 패키지 스토어 경로 강제 override
    if "install" in targets:
        install_root = f"/core/Linux/APPZ/packages/orc/{version}"
        clean_install_dir(install_root)
    else:
        install_root = install_path

    # build dir 초기화
    clean_build_dir(build_path)
    os.makedirs(build_path, exist_ok=True)

    # Meson/Ninja 환경변수 설정 (OpenSSL 필요 없으므로 생략)
    env = os.environ.copy()
    # 필요 시 추가 설정 가능: env["PKG_CONFIG_PATH"] = ...

    # 1) Meson configure
    run_cmd(
        f"meson setup {build_path} {src_dir} "
        f"--prefix={install_root} "
        f"--libdir=lib "
        f"-Dbuildtype=release",
        cwd=None, env=env
    )

    # 2) Ninja build
    run_cmd(f"ninja -C {build_path}", cwd=None, env=env)

    # 3) Install & 후처리
    if "install" in targets:
        run_cmd(f"ninja -C {build_path} install", cwd=None, env=env)
        copy_package_py(source_path, install_root)

    # 4) build.rxt 마커
    write_marker(build_path)
    print(f"✅ orc {version} build & install completed: {install_root}")

if __name__ == "__main__":
    build(
        source_path  = os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path   = os.environ["REZ_BUILD_PATH"],
        install_path = os.environ["REZ_BUILD_INSTALL_PATH"],
        targets      = sys.argv[1:]
    )

