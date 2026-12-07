1. [Understanding JADE software](#und)
2. [Content of the software repository](#content)
3. [Main programs](#programs)
4. [The processing chain](#chain)
5. [Data formats and endianness](#endian)
6. [Event display](#display)
7. [Porting JADE software to modern systems](#port)

## <a name="und">Understanding JADE software</a>

The JADE software is described in the
[JADE computing notes](/search?q=&f=experiment%3AJADE&f=type%3ASupplementaries&l=list&order=desc&p=1&s=10&sort=mostrecent),
in particular in the JADE manual (note 103). It consists of approximately 50,000 lines of IBM Fortran 77 and
similar code, and it depends on CERNLIB. It was written for the IBM computers of DESY and ported in 1999 to AIX 4.3
systems with the IBM Fortran compiler; this version, reviewed in 2003, is the basis of the present one.

The software has been ported to modern Linux and macOS systems. It is maintained in the GitHub repository
[https://github.com/andriish/JADE](https://github.com/andriish/JADE), and can be built natively or used in the
official containers, see [Getting Started with JADE Open Data](/docs/jade-getting-started).

## <a name="content">Content of the software repository</a>

The repository is one CMake project with the following parts:

* `jadesoft`: the JADE software itself. It contains the original sources (`src`, `main`, `job`, `util`),
  the sources from the 200x revisions (`src0`), the ported sources used for the build (`src2016`, `main2016`,
  `job2016`, `util2016`) and the calibration files (`cal`, and `cal2026` for little-endian hosts).
  `util2016/mcgen` contains the Monte Carlo generators used in the historic JADE productions
  (JETSET 6.3/7.4, PYTHIA 5.7, HERWIG 5.8/5.9, ARIADNE 4.08, COJETS 6.23). `info` has the tables of the run periods,
  the beam energies and the luminosities.
* `fptobos`: the `fptobos` utility, which converts the archived JADE data tapes in the `FPACK` format
  into the `BOS` format readable by the JADE software, and the `unpjad` utility, which unpacks the tapes.
* `convert`: the `convert_hepmc_to_jade` utility, which converts Monte Carlo events from modern formats
  (HepMC2, HepMC3, ...) into the `CPROD` format accepted by the JADE detector simulation.
* `jtuple`: the analysis programs that were used to produce ntuples with QCD observables from the JADE data
  and Monte Carlo samples. The modern version writes the same ntuples in the ROOT format.
* `h2root`: a fixed copy of the ROOT `h2root` utility, installed as `jade_h2root`, which converts HBOOK
  ntuples into ROOT files also on 64-bit systems.
* `datacatalog`: the catalogue of the data tapes: the programs `jadedatainfo` and `ze4vdatainfo`, which read the
  runs, events, energies and dates of a tape file, and the script `manage_jade_data`, which keeps them in an SQLite
  database and writes the dataset records of this portal.
* `test`: the test suite, which is also a set of examples of the complete processing of data and simulated events.
* `examples`: self-contained example analyses that use the installed software through `find_package(JADE)`.
* `doc`: historic JADE documentation, including the scanned computing notes.

The installation provides `share/JADE/cmake/JADEConfig.cmake`, so that own analyses can be built against the
installed software with `find_package(JADE)`, which gives the imported targets `JADE::<name>` and the
compilers, flags and word size of the installation.

## <a name="programs">Main programs</a>

| Program | Purpose |
|---|---|
| `fptobos` | converts the archived `FPACK` data tapes to `BOS` files |
| `superv` | the reconstruction of real and simulated events (BOS → BOS) |
| `mcjade` | the simulation of the JADE detector response for generated events (`CPROD` → BOS) |
| `ze4v`, `jzread` | write and read the compressed event format (ZE4V) |
| `jtjob` | the production of HBOOK ntuples with physics observables |
| `jadez` | the interactive event display |
| `taklumi` | the luminosity per centre-of-mass energy range |
| `convert_hepmc_to_jade` | HepMC → `CPROD` conversion of generated events |
| `jade_h2root` | HBOOK → ROOT conversion of the ntuples |
| `jadedatainfo`, `ze4vdatainfo` | the runs, events, energies, dates and processing stage of a tape file |

The JADE programs read their steering cards from the standard input. Examples of the cards for all
programs can be found in the `test/cards` and `examples` directories of the repository.

## <a name="chain">The processing chain</a>

* Data: the tape files (`FPACK`) are converted with `fptobos` into BOS files. These are reconstructed with `superv`
  (the pattern recognition of the tracks in the jet chamber, the lead glass clusters, the muon chambers, ...),
  written in the compressed ZE4V format with `ze4v`, read with `jzread`, and analysed with `jtjob`, which writes
  HBOOK ntuples that `jade_h2root` converts into ROOT files.
* Simulation: events generated with a modern generator in the HepMC3 format are converted with
  `convert_hepmc_to_jade`, the detector response is simulated with `mcjade`, and the result follows the same chain
  from `superv` on, see [Understanding JADE MC generation](/docs/jade-mc-generation).

The tapes contain events at different stages of the data reduction: raw events, and events after the first (REDUC1)
or the second (REDUC2) reduction, which already carry the results of the reconstruction. `superv` can redo the
pattern recognition of reduced events (control card `REPATR ON`); with the card `CALDATE`, which selects the
calibration valid at a given date, it reproduces the tracks of the tapes of 1984 for about 94 % of the events and
of 1986 for about 99 %.

## <a name="endian">Data formats and endianness</a>

The JADE data and calibration files were written on big-endian IBM machines. The byte order of the
Fortran unformatted I/O is selected per unit through the environment of the Fortran runtime, e.g. for gfortran

```
export GFORTRAN_CONVERT_UNIT='big_endian;native:2'
```

The equivalent settings for the Intel (`F_UFMTENDIAN`) and NVIDIA (`FORT_CONVERT_UNIT`) compilers are also supported.
The settings needed for every program can be found in `test/CMakeLists.txt`; the examples set them automatically
via the `jade_fortran_test` function of `JADEConfig.cmake`.

Many banks of the JADE events hold two 16-bit half-words in each 32-bit word, whose order depends on the machine
that wrote them. The routine `HEADFX` puts the half-words of the banks of real data (`HEAD`, the jet chamber, the lead
glass and the muon chambers) into the order of the host when an event is read; the Monte Carlo events written on the
same host already have the right order.

## <a name="display">Event display</a>

The interactive event display `jadez` is a command-line driven program. Its original PLOT-10 (Tektronix)
graphics calls are mapped onto CERNLIB HIGZ. The usage, the fixes made to the display and its tests are described
in [doc/EventDisplay.md](https://github.com/andriish/JADE/blob/master/doc/EventDisplay.md) of the repository.

## <a name="port">Porting JADE software to modern systems</a>

This section describes the porting of the JADE software to modern systems.
Please skip it if you are not interested in technical details.

The systems the software was last used on are no longer available, so the software was ported to modern platforms.
The main problems were:

1. big/little endianness in the computations;
2. big/little endianness in the I/O;
3. the build system;
4. the availability of CERNLIB.

The modified sources are kept in the directories `src2016`, `main2016`, `job2016` and `util2016`; the original ones
are kept unchanged next to them. The code is compiled with the GNU compilers and was also tested with the Intel
oneAPI and NVIDIA HPC SDK compilers, and on a big-endian system (s390x).

**Endianness.** Many routines of the software access the half-words and bytes of 32-bit words through
`EQUIVALENCE` statements, which only gives the right result on big-endian machines. These places were
rewritten to work in the byte order of the host. The I/O endianness is handled by the Fortran runtime, and the
calibration files were converted for little-endian hosts (`cal2026`), see [above](#endian).

**Build system.** CMake, which has first class Fortran support with dependency tracking, replaces the
original Korn shell scripts. The `jadeinstall.sh` script is a thin wrapper around the CMake build.

**CERNLIB.** The software uses the CERNLIB packages packlib, kernlib, mathlib and HIGZ. It uses the revived releases
of [CERNLIB](https://cernlib.web.cern.ch/cernlib/) from 2022 on, described in U. Schwickerath and A. Verbytskyi,
"CERNLIB status", [arXiv:2303.07506](https://arxiv.org/abs/2303.07506). Packages are provided in the official
containers, for CentOS Stream via the COPR repository `averbyts/JADE`, and for macOS via Homebrew recipes in the
repository. Because of limitations of CERNLIB on 64-bit platforms, the 32-bit builds are the best tested
configuration, but the 64-bit builds pass all the tests as well.

**Bugs found.** The tests that compare the results of the ported software with the tapes found several bugs, some
of them from the original ports, for example:

* the reconstruction software packages were linked to the CERNLIB routines `zbug` and `z` instead of the routines
  of the JADE software with the same names. As a result the calibration of part of the detector was disabled. This
  bug had no influence on the results produced previously, which used the data reconstructed with the original
  software, and it does not affect Monte Carlo;
* the calibration files were not applied at all on little-endian hosts;
* a loop of the pattern recognition (`PATROL`) was changed in the 1999 port so that it collected only a part of the
  hits of a track;
* digits of the card sequence numbers in columns 73–80 became part of some statements;
* a missing type declaration made the beam energy and the magnetic field used by the lead glass corrections undefined.

The details are in the [repository](https://github.com/andriish/JADE).
