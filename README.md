# blood-hadolint

[![BloodPkg](https://bloodpkg.org/badge/yuseferi/blood-hadolint.svg)](https://bloodpkg.org/pkg/yuseferi/blood-hadolint/)

Finds common mistakes in Dockerfiles. A port of the Dockerfile rules of [hadolint](https://github.com/hadolint/hadolint) to [Blood](https://github.com/anomalyco/blood).

```console
$ blood-hadolint
Dockerfile:1 DL3006 warning: give the base image a tag
Dockerfile:2 DL3047 info: wget fills the log; add --progress=dot:giga
```

It has 51 rules and uses hadolint's rule codes, so existing `# hadolint ignore=DL3008` and `# hadolint global ignore=` comments keep working and the [hadolint wiki](https://github.com/hadolint/hadolint/wiki) explains each one. **It does not include ShellCheck**, which hadolint runs on your `RUN` lines (the `SC` codes). If you rely on those, keep using hadolint.

## Build

Needs Blood 0.0.22. There are no dependencies.

```sh
git clone https://github.com/yuseferi/blood-hadolint && cd blood-hadolint
blood build -o blood-hadolint
```

## Use

```sh
blood-hadolint                          # ./Dockerfile
blood-hadolint a/Dockerfile b/Dockerfile
blood-hadolint - < Dockerfile
```

| Option | Meaning |
|---|---|
| `--ignore CODE` | Leave out a rule; repeat for more |
| `--failure-threshold LEVEL` | Only fail for `error`, `warning` or `info` and worse (default: `info`) |
| `--no-fail` | Exit 0 whatever is found |
| `--json` | Print the results as JSON |

It exits 1 when it finds something, and 2 when a file cannot be read.

## Compared with hadolint

I collected 622 public Dockerfiles from GitHub and compared the findings with hadolint 2.17.0, by line and rule, for the 51 rules. I used half of the files to get the rules right, and did not look at the other half until the end:

| Files | Same findings | Only blood-hadolint | Only hadolint |
|---|---|---|---|
| 308 used while writing | 1699 | 5 | 4 |
| 305 kept back | 1995 | 4 | 13 |

- The kept-back half showed 5 extra findings at first. One was `pipenv` taken for `pip`, which I then fixed.
- Nine files that hadolint cannot parse are left out. `blood-hadolint` has no strict parser: it does not report syntax errors.
- `compare.py` repeats this on a folder of your own.

Not ported: ShellCheck, the remaining `DL` rules, label rules, trusted registries, configuration files, and output formats other than text and JSON.

## Tests

```sh
blood test
python3 e2e.py ./blood-hadolint
```

Written with AI assistance. MIT licensed. hadolint is by its own contributors; this is an independent rewrite that shares no code with it.
