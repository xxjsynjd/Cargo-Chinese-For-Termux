# Cargo 中文版 · Cargo-Chinese-For-Termux

把 Rust 的包管理器 **Cargo 0.101.0（版本号 1.100.0）** 的用户可见文案汉化成中文，并交叉编译成 **Android / Termux（aarch64）** 可直接替换的预编译二进制。

配合 Termux 自带的 `rustc 1.100.1` 使用，无需重新安装 Rust 工具链。

## 安装（手机 Termux）

```bash
# 1. 下载预编译二进制
pkg install -y wget
wget https://github.com/xxjsynjd/Cargo-Chinese-For-Termux/raw/main/prebuilt/cargo-zh-1.100.0-aarch64-android.gz

# 2. 解压
gunzip -f cargo-zh-1.100.0-aarch64-android.gz

# 3. 备份原来的 cargo（务必先备份）
cp "$PREFIX/bin/cargo" "$HOME/cargo-en-backup"

# 4. 覆盖安装
chmod 700 cargo-zh-1.100.0-aarch64-android
cp cargo-zh-1.100.0-aarch64-android "$PREFIX/bin/cargo"

# 5. 验证
cargo --version --verbose
cargo --help
```

想退回英文原版：

```bash
cp "$HOME/cargo-en-backup" "$PREFIX/bin/cargo"
```

## 汉化范围

| 模块 | 状态 |
|---|---|
| `cargo --help` 根帮助（用法 / 选项 / 命令列表 / 结尾提示） | 全中文 |
| 各子命令帮助标题与 `about`（`cargo build --help` 首行、命令简介） | 全中文 |
| 共享参数帮助（`--release`、`--target`、`--features`、`--manifest-path`、`--jobs`、`--message-format`、`--timings` 等） | 全中文 |
| 帮助小节标题（包选择 / 目标选择 / 特性选择 / 编译选项 / 清单选项） | 全中文 |
| clap 渲染层（`Usage:`→`用法：`、`Options:`→`选项：`、`Commands:`→`命令：`、`Print help`→`打印帮助`、`[OPTIONS]`→`[选项]`、`possible values`→`可选值`、错误模板） | 全中文 |
| 进度状态行（`Compiling`→`编译`、`Finished`→`已完成`、`Downloading`→`下载`、`Fresh`→`已是最新`、`Running`→`运行` 等 48 种标签） | 全中文 |
| 构建完成摘要（`` `dev` 配置 [未优化]，目标用时 0.85s``） | 全中文 |
| `cargo version --verbose` 标签（发行版 / 提交哈希 / 主机 / libgit2 / libcurl） | 全中文 |
| 输出前缀（`warning:`→`警告：`、`note:`→`提示：`、`error:`→`错误：`，含中文冒号） | 全中文 |
| `cargo new` / `cargo init` 告警与提示（非 ASCII 包名、项目类型、Cargo.toml 文档链接） | 全中文 |
| CLI 层其它文案（≥8 字符字面量，459 条） | 全中文 |
| 库层深层报错（`src/ops`、`src/sources` 内 `anyhow!`/`bail!` 长句） | 仍为英文 |

> rustc 自身的编译错误、`warning:` 前缀由 rustc 输出，不在本仓库范围内。

## 构建方式

云端 Linux 交叉编译到 `aarch64-linux-android`，静态链接 OpenSSL / libcurl / libgit2，只依赖 bionic libc：

```bash
NDK=$HOME/android-ndk-r27d
TOOL=$NDK/toolchains/llvm/prebuilt/linux-x86_64/bin
export CC_aarch64_linux_android=$TOOL/aarch64-linux-android24-clang
export CXX_aarch64_linux_android=$TOOL/aarch64-linux-android24-clang++
export AR_aarch64_linux_android=$TOOL/llvm-ar
export CARGO_TARGET_AARCH64_LINUX_ANDROID_LINKER=$TOOL/aarch64-linux-android24-clang

cargo build --release --target aarch64-linux-android --features all-static
```

## 汉化实现

- `l10n/`：注入脚本。`apply.py` 用带注释/字符字面量识别的 tokenizer 扫描字符串，按序号改写；`status.py` 处理进度标签；其余为参数、模板、clap 的定点补丁。
- `patch/clap_builder-4.6.0-zh.patch`：对 clap 渲染层的汉化补丁，通过 `[patch.crates-io]` 本地接入，这样所有子命令的帮助标题、用法行和用法错误都会跟着变中文。

## 说明

- 源码基线：crates.io `cargo 0.101.0`（`cargo --version` 显示 `1.100.0`），构建于 Termux `rustc 1.100.1`。
- 二进制约 45MB（gzip 后 16MB），落盘后 `chmod 700`。
- 仅适用于 aarch64 Android / Termux；x86_64 设备请自行按上面命令编译。
