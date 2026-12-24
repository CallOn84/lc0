<a id="readme-top"></a>

<!-- PROJECT SHIELDS -->
[![Contributors][contributors-shield]][contributors-url]
[![Forks][forks-shield]][forks-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]

<!-- PROJECT HEADER -->
<br />
<div align="center">
  <h3 align="center">Lc0 Python Bindings</h3>

  <p align="center">
    Pre-built Python bindings of Lc0 for Windows and Linux.
    <br />
    <a href="https://github.com/CallOn84/lc0/issues/new?labels=bug">Report Bug</a>
    &middot;
    <a href="https://github.com/CallOn84/lc0/issues/new?labels=enhancement">Request Feature</a>
  </p>
</div>

<!-- TABLE OF CONTENTS -->
<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#built-with">Built With</a></li>
      </ul>
    </li>
    <li>
      <a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#pre-built-binaries">Pre-built Binaries</a></li>
        <li><a href="#prerequisites">Prerequisites</a></li>
        <li><a href="#windows">Windows</a></li>
        <li><a href="#linux">Linux</a></li>
        <li><a href="#build-from-source">Build from Source</a></li>
      </ul>
    </li>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
  </ol>
</details>

<!-- ABOUT THE PROJECT -->
## About The Project

Lc0 is a UCI-compliant chess engine designed to play chess via neural network, specifically those of the [LeelaChessZero project](https://lczero.org).

This fork produces the Python bindings needed for [trainingdata-tool](https://github.com/CallOn84/trainingdata-tool) from the `lczero` module of the source. For the engine itself, see the [official Lc0 repository](https://github.com/LeelaChessZero/lc0).

### Built With

- [Lc0](https://github.com/LeelaChessZero/lc0), built with Meson and Ninja
- [CUDA](https://developer.nvidia.com/cuda-zone) 12.9 and 13.0
- GitHub Actions for the [release builds](.github/workflows/lc0-bindings.yml)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- GETTING STARTED -->
## Getting Started

### Pre-built Binaries

The bindings are published as Python wheels on [Releases](https://github.com/CallOn84/lc0/releases). `pip` picks the wheel for your system and Python version. In the commands below, `<tag>` is the Lc0 version, such as `v0.32.1`.

A [workflow](.github/workflows/lc0-bindings.yml) checks for a new Lc0 version every Monday and releases it if the build passes.

### Prerequisites

- Python 3.10+
- An NVIDIA GPU and driver
- A CPU with AVX2
- The CUDA 12 or 13 toolkit
- glibc 2.39 or newer for Ubuntu 24.04+

### Windows

```powershell
python -m pip install lczero-bindings --no-index --find-links https://github.com/CallOn84/lc0/releases/expanded_assets/lc0-bindings-<tag>
```

The bindings find your CUDA install through `PATH`, which the CUDA installer sets up. If you have both 12 and 13, they use 12.

### Linux

On Ubuntu, install `python3-venv` first. Then:

```sh
python3 -m venv ~/lc0env && source ~/lc0env/bin/activate
pip install lczero-bindings --no-index --find-links https://github.com/CallOn84/lc0/releases/expanded_assets/lc0-bindings-<tag>
export LD_LIBRARY_PATH=/usr/local/cuda/lib64
```

On WSL2, set `LD_LIBRARY_PATH=/usr/local/cuda/lib64:/usr/lib/wsl/lib`.

If both CUDA 12 and 13 are on `LD_LIBRARY_PATH`, the bindings use 12.

### Build from Source

You need Python 3.10.0+, Meson, Ninja, a C++20 compiler and CUDA.

```sh
git clone -b v0.32.1 --recurse-submodules https://github.com/LeelaChessZero/lc0.git
cd lc0
meson setup build -Dpython_bindings=true
meson compile -C build
```

On Windows, add `--vsenv` to `meson setup`.

The build puts the module in the cloned `lc0` folder, at `build/backends*.so` (`build/backends*.pyd` on Windows). Copy it into a new folder named `lczero/`, then add [`__init__.py`](lczero/__init__.py) from this fork to the same folder.

See [Lc0's build instructions](https://github.com/LeelaChessZero/lc0#building-and-running-lc0) for each system.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- USAGE -->
## Usage

Check that the module loads. The list should include `cuda-fp16`:

```sh
python -c "from lczero import backends; print(backends.Backend.available_backends())"
```

Everything Lc0 uses to evaluate positions is in `lczero.backends`. See this [example session](https://github.com/LeelaChessZero/lc0/pull/1261#issuecomment-622951248).

To annotate games with an Lc0 net, use [trainingdata-tool](https://github.com/CallOn84/trainingdata-tool). Install the bindings with the same Python, or environment, that runs it.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- CONTRIBUTING -->
## Contributing

See the [open issues](https://github.com/CallOn84/lc0/issues) for a full list of proposed features (and known issues). For problems with Lc0 itself, use the [official Lc0 repository](https://github.com/LeelaChessZero/lc0/issues).

Contributions are welcome. If you have a suggestion, fork the repo and create a pull request. You can also open an issue with the tag "enhancement".

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a pull request

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- LICENSE -->
## License

Distributed under the GNU General Public License v3.0 or later, with Lc0's [additional permission](https://github.com/LeelaChessZero/lc0#license) to link NVIDIA's CUDA libraries. See `LICENSE` for the full text.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- CONTACT -->
## Contact

You can contact me through the [Leela Chess Zero Discord server](https://discord.gg/ZHsVqXQNtB). My Discord profile is **callon84**.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- ACKNOWLEDGMENTS -->
## Acknowledgments

- [Leela Chess Zero](https://github.com/LeelaChessZero/lc0), for the engine, the bindings and the README this one is based on
- [trainingdata-tool](https://github.com/CallOn84/trainingdata-tool), the tool these builds were made for
- [zlib](https://github.com/madler/zlib), kept in this repo for the Windows build
- [Best-README-Template](https://github.com/othneildrew/Best-README-Template), the layout of this README

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- MARKDOWN LINKS & IMAGES -->
[contributors-shield]: https://img.shields.io/github/contributors/CallOn84/lc0.svg?style=for-the-badge
[contributors-url]: https://github.com/CallOn84/lc0/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/CallOn84/lc0.svg?style=for-the-badge
[forks-url]: https://github.com/CallOn84/lc0/network/members
[stars-shield]: https://img.shields.io/github/stars/CallOn84/lc0.svg?style=for-the-badge
[stars-url]: https://github.com/CallOn84/lc0/stargazers
[issues-shield]: https://img.shields.io/github/issues/CallOn84/lc0.svg?style=for-the-badge
[issues-url]: https://github.com/CallOn84/lc0/issues
