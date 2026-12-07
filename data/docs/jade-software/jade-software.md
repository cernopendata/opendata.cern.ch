## <a name="und">Understanding the JADE software</a>

The JADE software was written for the IBM computers of DESY and is described in the
[JADE computing notes](/search?q=&f=experiment%3AJADE&f=type%3ASupplementaries&l=list&order=desc&p=1&s=10&sort=mostrecent).
It consists of about 50,000 lines of IBM Fortran 77 and similar code, and it depends on CERNLIB. In 1999 it was ported
to AIX 4.3 systems with the IBM Fortran compiler; this version, reviewed in 2003, is the basis of the present one.

The current software is kept in the GitHub repository [andriish/JADE](https://github.com/andriish/JADE). It has been
ported to current Linux and macOS systems with the GNU compilers (also Intel and NVIDIA) and is built with CMake. It is
tested continuously on Fedora 45 (`x86_64`, 32-bit builds on `x86_64`, `aarch64`) and CentOS Stream 9 and 10, and it is
distributed in containers, see [Getting started](/docs/jade-getting-started).

## <a name="content">Content of the repository</a>

| Directory | Content |
|---|---|
| `jadesoft/` | the JADE software itself: the libraries, the main programs (`superv` for the reconstruction, `mcjade` for the simulation of the detector, `ze4v` and `jzread` for the compressed event format, the event display `jadez`, ...) and the calibration files |
| `fptobos/` | `fptobos`, which converts the archived data tapes from the FPACK format into the BOS format read by the JADE software, and `unpjad`, which unpacks them |
| `convert/` | `convert`, which converts Monte Carlo events from modern generators (HepMC3 format) into the input of the JADE detector simulation (CPROD format) |
| `jtuple/` | the analysis programs that produce ntuples of QCD observables (originally for PAW, now also in ROOT format) |
| `h2root/` | `jade_h2root`, a fixed copy of the `h2root` program of ROOT that converts the HBOOK ntuples into ROOT files |
| `datacatalog/` | the catalogue of the data tapes: the programs `jadedatainfo` and `ze4vdatainfo` and the script `manage_jade_data` |
| `examples/` | complete analyses: `k0s` (Fortran) and `root_analysis` (ROOT) |
| `test/` | the test suite, which runs the whole chain on a sample tape and on simulated events |
| `doc/` | the scanned JADE computing notes, manuals and notes about the preservation |

The Monte Carlo event generators used for the historic JADE productions (JETSET, PYTHIA 5, HERWIG 5, ARIADNE, COJETS)
are kept in the repository; new samples are made with modern generators, see
[Understanding JADE MC generation](/docs/jade-mc-generation).

## <a name="chain">The processing chain</a>

- Data: the tape files (FPACK) are converted with `fptobos` into BOS files. These are reconstructed with `superv`
  (the pattern recognition of the tracks in the jet chamber, the lead glass clusters, the muon chambers, ...),
  written in the compressed ZE4V format with `ze4v`, read with `jzread`, and analysed with the programs of `jtuple`,
  which write HBOOK ntuples that `jade_h2root` converts into ROOT files.
- Simulation: events generated with a modern generator in the HepMC3 format are converted with `convert`, the
  detector response is simulated with `mcjade`, and the result follows the same chain from `superv` on.

The tapes contain events at different stages of the data reduction: raw events, and events after the first (REDUC1)
or the second (REDUC2) reduction, which already have the results of the reconstruction. `superv` can redo the
reconstruction of reduced events (control card `REPATR ON`); with the card `CALDATE`, which selects the calibration
valid at a given date, it reproduces the pattern recognition of the tapes of 1984 for about 94 % of the events and of
1986 for about 99 %.

## <a name="port">Porting the JADE software</a>

The main problems of porting the software to modern systems were

1. the byte order (endianness) of the data and of the binary files,
2. the build system,
3. the dependence on CERNLIB.

The modified sources are kept in the directories `src2016`, `main2016`, `job2016` and `util2016`; the original ones
are kept unchanged next to them.

### <a name="endianness">Byte order</a>

The data were written on big-endian IBM machines; the computers used today are mostly little-endian. The byte order of
the binary I/O is set in the Fortran runtime, for `gfortran` with the environment variable `GFORTRAN_CONVERT_UNIT`,
e.g. `export GFORTRAN_CONVERT_UNIT='big_endian;native:2'`. Many banks of the JADE events hold two 16-bit half-words
in each 32-bit word, whose order depends on the machine that wrote them. The routine `HEADFX` puts the half-words of
the banks of real data (`HEAD`, the jet chamber, the lead glass and the muon chambers) into the order of the host when
an event is read. The calibration files were converted for little-endian hosts (`jadesoft/cal2026`). The software is
also checked on a big-endian system (e.g. s390x).

### <a name="cmake">CMake as the build system</a>

CMake has first-class Fortran support with dependency tracking. It replaces the scripts written for the Korn shell.
The whole repository is one CMake project, built and installed with `jadeinstall.sh`; the installation has a
`JADEConfig.cmake` file, so that analyses can use it with `find_package(JADE)`.

### <a name="cernlib">CERNLIB</a>

CERNLIB (HBOOK for the histograms and ntuples, HIGZ for the graphics of the event display, and the general routines of
kernlib and packlib) is still required. The JADE software uses the revived releases of
[CERNLIB](https://cernlib.web.cern.ch/cernlib/) from 2022 on, described in U. Schwickerath and A. Verbytskyi,
"CERNLIB status", [arXiv:2303.07506](https://arxiv.org/abs/2303.07506). Packages of it are provided for Fedora and
CentOS Stream, and Homebrew recipes for macOS.


The details are in the [repository](https://github.com/andriish/JADE).
