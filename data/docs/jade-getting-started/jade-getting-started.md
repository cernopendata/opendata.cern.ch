Learn how to install the JADE software, read a JADE data tape and run a first analysis:

1. ["How do I start with the JADE software?"](#start)
2. ["Installing the JADE software in a container"](#container)
3. ["Testing the installed software"](#test)
4. ["Getting the data"](#data)
5. ["Running an example analysis"](#examples)
6. ["Finding the right tapes"](#catalogue)

## <a name="start">"How do I start with the JADE software?"</a>

The JADE software is kept in the GitHub repository [andriish/JADE](https://github.com/andriish/JADE). It is mostly
Fortran 77 code from the time of the experiment, ported to current Linux systems and built with CMake. It needs a
number of libraries that are rarely installed on a desktop (CERNLIB, ROOT, HepMC3, Motif, ...), therefore the easiest
way is to use one of the official containers, which have all the dependencies preinstalled. You need
[Docker](https://www.docker.com/), [Podman](https://podman.io/) or [Apptainer](https://apptainer.org/) and about 1 GB
of disk space for the repository and the build.

The software can also be built natively, e.g. on CentOS Stream 9 and 10, Fedora or macOS; the instructions are in the
[README](https://github.com/andriish/JADE#building-jade-software-natively) of the repository.

## <a name="container">"Installing the JADE software in a container"</a>

1. Clone the repository and enter it:

        git clone https://github.com/andriish/JADE
        cd JADE

2. Start the container with the current directory mounted as `/home`, and attach to it:

        docker run -dit --name jade_soft -v $(pwd):/home ghcr.io/andriish/fedora45x86_64i686_gnu
        docker attach jade_soft

   The image `fedora45x86_64i686_gnu` is made for 32-bit builds on `x86_64` hosts, the best tested configuration.
   Other images are `fedora45x86_64_gnu` (64-bit builds on `x86_64`) and `fedora45aarch64_gnu` (64-bit builds on
   ARM, e.g. Apple Silicon). On Apple Silicon the `x86_64` image can also be run, emulated and slowly, with
   `--platform linux/amd64`. All images are listed on the
   [packages page](https://github.com/andriish?tab=packages&repo_name=JADE) of the repository.

3. Inside the container, build and install the software:

        cd /home
        sh jadeinstall.sh --bits=32

   (use `--bits=64` with the 64-bit images). The software is installed in `installedGNU32` (or `installedGNU64`).

4. Leave the container with `exit`; attach to it again later with `docker start jade_soft` followed by
   `docker attach jade_soft`.

## <a name="test">"Testing the installed software"</a>

Inside the container run the test suite with the same options as the installation:

    sh jadetest.sh --bits=32

The tests run the whole chain of the JADE software: the conversion of a sample data tape (`fptobos`), the
reconstruction (`superv`), the simulation of Monte Carlo events generated with Pythia 8 (`convert`, `mcjade`), the
compressed event format (`ze4v`, `jzread`), the ntuples of the analysis (`jtjob`) and their conversion to ROOT.

## <a name="data">"Getting the data"</a>

The JADE data tapes are available in the [JADE primary datasets](/record/26999) and, split by year and selection, in
the [JADE datasets](/search?q=&f=experiment%3AJADE&f=type%3ADataset&l=list&order=desc&p=1&s=10&sort=mostrecent).
Each tape `JADnnn` is a directory of files `fileNNN` in the FPACK format of the JADE data tapes. A file can be copied
with XRootD, e.g.

    xrdcp root://eospublic.cern.ch//eos/opendata/jade/datasets/jadetapes/JAD073/file006 .

The file `JAD073/file006` (4 MB, 354 events of run 18008, 1984) is also part of the repository as the sample tape of
the tests, `test/jadetapes/JAD073/file006`.

The tapes are converted into the BOS format that the JADE software reads with the `fptobos` utility of the repository.

## <a name="examples">"Running an example analysis"</a>

The directory `examples/` of the repository has complete analyses, each a small CMake project that uses the installed
software (they are also installed to `<prefix>/share/JADE/examples`):

- `k0s`: `fptobos` → `superv` → `k0s`, a Fortran analysis of K<sup>0</sup><sub>S</sub> → π<sup>+</sup>π<sup>-</sup>
  decays;
- `root_analysis`: `fptobos` → `superv` → `ze4v` → `jzread` → `jtjob` → `jade_h2root` → a ROOT analysis of the thrust
  and the energies of the events.

For example, inside the container:

    cmake -S examples/k0s -B build_k0s -DCMAKE_PREFIX_PATH=$(pwd)/installedGNU32 -DJADE_EXAMPLE_DATA=<directory with the tapes>
    cmake --build build_k0s
    ctest --test-dir build_k0s

Without `-DJADE_EXAMPLE_DATA` the sample tape of the tests is used. The tape is chosen with
`-DJADE_EXAMPLE_TAPE=JADnnn/fileNNN`; the results are in `build_k0s/run`.

## <a name="catalogue">"Finding the right tapes"</a>

The tapes have no index of their own. The directory `datacatalog/` of the repository has the programs that were used to
read all 2863 tape files once and the script `manage_jade_data`, which keeps the results in an SQLite database: the
runs, the numbers of events, the beam energies, the dates and the selection of every tape file. With it one can find,
for example, the tapes with the runs of a given year or centre-of-mass energy. See
[datacatalog/README.md](https://github.com/andriish/JADE/blob/master/datacatalog/README.md) and the
[description of the data](/docs/jade-about).
