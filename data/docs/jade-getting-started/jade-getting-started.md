Learn how to install the JADE software and have a first look at JADE events:

1. ["How do I start with the JADE software?"](#start)
2. ["Building the JADE software on Linux"](#linux)
3. ["Building the JADE software on macOS (Apple Silicon)"](#macos)
4. ["Optional: using a container"](#container)
5. ["Testing the installed software"](#test)
6. ["Getting the data"](#data)
7. ["Analysing JADE data: the examples"](#examples)
8. ["Finding the right tapes"](#catalogue)

## <a name="start">"How do I start with the JADE software?"</a>

The JADE software is maintained in the GitHub repository
[https://github.com/andriish/JADE](https://github.com/andriish/JADE). It is built with CMake and
runs natively on the host system; a container is not needed. Get the sources with

```
git clone https://github.com/andriish/JADE
cd JADE
```

The software needs a C++11 and a Fortran compiler, `cmake` (3.10 or higher), ROOT 6, HepMC3, CERNLIB (2022 or newer, see [arXiv:2303.07506](https://arxiv.org/abs/2303.07506)),
LAPACK/BLAS, X11 (XQuartz on macOS), Motif for the event display, `make`, `git` and a bash-compatible shell.
Pythia8 is only needed for the tests.

The software runs on these platforms:

| Platform | Build | Status |
|---|---|---|
| Linux x86_64 (CentOS Stream 9 and 10, Fedora 45) | 32-bit (`--bits=32`) and 64-bit (`--bits=64`) | tested in CI; 32-bit is the best tested configuration |
| Linux aarch64 (Fedora 45) | 64-bit | tested in CI |
| macOS on Apple Silicon (arm64), Homebrew GNU compilers | 64-bit | CI workflow on macOS 27 (started by hand) |

Both the 32-bit and the 64-bit builds pass all the tests. 32-bit builds are only possible on x86 hosts.
The Intel oneAPI and the NVIDIA HPC SDK compilers on Linux x86_64 were tested by hand.

If installing the dependencies is not convenient, the official containers (see [below](#container)) provide a
ready environment. They are a recommendation for a quick start, not a requirement.

## <a name="linux">"Building the JADE software on Linux"</a>

1. Install the dependencies. On CentOS Stream 9 and 10 they are in the default, CRB and EPEL repositories, and
   CERNLIB is in the COPR repository `averbyts/JADE`:
   ```
   yum -y install epel-release dnf-plugins-core
   dnf config-manager --set-enabled crb
   yum -y install gcc gcc-c++ gcc-gfortran make git which cmake HepMC3* lapack-devel blas-devel gengetopt
   yum -y install libX11-devel libXmu-devel libXt-devel libXext-devel motif-devel
   yum -y install root-*6* --exclude=*doc* --exclude=*debug* --skip-broken
   dnf -y copr enable averbyts/JADE
   yum -y install cernlib*
   yum -y install pythia8-devel pythia8 pythia8-data     # for the tests
   ```
   The full list of packages is in the
   [README of the repository](https://github.com/andriish/JADE/blob/master/README.md#installing-the-dependencies)
   and in the Dockerfiles of the official images. On Fedora the same packages are used.
   The COPR packages are built from the recipes of [HEPrpms](https://github.com/andriish/HEPrpms), described in T. Hahn and A. Verbytskyi, "Deployment of High Energy Physics software with a standard method", [arXiv:2210.17261](https://arxiv.org/abs/2210.17261).
2. Build and install the software from the repository directory:
   ```
   sh jadeinstall.sh --bits=64
   ```
   Use `--bits=32` for a 32-bit build on x86_64 (it needs the `.i686` packages of the dependencies).
   The software is installed to `installed<toolchain><bits>`, e.g. `installedGNU64`; another location can be chosen with
   `--prefix=/full/path`. Other compilers are selected with `--toolchain` (e.g. `--toolchain=Intel`).
   `jadeinstall.sh` only passes these options to the top-level CMake project, which can also be used directly:
   ```
   cmake -S . -B buildGNU64 -DJADE_TOOLCHAIN=GNU -DJADE_BITS=64
   cmake --build buildGNU64 --parallel
   cmake --install buildGNU64
   ```

## <a name="macos">"Building the JADE software on macOS (Apple Silicon)"</a>

The software builds natively on Apple Silicon (arm64) Macs as a 64-bit build with the GNU compilers from Homebrew.

1. Install Xcode (or its command line tools) and [Homebrew](https://brew.sh).
2. Install the dependencies. CERNLIB and HepMC3 come from the Homebrew recipes in the JADE repository
   (`.github/homebrew/`); the script below installs them from prebuilt bottles when available, otherwise it builds them from source:
   ```
   brew install coreutils gcc cmake gengetopt root openmotif libx11
   brew install --cask xquartz
   brew install pythia                   # for the tests
   bash .github/homebrew/install.sh      # cernlib and hepmc3, run in the root of the repository
   ```
   ROOT can also be installed from [https://root.cern/install/](https://root.cern/install/).
3. Build and install the software. On macOS the toolchain has to name the version of the Homebrew `gcc`, e.g. for `gcc-16`:
   ```
   sh jadeinstall.sh --toolchain=GNU-16
   ```
   The software is installed to `installedGNU-1664`.

## <a name="container">"Optional: using a container"</a>

The official containers contain all the dependencies (CERNLIB, ROOT, HepMC3, Pythia8, LAPACK, X11/Motif and the test tools),
so nothing has to be installed on the host except Docker, Podman or Apptainer. The list of available images can be found
[here](https://github.com/andriish?tab=packages&repo_name=JADE).

| Image | Platform | Build |
|---|---|---|
| `ghcr.io/andriish/fedora45x86_64i686_gnu` | x86_64 | 32-bit (`--bits=32`) |
| `ghcr.io/andriish/fedora45x86_64_gnu` | x86_64 | 64-bit (`--bits=64`) |
| `ghcr.io/andriish/fedora45aarch64_gnu` | aarch64 (e.g. Apple Silicon) | 64-bit (`--bits=64`) |

1. Start a container from the cloned repository and attach to it. The `-v` option mounts the repository to `/home` inside the container:
   ```
   docker run -dit --name jade_soft -v $(pwd):/home ghcr.io/andriish/fedora45x86_64i686_gnu
   docker attach jade_soft
   ```
   On Apple Silicon use the native image `ghcr.io/andriish/fedora45aarch64_gnu` (fast, 64-bit), or the `x86_64` image with
   `--platform linux/amd64` (emulated and slow, but allows 32-bit builds).
2. Inside the container build and install the software:
   ```
   cd /home
   sh jadeinstall.sh --bits=32
   ```
   Use `--bits=64` with the 64-bit images.
3. The container can be left with `exit`; to come back use `docker start jade_soft` followed by `docker attach jade_soft`.

## <a name="test">"Testing the installed software"</a>

Run the test suite with exactly the same options that were used for `jadeinstall.sh`, e.g.

```
sh jadetest.sh --bits=64
```

(`sh jadetest.sh --toolchain=GNU-16` on macOS). The tests are a CMake/CTest project (`test/` in the repository). They form a chain that shows the complete
workflow on a small data sample shipped with the software and on simulated events:

* real data: `fptobos` (conversion of the archived FPACK tape to the BOS format) → `superv` (reconstruction) →
  `ze4v` → `jzread` → `jtjob` (HBOOK ntuple) → `jade_h2root` (ROOT ntuple) → ROOT analyses (thrust, energies, jets with FastJet);
* Monte Carlo: Pythia8 (HepMC3 events) → `convert_hepmc_to_jade` (CPROD format) → `mcjade` (detector simulation) →
  `superv` → the same ntuple and analysis steps;
* the Fortran analysis `k0s` (K<sup>0</sup><sub>S</sub> → π<sup>+</sup>π<sup>−</sup>), a muon pair sample with the simulation of the muon chambers,
  the historic PYTHIA 5.7 generator, and the interactive event display `jadez`.

The results (BOS files, ntuples, ROOT files and PDF pictures) are in `build<toolchain><bits>/test`, e.g. `buildGNU64/test`.
The event display tests need a virtual X server (`xvfb-run` on Linux, included in the containers; `Xvfb` from XQuartz on macOS)
and are skipped otherwise.

## <a name="data">"Getting the data"</a>

The JADE data tapes are available in the [JADE primary datasets](/record/26999) and, grouped by year and selection, in
the [JADE datasets](/search?q=&f=experiment%3AJADE&f=type%3ADataset&l=list&order=desc&p=1&s=10&sort=mostrecent).
Each tape `JADnnn` is a directory of files `fileNNN` in the `FPACK` format. A file can be copied with XRootD, e.g.

```
xrdcp root://eospublic.cern.ch//eos/opendata/jade/datasets/jadetapes/JAD073/file006 .
```

The file `JAD073/file006` (4 MB, 354 events of run 18008, 1984) is also part of the repository as the sample tape of
the test suite, `test/jadetapes/JAD073/file006`.

## <a name="examples">"Analysing JADE data: the examples"</a>

The [JADE primary datasets](/record/26999) are the archived JADE data tapes in the `FPACK` format.
To be analysed they are converted to the `BOS` format with `fptobos` and reconstructed with `superv`.
The installation contains two self-contained example analyses (`<prefix>/share/JADE/examples`), each a small CMake
project that uses the installed software through `find_package(JADE)`:

* `k0s`: `fptobos` → `superv` → `k0s`, a Fortran analysis of K<sup>0</sup><sub>S</sub> → π<sup>+</sup>π<sup>−</sup> decays;
* `root_analysis`: `fptobos` → `superv` → `ze4v` → `jzread` → `jtjob` → `jade_h2root` → `ROOT_analysis_1`, thrust and energies with ROOT.

To run an example on a downloaded data tape:

```
cmake -S installedGNU64/share/JADE/examples/k0s -B build_k0s \
      -DCMAKE_PREFIX_PATH=$(pwd)/installedGNU64 \
      -DJADE_EXAMPLE_DATA=<directory with the tapes> -DJADE_EXAMPLE_TAPE=<tape in it, e.g. JAD073/file006>
cmake --build build_k0s
ctest --test-dir build_k0s
```

Without `JADE_EXAMPLE_DATA` the small sample tape of the test suite is used. The results are in `build_k0s/run`.
The programs read their steering cards from the standard input; the cards of the examples and of the
test suite (`test/cards`) are a good starting point for own analyses.

The detailed instructions are in the [README of the repository](https://github.com/andriish/JADE/blob/master/README.md).
See also [Understanding JADE software](/docs/jade-software) and
[Understanding JADE MC generation](/docs/jade-mc-generation).

## <a name="catalogue">"Finding the right tapes"</a>

The tapes have no index of their own. The directory `datacatalog/` of the repository has the programs that were used
to read all 2863 tape files once (`jadedatainfo`, `ze4vdatainfo`) and the script `manage_jade_data`, which keeps the
results in an SQLite database: the runs, the numbers of events, the beam energies, the dates, the processing stage and
the selection of every tape file. With it one can find, for example, the tapes with the runs of a given year or
centre-of-mass energy. See [datacatalog/README.md](https://github.com/andriish/JADE/blob/master/datacatalog/README.md)
and [About JADE](/docs/jade-about).
