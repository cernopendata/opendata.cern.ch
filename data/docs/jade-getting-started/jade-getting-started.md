Learn how to install the JADE software and have a first look at JADE events:

1. ["How do I start with the JADE software?"](#start)
2. ["Installing the JADE software on Linux"](#linux)
3. ["Installing the JADE software on macOS (Apple Silicon)"](#macos)
4. ["Using the software in a container"](#container)
5. ["Getting the data"](#data)
6. ["Analysing JADE data: the examples"](#examples)
7. ["Looking at the events: the event display"](#display)
8. ["Finding the right tapes"](#catalogue)
9. ["Building the JADE software from the sources"](#build)

## <a name="start">"How do I start with the JADE software?"</a>

The JADE software is maintained in the GitHub repository
[https://github.com/andriish/JADE](https://github.com/andriish/JADE). It includes the conversion of the data tapes
(`fptobos`), the detector simulation (`mcjade`), the reconstruction (`superv`), the ntuple programs (`jtjob`, `jzread`,
`jade_h2root`), the event display (`jadez`) and the catalogue of the data tapes (`manage_jade_data`).

There are two ways of working with the software:

* **Using the software and developing an analysis.** Install the pre-built packages (recommended). The standard
  processing of the data and of the simulated events needs no compilation. Your own analysis is a separate project,
  built against the installed software with `find_package(JADE)` and started from the [examples](#examples).
* **Developing the JADE software itself.** Build it from the sources, test it and change it, see [below](#build).
  You only need this if there are no packages for your platform, or if you want to change the reconstruction, the
  simulation or the converters.

At present the pre-built packages and bottles are built from the `master` branch of the repository; later they will
be built from tagged releases. They are available for:

| Platform | Architectures | Source |
|---|---|---|
| Fedora 45 | `x86_64`, `i686`, `aarch64`, `s390x` | COPR repository `averbyts/JADE` (RPM) |
| CentOS Stream / EPEL 9 and 10 | `x86_64` | COPR repository `averbyts/JADE` (RPM) |
| macOS 27 | Apple Silicon (`arm64`) | Homebrew tap `andriish/jade` (bottles) |

## <a name="linux">"Installing the JADE software on Linux"</a>

The COPR repository [averbyts/JADE](https://copr.fedorainfracloud.org/coprs/averbyts/JADE/) has the RPM packages
`JADE`, `JADE-devel` and `cernlib`. The other dependencies (ROOT, HepMC3, Motif, ...) come from the distribution, on
CentOS Stream also from EPEL and CRB. The COPR packages are built from the recipes of
[HEPrpms](https://github.com/andriish/HEPrpms), described in T. Hahn and A. Verbytskyi, "Deployment of High Energy
Physics software with a standard method", [arXiv:2210.17261](https://arxiv.org/abs/2210.17261).

* Fedora 45:
  ```
  sudo dnf -y install dnf-plugins-core
  sudo dnf -y copr enable averbyts/JADE
  sudo dnf -y install JADE          # the programs and their data files
  sudo dnf -y install JADE-devel    # libraries, CMake configuration, test suite and examples: needed to develop an analysis
  ```
* CentOS Stream 9 and 10:
  ```
  sudo dnf -y install epel-release dnf-plugins-core
  sudo dnf config-manager --set-enabled crb
  sudo dnf -y copr enable averbyts/JADE
  sudo dnf -y install JADE JADE-devel
  ```

The programs are installed into `/usr/bin` and the calibration files, the luminosity table and the other data files
into `/usr/share/JADESOFT`. `JADE-devel` adds the static libraries, the CMake configuration
`/usr/share/JADE/cmake/JADEConfig.cmake`, and the test suite and the examples in `/usr/share/JADE`.

To check the installation, print the luminosity of all runs and run the test suite on the installed software. The
Monte Carlo tests need `pythia8-devel`:

```
cp /usr/share/JADESOFT/lumi.dat . && echo "1 30397" | taklumi
cmake -S /usr/share/JADE/test -B jadetest && cmake --build jadetest && (cd jadetest && ctest)
```

## <a name="macos">"Installing the JADE software on macOS (Apple Silicon)"</a>

For macOS on Apple Silicon there is a Homebrew tap, [andriish/homebrew-jade](https://github.com/andriish/homebrew-jade),
with the formulae `jade`, `cernlib` and `hepmc3`. The other dependencies (`gcc`, `root`, `openmotif`, ...) come from
homebrew-core.

1. Install the command line tools of Xcode and [Homebrew](https://brew.sh), unless you already have them:
   ```
   xcode-select --install
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```
2. Install the JADE software, and XQuartz for the event display:
   ```
   brew tap andriish/jade
   brew install andriish/jade/jade
   brew install --cask xquartz
   ```
3. To check the installation, print the luminosity of all runs and run the test suite. The Monte Carlo tests need Pythia8:
   ```
   cp $(brew --prefix jade)/share/JADESOFT/lumi.dat . && echo "1 30397" | taklumi
   brew install pythia
   cmake -S $(brew --prefix jade)/share/JADE/test -B jadetest -DCMAKE_PREFIX_PATH=$(brew --prefix jade)
   cmake --build jadetest && (cd jadetest && ctest)
   ```

The programs are installed into `$(brew --prefix)/bin`, the data files into `$(brew --prefix jade)/share/JADESOFT`,
and the libraries, the CMake configuration, the test suite and the examples into `$(brew --prefix jade)/share/JADE`.
To update: `brew update && brew upgrade andriish/jade/jade`.
The bottles are built for the newest macOS on Apple Silicon. On other macOS versions, and on Intel Macs, Homebrew
builds the formulae from the sources. This takes about half an hour.

**Byte order.** The binary data files of JADE are big-endian. Run the programs with the byte order settings of the
test suite, e.g. `GFORTRAN_CONVERT_UNIT='big_endian;native:2' superv < card`.

## <a name="container">"Using the software in a container"</a>

You don't need a special JADE container. Take an ordinary container or virtual machine of Fedora 45 or CentOS
Stream 9 or 10 and install the packages in it, as described [above](#linux). For example:

```
docker run -it fedora:45
dnf -y install dnf-plugins-core && dnf -y copr enable averbyts/JADE && dnf -y install JADE JADE-devel
```

The images of the continuous integration of the repository already have all the dependencies. They also have the
compilers and the tools of the tests, so they are the easiest environment to [build the software](#build) in.

| Image | Platform | Build |
|---|---|---|
| `ghcr.io/andriish/fedora45x86_64i686_gnu` | x86_64 | 32-bit |
| `ghcr.io/andriish/fedora45x86_64_gnu` | x86_64 | 64-bit |
| `ghcr.io/andriish/fedora45aarch64_gnu` | aarch64 (e.g. Apple Silicon) | 64-bit |

The list of the available images is [here](https://github.com/andriish?tab=packages&repo_name=JADE).

## <a name="data">"Getting the data"</a>

The JADE data tapes are available in the [JADE primary datasets](/record/26999). They are also grouped by year and
selection in the
[JADE datasets](/search?q=&f=experiment%3AJADE&f=type%3ADataset&l=list&order=desc&p=1&s=10&sort=mostrecent).
Each tape `JADnnn` is a directory of files `fileNNN` in the `FPACK` format. A file can be copied with XRootD, e.g.

```
xrdcp root://eospublic.cern.ch//eos/opendata/jade/datasets/jadetapes/JAD073/file006 .
```

The file `JAD073/file006` (4 MB, 354 events of run 18008, 1984) is also the sample tape of the test suite. It is
installed with the test suite (`share/JADE/test`).

## <a name="examples">"Analysing JADE data: the examples"</a>

The archived tapes are converted to the `BOS` format with `fptobos` and reconstructed with `superv`. There are two
usual ways to analyse the reconstructed events:

* **Ntuples and ROOT** (the usual one): `jtjob` (QCD observables) or `jzread` (general event variables) write HBOOK
  ntuples, `jade_h2root` converts them to ROOT files, and the analysis is a ROOT macro or a C++ program.
* **Fortran on the reconstructed events**: the BOS file written by `superv` is read with the routines of the BOS
  library, and the analysis is a Fortran program linked with the installed libraries.

The installation contains two complete example analyses, each a small CMake project that uses the installed software
through `find_package(JADE)`:

* `k0s`: `fptobos` → `superv` → `k0s`, a Fortran analysis of K<sup>0</sup><sub>S</sub> → π<sup>+</sup>π<sup>−</sup> decays;
* `root_analysis`: `fptobos` → `superv` → `ze4v` → `jzread` → `jtjob` → `jade_h2root` → `ROOT_analysis_1`, thrust and energies with ROOT.

They are in `/usr/share/JADE/examples` on Linux and in `$(brew --prefix jade)/share/JADE/examples` on macOS. To start
your own analysis, copy the examples and build one against the installed software, e.g. on Linux:

```
cp -r /usr/share/JADE/examples myanalysis
cmake -S myanalysis/root_analysis -B build \
      -DJADE_EXAMPLE_DATA=<directory with the tapes> -DJADE_EXAMPLE_TAPE=<tape in it, e.g. JAD073/file006>
cmake --build build && ctest --test-dir build
```

On macOS copy from `$(brew --prefix jade)/share/JADE/examples` and add `-DCMAKE_PREFIX_PATH=$(brew --prefix jade)`.
Without `JADE_EXAMPLE_DATA` the sample tape of the test suite is used. The results are in `build/run`.
The programs read their steering cards from the standard input. The cards of the examples and of the test suite
(`share/JADE/test`) are a good starting point for your own analyses. The test suite also runs the complete chain for
simulated events: Pythia8 → `convert_hepmc_to_jade` → `mcjade` → `superv`.

See also [Understanding JADE software](/docs/jade-software) and
[Understanding JADE MC generation](/docs/jade-mc-generation).

## <a name="display">"Looking at the events: the event display"</a>

The interactive event display `jadez` is installed with the software. It needs an X server: XQuartz on macOS, the
desktop or a virtual display on Linux. `jadez` reads BOS files, so a tape file is first converted with `fptobos`.
The step-by-step instructions and the commands of the display are in the
[README of the repository](https://github.com/andriish/JADE/blob/master/README.md#event-display).

## <a name="catalogue">"Finding the right tapes"</a>

The tapes have no index of their own. The directory `datacatalog/` of the repository has the programs that were used
to read all 2863 tape files once (`jadedatainfo`, `ze4vdatainfo`). It also has the script `manage_jade_data`, which
keeps the results in an SQLite database: the runs, the numbers of events, the beam energies, the dates, the
processing stage and the selection of every tape file. With it you can find, for example, the tapes with the runs of
a given year or centre-of-mass energy. The programs and the script are installed with the software. See
[datacatalog/README.md](https://github.com/andriish/JADE/blob/master/datacatalog/README.md) and
[About JADE](/docs/jade-about).

## <a name="build">"Building the JADE software from the sources"</a>

You only need to build the software if there are no packages for your platform, if you want to test it with other
compilers, or if you change it. Your own analysis does not need it.

The build needs a C++11 and a Fortran compiler, `cmake` (3.10 or higher), ROOT 6, HepMC3, CERNLIB (2022 or newer,
see [arXiv:2303.07506](https://arxiv.org/abs/2303.07506)), LAPACK/BLAS, X11 (XQuartz on macOS), Motif, Python 3,
`make`, `git` and a bash-compatible shell. Pythia8 is only needed for the tests. The easiest environment is one of the
images listed [above](#container). For example, on x86_64:

```
git clone https://github.com/andriish/JADE
cd JADE
docker run -dit --name jade_soft -v $(pwd):/home ghcr.io/andriish/fedora45x86_64i686_gnu
docker attach jade_soft
cd /home
sh jadeinstall.sh --bits=32
sh jadetest.sh --bits=32
```

Use `--bits=64` with the 64-bit images. 32-bit builds are only possible on x86 hosts. To build natively, install
the dependencies as described in the
[README of the repository](https://github.com/andriish/JADE/blob/master/README.md#installing-the-dependencies).
On macOS `cernlib` and `hepmc3` come from the tap `andriish/jade`, and the toolchain has to name the version of the
Homebrew `gcc`, e.g. `sh jadeinstall.sh --toolchain=GNU-16`.

`jadeinstall.sh` installs the software to `installed<toolchain><bits>`, e.g. `installedGNU64`. Another location can
be chosen with `--prefix=/full/path`. `jadetest.sh` has to be run with the same options. Both scripts are thin wrappers
around the top-level CMake project, which can also be used directly:

```
cmake -S . -B buildGNU64 -DJADE_TOOLCHAIN=GNU -DJADE_BITS=64
cmake --build buildGNU64 --parallel
cmake --install buildGNU64
```

The supported platforms and toolchains, the options of the build and the description of the tests are in the
[README of the repository](https://github.com/andriish/JADE/blob/master/README.md#part-2-development-of-the-jade-software).
