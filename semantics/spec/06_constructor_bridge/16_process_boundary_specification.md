---
title: "Constructor bridge 16: specification of a process boundary for code that writes accounts and worlds without being meant to see a verdict (second pass, second item)"
created: 2026-12-18
status: draft
method: "LLM-assisted. Written by the agent given the second pass's second item, before any code of it, from 15_record_schema_specification.md (sections 3, 4.7, 4.8, 6 and 11), 09_m6_operators_specification.md (sections 7.8, 9, 19 and 20), 10_m6b_separating_world_search_specification.md (sections 6.2 to 6.5, 16 and 17), 12_m8_parser_sheet_specification.md (decisions 11, 12 and 24), 14_m10_measured_run_specification.md (sections 2, 3.3, 9 and 12), the theory's section 9, src/fable_constructor/ (applier.py, search.py, variation.py, schema.py, record.py, logcheck.py), the two guarded scripts and their control folders under tests/fable_constructor/fixtures/m6/ and m6b/, the drivers of M6, M6b, M7 and M10, the tests of M6, M6b and M10, and the logs on file. Probe scripts were written and run on this machine in a working folder outside the repository (section 4.8 gives what they showed); no code of this item is in the repository. Nothing here is approved."
sources:
  - semantics/spec/06_constructor_bridge/15_record_schema_specification.md
  - semantics/spec/06_constructor_bridge/09_m6_operators_specification.md
  - semantics/spec/06_constructor_bridge/10_m6b_separating_world_search_specification.md
  - semantics/spec/06_constructor_bridge/12_m8_parser_sheet_specification.md
  - semantics/spec/06_constructor_bridge/14_m10_measured_run_specification.md
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/00_index.md
  - src/fable_constructor/
  - tests/fable_constructor/
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 16: a process boundary for code that writes accounts and worlds

Record schema 1 (`15_record_schema_specification.md`, "spec 15") says what "this operator read no verdict" means in
the log: O1 to O4 and S2, over what an event **declares** it read. Its section 11 says what that leaves out: a writer
that reads a verdict and declares nothing passes. M6's and M6b's code runs in a Python process of its own with a
static check of its syntax tree and an audit hook, and both specifications say this is not a boundary against code
written to get round it; the reviews got past it twice (M6 review 1.1, M6b review 1.1). This file specifies a
boundary at the level of the operating system: the code runs in a child process whose whole view is what it was
handed and a stated, digested set of read-only system files, and the record says which boundary each run had and the
digest of what it was handed, so that "this output was made without a verdict in reach" is decided from the process
and the log together. Model-written operators and searches, which the second pass adds later, are to go through it.
[Marr:A]

**A word kept apart.** The record already has a field `boundary` (`inside_beta`, `outside_beta`): the β boundary
of the M2 specification, decision 13, which says on which side of the line between the constructor and what it
judges a writer stands. It has nothing to do with processes. To keep the two apart, the record's new event and
fields call the process boundary **confinement** (`confined_run`, `confinement`); this file says "the boundary" in
prose only where nothing else can be meant.

"Spec 15", "the M6 spec" (`09_…`), "the M6b spec" (`10_…`), "the M8 spec" (`12_…`), "the M10 spec" (`14_…`) and
"theory" (`01_bridge_theory.md`) are files of this folder. The proposal's files `01`, `02` and `03` stay as they
stand (the owner); where a choice here is the owner's by theory section 9 it is stated and marked **(the
specification's own)**. Nothing in this file is approved.

## 1. What is to be built, and where

| File | What |
|---|---|
| `src/fable_constructor/confine.py` (new) | case-free and language-free: whether this machine can confine (`available()`, cached per process, with the step and error when not); the **view** (the interpreter, its standard library and the shared libraries they load, each named by digest, 4.2); the **launcher** and the **inner runner** as source strings run with `python -I -S -B -c` (4.6); `run(form, code, inputs, limits)`, which builds the request bytes, starts the launcher, enforces the limits, reads the attestation and the output, and returns everything the `confined_run` event files; the **forms** `operators.1` and `sweep.1` (6.2), each its entry stub and its rule for building the inputs from the events read, which `schema.py` calls too |
| `src/fable_constructor/record.py` | `confined_run` in `KINDS` (writer `script`); `record._search` admits one `confined_run` among a search's reads (6.3) |
| `src/fable_constructor/schema.py` | the grammar of `confined_run` (6.1) and what may read it; K1 to K4, O1 and S2 as amended, P2's new places (6.4); `check_event` decides these; O5 and S3 are the checker's (6.4) |
| `src/fable_constructor/logcheck.py` | O5, S3 and the notes N4 and N5; the report names `record schema 2` |
| `tests/fable_constructor/fixtures/m6/m6_driver.py` | `guarded()` replaced by a call of `confine.run` (or, where the machine cannot confine, the guarded process as today, 5.2); one `confined_run` event before the outputs; each output reads it and names it |
| `tests/fable_constructor/fixtures/m6b/m6b_driver.py` | `guarded_run()` likewise; one `confined_run` event per sweep, before its search event; the search event reads and names it, and its `guard` key is replaced by `run` |
| `tests/fable_constructor/fixtures/m10/m10_driver.py` | `guarded()` likewise for `operators_m10`; one `confined_run` event; an entry in `code_changes.json` |
| `tests/fable_constructor/fixtures/m6/guarded_apply.py`, `fixtures/m6b/guarded_sweep.py` | kept as the fallback of 5.2; their hooks allow an `open` of the module's own source or cached bytecode for reading only (section 7, route H1) |
| `tests/fable_constructor/test_confine.py` (new) and `fixtures/confine/` (new) | the controls of section 7, with every in-process guard off, and the fallback forced on a machine that confines (5.4) |
| `tests/fable_constructor/test_m6.py`, `test_m6b.py`, `test_m10.py` | B2, N2 and M10's guarded test as section 8 says |
| `tests/fable_constructor/test_record_schema.py`, `conforms.py` | controls for each property of 6.4; `assert_conforms` told whether the machine confines (5.3) |
| `tests/fable_constructor/fixtures/record_schema/*.json` | the new breaks on the logs on file (6.5) and the entries of the logs written again |
| `tests/fable_constructor/fixtures/m6/expected_m6.json`, `fixtures/m6b/expected_m6b.json`, `fixtures/confine/expected_confine.json` | expectations filed before the code (section 11) |

`applier.py`, `search.py`, `operators_m6.py`, `operators_m10.py`, `separation.py`, `retention.py`, `derive.py` and
`replay.py` are not changed. `confine.py` imports only the standard library (`ctypes`, `json`, `os`, `resource`,
`subprocess`, `sysconfig`, `hashlib`, `select`, `signal`, `time`); it imports nothing of the package but what
`schema.py` needs from it (the forms), and `schema.py` imports the forms from `confine.py`, not the other way round.
[Marr:I]

## 2. Terms

- **Code writer**: a writer whose events are made by code on the constructor's side (`writer.as` one of `script`,
  `search`, `operator`, `checker`, `runner`). **Session**: a writer whose events are made by a model started as M8's
  readers are (`writer.as` `model`); the record files what a session wrote, not how.
- **Blind code writer**: code that writes accounts or worlds without being meant to see a verdict. In the logs on
  file and written again: the events written by `operator` and `search` writers, and the account statements,
  `variant` and `account_block` inputs a `script` files (spec 15's blind subjects, 4.7).
- **Driver**: the test's process (fixture code), which holds the record and, later, the cells. **Launcher**: a
  process the driver starts from `confine.py` that builds the confinement and never runs handed code. **Child**: the
  process the handed code runs in. **Init**: the launcher's own child, process 1 of the new process namespace (4.1).
- **Request**: the bytes the driver writes on the child's standard input: the canonical JSON (the M2 specification's
  13a, as spec 15, 3.1 uses it: sorted keys, separators `,` and `:`, ASCII, no NaN) of `{"code": [{"name", "file", "sha256", "text"}], "entry": {"form",
  "text"}, "inputs": …}`. **Inputs**: the part a form builds from the events the run reads (6.2).
- **View**: every file and directory the child can open: the mounts of 4.2 and nothing else.
- **Confinement**: `namespaces` (the boundary of section 4 was built and attested) or `none` (it was not; 5.2).
- **Schema 2**: schema 1 with the changes of 6.4.

## 3. The writers on the constructor's side, and what bounds each today

### 3.1 Code writers that write accounts or worlds

| Writer | Code, and where it runs | What it writes | What bounds it today |
|---|---|---|---|
| M6's operators | `operators_m6.py` through `applier.py`, in `guarded_apply.py` (`python -I -B`, a fresh process) | operator outputs (statements, refusals), writer `operator` | B1 (static check), B2 (the audit hook, which ends the process at the first event it does not allow), B3 to B6 (M6 spec 9.2); O1 to O3 over declared reads |
| M10's operators | `operators_m10.py` through `applier.py`, in M6's `guarded_apply.py` (M10 spec 9.1) | operator outputs, writer `operator` (282 in phase A on file) | the same guarded process; `variation.record_check` (O1 to O3). M10's driver files nothing about the guarded run: no events it saw, no exit code |
| M6b's search | `search.py`, in `guarded_sweep.py` (`python -I -B`) | `search` events and the found statements, writer `search` | N1 (static check), N2 (the audit hook), N3 to N6 (M6b spec 6.5); `record._search`; S1, S2 over declared reads. The search event names the guarded process, its sha256, its exit code and the events it allowed |
| M7's footprint operator | `labelled_maps` and `variants_of` in `m7_driver.py` (with `footprint.footprint_anchors`), **in the driver's own process**, which holds the record | `variant` inputs, writer `operator` (288, 60 and 288 in the three kept records) | nothing at run time; O2 and O3 over declared reads |
| M10's accounts by rule, fill rule and phase C's one-part replacements | `m10_driver.py` and `fill_m10.py`, in the driver's process | account and world statements, writer `script` (174 machine account statements in phase A) | nothing at run time; O2, O3 over declared reads |
| M6b's account blocks | `m6b_driver.py`, in the driver's process | `account_block` inputs, writer `script` | `record._account_block` (the text is in the source); O2, O3 |

The parsers (`lang_m*`) are code too; they transcribe a source's blocks into statements filed under the source's
writer (the parser is named in the payload) and refuse blocks by name. They write no account of their own and are
not blind code writers in the sense of section 2.

### 3.2 Sessions

What the record holds today about what each session was handed, as it is:

| Session | What the log holds | What is held outside the log |
|---|---|---|
| M8's two readers (the model in the parser's role, theory 4.3) | a `source` for the sheet (language `sheet`, writer the M8 build agent); each reply a `source` reading the sheet's source, writer the reader, `boundary_stated_by` the M8 build agent; its statements under the reader (M8 spec decision 11, 12) | `replies/started_with.json`: how each was started (command line, empty folder outside the repository, no tools, servers, settings or instruction files, empty system prompt, one message, one turn), the sheet's sha256 and the sha256 and byte count of what was sent (the sheet less its final line break), tokens in and out. The context the client adds before the message is not visible and not recorded; the raw output of each start is local working material outside the repository |
| M10's sealing session (one a try) | no event until the opening: the `sealed_world` input (writer `seal_m10 check`) holds the sealing sheet's sha256; in phase C the opened world's statement is filed under the sealing session (`model`), reading the `opening` | `seal/commitment.json`: codes, try, sheet sha256, how started, tokens |
| M10's proposers (four, and four of the outside arm) | each round-1 message a `source` (language `message`) reading the sheet template and R1's draw; each reply a `source` (language `reply`, writer the proposer) reading its message; round 2 reads the round-1 message and reply and the round-2 message (M10 spec 12.1, item 5) | `replies/started_with.json` and `started_with_outside.json`: per session the message file and its sha256, the sha256 and bytes of what was sent, times, tokens, whether started again |
| M10's readers (thirty-two) | each reader sheet a `source` reading the reply (and, for round 2, the earlier reply); each reader's reply a `source`; its statements and refusals | `readers/started_with.json`, of the same form |

So for a session the log declares the message it was sent (as a source it reads) and nothing about what else it had:
the client's own context, the model's knowledge, and the digest of the bytes actually sent are not events. That is
stated, not changed, here: a session runs on a model service, outside any process this repository starts, and the
boundary of this file does not reach it. Whether the sent digest and the manner of starting should become events is
a question for a later item (section 12). [Marr:I]

### 3.3 Which writers this item confines

M6's operators, M10's operators (through the same call) and M6b's search: the code the brief names, and the code
that already runs in a process of its own. M7's footprint operator and the script-filed blind subjects of 3.1 are
not moved in this build **(the specification's own)**: M7's live record takes about 55 minutes to build and its kept
records cannot be made again (spec 15, 7.2); M10's scripts run on the driver's tables. Section 6.4 makes the record
say, for each of them, that it was not confined: M7's `operator` events break O5, and a script-filed blind subject
gets the note N5. Nothing unconfined is read as confined.

## 4. The boundary

### 4.1 The processes

```
driver (test process; holds the record)
 └─ launcher: python -I -S -B -c LAUNCHER     env {}, cwd /, stdin = request pipe, stdout, stderr = pipes,
    │                                         fd 3 = config pipe (read), fd 4 = attestation pipe (write)
    │   unshare(user, mount, network, IPC, UTS, PID, cgroup); uid and gid maps; fork
    └─ init (pid 1 of the new PID namespace): parent-death signal SIGKILL; closes fds but 0, 1, 2, 4;
       │   builds the view; pivot_root; writes the attestation; closes fd 4; fork
       └─ child (pid 2): unshare(user) again; no-new-privileges; rlimits; close every fd but 0, 1, 2;
              execve(interpreter, [interpreter, -I, -S, -B, -c, INNER], env {})  → runs the handed code
```

The launcher never reads standard input: the request passes through it to the child unread. Init never runs
handed code and keeps nothing the child can reach (4.3). When the child exits, init exits, and the kernel ends every
process left in the namespace. When the driver kills the launcher (a limit, 4.5), init gets SIGKILL by its
parent-death signal and the namespace ends with it. [Marr:I]

### 4.2 What the child can see, and what each rests on

| What | What the child has | What it rests on in the operating system |
|---|---|---|
| **Files** | a root that is a new `tmpfs` (64 KiB, mounted read-only once built) holding only the **view**, each item bind-mounted read-only, `nosuid`, `nodev`: the interpreter (the real file behind `sys._base_executable`, here `/usr/bin/python3.12`), its standard library directory (`sysconfig` `stdlib`, here `/usr/lib/python3.12`, 1,212 files, with any `site-packages` or `dist-packages` inside it covered by an empty read-only `tmpfs`), and the files of the shared-library closure of the interpreter and of every `lib-dynload/*.so` (here 17 files, 14.2 MB, found once per driver process with `ldd`). No `/proc`, `/sys`, `/dev`, `/tmp`, `/home`, no repository, no working directory of the driver | a mount namespace of its own (`CLONE_NEWNS`), made private; `pivot_root` into the new root and the old root unmounted (`MNT_DETACH`), so no path leads out; read-only mounts; after `execve` as an unmapped user the child holds no capability in any namespace, so it can neither remount nor make a mount namespace of its own (probed: `EPERM`) |
| **Network** | a loopback interface, down; no route; no other interface | a network namespace of its own (`CLONE_NEWNET`). Abstract Unix sockets belong to the network namespace, so the driver's are out of reach too (probed: `ECONNREFUSED` on the abstract name the driver listens on) |
| **Environment** | empty | the launcher is started with `env={}` and the child with `execve(…, {})`; `-I` makes the interpreter ignore `PYTHON*` variables, `-S` skips `site` |
| **Inherited descriptors** | 0 (the request), 1 and 2 (pipes to the driver), nothing else | the driver starts the launcher with `close_fds=True` and passes fds 3 and 4 only; init closes every other descriptor from 3 up when it starts and fd 4 before forking the child; the child closes every descriptor from 3 to its `RLIMIT_NOFILE` before `execve` and the attestation lists the descriptors open just before it (4.4) |
| **The driver's memory** | none | a separate process; the driver is not in the child's PID namespace (no PID names it), so `ptrace`, `process_vm_readv` and `/proc/<pid>/mem` cannot name it; there is no `/proc`; the child is in a user namespace nested below init's, so it cannot `ptrace` init either (probed: `ptrace` −1, `process_vm_readv` on pid 1 `EPERM`) |
| **Other processes** | init (pid 1) and its own descendants | a PID namespace of its own (`CLONE_NEWPID`); `kill(-1, …)` reaches nothing outside (probed: `ESRCH`); signals to init that init does not handle are dropped by the kernel |
| **System V IPC, POSIX shared memory** | none of the driver's | an IPC namespace of its own (`CLONE_NEWIPC`); no `/dev/shm` |
| **Host name, cgroup paths** | a copy of the host name; its own cgroup root | UTS and cgroup namespaces of its own |
| **A file left by an earlier child** | none | each child's root is a new `tmpfs` that ends with its mount namespace; every mount in it is read-only; the handed code is compiled from the request's bytes and never from a file, so no cached bytecode is read (section 7, route H1) |
| **Privilege** | uid and gid unmapped (seen as 65534), no capabilities | a second user namespace made by the child before `execve`, with no map; `execve` by a non-zero uid clears the capability sets; `PR_SET_NO_NEW_PRIVS`; every mount `nosuid` |

What the view holds is named in the `confined_run` event (6.1): each item's target path, and the sha256 of each file
or, for the standard library, a tree digest (the sha256 of each file in path order, cached bytecode included, since
the interpreter executes it). It holds the interpreter's own code and nothing of the repository, the record, the
driver's scratch directory or any process. [Marr:I]

### 4.3 How the child is handed its input and gives its output

- **Input.** The driver writes the request on the child's standard input and closes it. The handed code is in the
  request as text (`code[i].text`) with the file it was read from and its sha256; the inner runner compiles each
  module from those bytes (`compile(text, "<handed:name>", "exec")`) into a module object of its own, whose
  `__name__` is the module's name and whose `__file__` is the repository path it was read from (a path the view does
  not hold, so that code that opens files relative to itself tries the repository and finds nothing), and runs the
  form's entry stub (6.2) with `inputs`. So the code that runs is the code whose sha256 the event files, and no
  file in the repository, cached or not, is opened by the child. The launcher's configuration (the view's paths,
  the limits) reaches it on fd 3, never on standard input.
- **Output.** The child writes the canonical JSON of one object on standard output, `{"out": …}`. The driver reads at most the
  stated number of bytes from standard output and from standard error, files the sha256 of the bytes read from
  standard output, and parses nothing else. A child that exits other than 0, is killed, or writes more than the
  limit, or whose output does not parse as the form's output, has its run refused by the driver and nothing of it is
  filed (as today, M6 spec 9.2, ruling 3; M6b spec 6.2).
- **Attestation.** On fd 4, which the child never holds, init writes the attestation of 4.4 before the child exists.
  [Marr:I]

### 4.4 The attestation

Init writes, before forking the child: the inode of each of its seven namespaces (user, mount, network, PID, IPC,
UTS, cgroup) and the launcher's before `unshare` (the outer ones); the mount table of the new root
(`/proc/self/mountinfo`, read from a `proc` mounted for this PID namespace and unmounted before the child is made);
the uid and gid maps; the network interfaces. The child writes nothing to it: its part (the descriptors open just
before `execve`, the rlimits set, the environment passed, the user namespace made) is written by init on the child's
behalf from what init set up, and init passes the child no descriptor that reaches fd 4. The driver checks the
attestation against what it asked (K4, 6.4) and files it whole. It is the launcher's word, written by code the
event names by sha256 before any handed code runs; the log decides whether it is consistent, not whether it is true
(section 12). [Marr:I]

### 4.5 Limits on time and memory

Each limit is stated by the driver per call, filed in the event, and enforced as the table says. Defaults:

| Limit | Default | Enforced by |
|---|---|---|
| wall clock | 600 s (M10: 1200 s, as its present guarded call) | the driver: on expiry it kills the launcher (SIGKILL); init dies by its parent-death signal; the kernel ends the namespace. Probed: a child that forks a grandchild, which calls `setsid` and sleeps, and then loops, is gone with all its descendants 2.0 s after a 2 s limit |
| processor time | 300 s | `RLIMIT_CPU` in the child (per process) |
| address space | 2 GiB | `RLIMIT_AS` in the child (per process). Probed at 1 GiB: an allocation of 2 GiB raised `MemoryError` |
| processes | 1 (no fork) | `RLIMIT_NPROC` in the child. **Probed: refused (`EAGAIN`) when the driver's uid is not 0; not enforced when it is 0**, as on this machine (section 12) |
| open files | 32 | `RLIMIT_NOFILE` |
| file size | 0 | `RLIMIT_FSIZE` (no file in the view is writable anyway) |
| core dumps | 0 | `RLIMIT_CORE` |
| standard output / error | 64 MiB / 1 MiB | the driver reads no more; past the limit it kills the launcher and refuses the run |

What is not bounded: memory and processor time summed over several processes (each limit is per process; with
forks refused only when the driver's uid is not 0); the machine's other load; the kernel's own resources. Each is
bounded in time by the wall clock. [Marr:I]

### 4.6 The launcher's steps, in order

1. Started by the driver with `python -I -S -B -c LAUNCHER`, `env={}`, `cwd="/"`, `close_fds=True`, `pass_fds=(3,
   4)`, a new session. Reads its configuration (the view's paths, the limits) from fd 3.
2. `os.unshare(CLONE_NEWUSER | CLONE_NEWNS | CLONE_NEWNET | CLONE_NEWIPC | CLONE_NEWUTS | CLONE_NEWPID |
   CLONE_NEWCGROUP)`; writes `deny` to `/proc/self/setgroups`, `0 <uid> 1` to `uid_map`, `0 <gid> 1` to `gid_map`.
   Any failure here, or at any later step before the child's `execve`, ends the launcher with exit code 95 and a line
   on fd 4 naming the step and the `errno`; no handed code runs (5.1).
3. `fork`. The launcher waits for init and exits with its status.
4. Init: `prctl(PR_SET_PDEATHSIG, SIGKILL)`; closes every descriptor from 3 up but fd 4 (fd 3 was read in step
   1); `mount(NULL, "/", MS_REC | MS_PRIVATE)`; mounts a `tmpfs` on a
   directory of the old root; binds each item of the view read-only at its own path under it (a bind, then a
   read-only, `nosuid`, `nodev` remount); covers `site-packages` and `dist-packages` under the standard library with
   an empty read-only `tmpfs`; mounts `proc`; `pivot_root` into the new root; `umount2` the old root with
   `MNT_DETACH`; reads the mount table and the namespaces; unmounts `proc`; remounts the root read-only; writes the
   attestation on fd 4; closes fd 4.
5. `fork`. Init waits for the child and exits with its status (which ends the namespace).
6. The child: `os.unshare(CLONE_NEWUSER)` (no map); `prctl(PR_SET_NO_NEW_PRIVS, 1)`; the rlimits of 4.5; closes
   every descriptor from 3 up; `execve(interpreter, [interpreter, "-I", "-S", "-B", "-c", INNER], {})`.
7. INNER reads the request from standard input, compiles each handed module from its text, runs the form's entry
   stub with the inputs, writes the canonical JSON of `{"out": …}` on standard output, and exits.

`os.unshare` is the standard library's (Python 3.12 and later); `mount`, `umount2`, `pivot_root` and `prctl` are
called through `ctypes` from the launcher, which is the driver's code, not handed code. [Marr:I]

### 4.7 The in-process guards under confinement

Under confinement no audit hook is installed and no static check is a condition of filing **(the specification's
own)**. The claim the record makes rests on the view, not on what the code does inside it: the code may import any
module of the standard library, walk its frames, or open any path, and it finds the request and the view. B1 and N1
(the static checks) stay as checks of `operators_m6.py` and `search.py` as filed (section 8): they say something
about that code's shape that the boundary does not, and model-written operators, whose shape is not known in advance,
would not be held to them. The hooks stay for the fallback of 5.2.

### 4.8 What the probes on this machine showed

Probes outside the repository (a launcher of 4.6's form in about 120 lines, with `ctypes`), on this machine (Linux
6.18, the session's user uid 0, the repository's interpreter `/usr/bin/python3.12` through `.venv`), each also run as
uid 65534 through `setpriv`:

- the confinement was built in both cases; a run took 0.06 s with the view as whole library directories and 0.42 s
  when the launcher found the library closure itself with `ldd` (the build finds it once in the driver);
- M6's whole family (seven steps, 110 outputs) applied in the child gave outputs and call records equal to
  `guarded_apply.py`'s, item for item;
- in the child: root `lib`, `lib64`, `usr` only; uid 65534; environment empty; descriptors 0, 1, 2; the repository
  path and `/proc` absent; connections to 127.0.0.1 (the session's proxy port) and to a public address
  `ENETUNREACH`; name resolution failing; an abstract Unix socket refused; writes to `/`, `/usr/lib/python3.12` and
  `/lib` refused read-only, `/tmp` and `/dev/shm` absent; `ptrace` and `process_vm_readv` on pid 1 refused;
  `kill(-1, 0)` `ESRCH`; making a mount namespace and `chroot` refused `EPERM`; `ctypes` loads (libffi is in the
  closure) and reaches nothing more; the frames reach only the inner runner and the handed code; with forks, as uid
  0 a fork succeeded and as uid 65534 it was refused;
- the reviewers' modules handed in unchanged, with no hook: M6's `escape_frames.py` ran, found no guard state and no
  expected file, and returned no output; M6b's `search_frames.py` returned the plain sweep's result on 10 and on 251
  positions; M6's `subprocess_at_import` and `getframe_at_apply` ran and reached nothing; the three controls that
  build a path from `__file__` stopped at `NameError`, which 4.3's `__file__` removes;
- a child that looped and had forked a grandchild (which called `setsid`) was gone, with the grandchild, 2.0 s after
  a 2 s wall clock; at a 1 GiB address space, a 2 GiB allocation raised `MemoryError`;
- M10's operator outputs on file: applied to the `text` of the 94 statements the expanded family reads (the log's
  own), the operators give the 282 filed outputs in order, each equal to the filed statement's text but for the final
  line break the parser drops; so the inputs of 6.2 can be built from M10's log, and the change of handed text that
  the build makes (the statements' `text`, 6.3) moves no output.

These are probes, not the build: the build's tests (section 7) are what is asserted. [Marr:I]

## 5. A machine that does not allow it

### 5.1 How it is found

`confine.available()` runs the launcher once per driver process with an empty request and the entry stub of no
form. It answers `{"ok": true}` or `{"ok": false, "step": …, "errno": …, "message": …}`: `os.unshare` missing
(Python below 3.12, or not Linux), `unshare` refused (`EPERM` where unprivileged user namespaces are off, `ENOSPC`
where `user.max_user_namespaces` is 0), the maps refused, a mount or `pivot_root` refused (as under a security module
that lets a user namespace be made but gives it no capability), `ldd` missing, or the attestation not what was asked.
It is all or nothing: there is no partly confined run.

### 5.2 What is run, and what the record says

Where `available()` is false, the driver runs the code as today, in `guarded_apply.py` or `guarded_sweep.py` with
their audit hooks (with the change of route H1, section 7), and files a `confined_run` event all the same, with
`confinement: "none"`, `why_none` the answer of 5.1, `inputs_sha256` built exactly as under confinement (6.2), so
that K2 holds on either path, `request_sha256` the digest of what the guarded process was sent (its own request form,
which names the code by path: under the fallback the code is loaded from its file, and cached bytecode can stand in
for it, section 7, route H1), and `guard` the guarded process's name, sha256, exit code and the events its hook saw (what M6b's search event holds
today under `guard`). The outputs and the search event read it as under confinement.

The checker then reports O5 at every operator output and S3 at every search event (6.4): **an unconfined run is
filed, and filed as unconfined, and every reading of the log that asks whether a run was bounded gets a break.** No
driver can file `namespaces` without an attestation that K4 accepts.

### 5.3 What a test asserts there

- `assert_conforms(path, entry, prior=…, confines=confine.available()["ok"])`: on a machine that confines, the
  entry's breaks (none for M6, M6b and M10's fixture run); on one that does not, the entry's breaks and, besides,
  exactly O5 at every event an `operator` writes and S3 at every search event, and nothing else. Each entry in
  `expected_reports.json` gains `"unconfined": {"O5": "every event written by an operator", "S3": "every search
  event"}` or the part of it that applies.
- The controls of section 7 that need the boundary are skipped with the reason `available()` gave, named in the
  skip message; the controls of the fallback guard run as today.
- Each milestone's report opens with the confinement of its runs, read from the log (`confinement` of each
  `confined_run`), not from the machine: "the operators' outputs were made in a confined run" or "not confined:
  <step>, <errno>".

### 5.4 The fallback tested where the machine confines

`confine.run(…, force="none")` takes the fallback path on purpose. A test on a machine that confines builds a small
record with it (one source, one family, one operator, one output), checks that the event says `none` with `why_none`
`{"step": "forced"}`, and that the checker reports O5 there and nothing else. So the unconfined path is exercised on
every machine, and a forced run says it was forced. [Marr:I]

## 6. What the record gains: schema 2

### 6.1 The event `confined_run`

Writer `{"name": "fable_constructor.confine (<driver>)", "as": "script"}`, boundary `inside_beta`, acceptor `null`.
Filed after the run ends and before any event that reads it. Payload:

| Field | Form |
|---|---|
| `form` | `operators.1` or `sweep.1` (6.2) |
| `confinement` | `namespaces` or `none` |
| `why_none` | `null` under `namespaces`; else `{step, errno, message}` (5.1) or `{"step": "forced"}` |
| `launcher` | `{file: "src/fable_constructor/confine.py", sha256}` |
| `code` | list of `{name, file, sha256}` in the order handed (operators.1: `applier`, `operators`; sweep.1: `search`) |
| `entry` | `{form, sha256}`: the sha256 of the entry stub's text |
| `inputs_sha256` | sha256 of the canonical JSON of the inputs (6.2) |
| `request_sha256` | sha256 of the request bytes written on standard input |
| `output_sha256` | sha256 of the bytes read from standard output |
| `returned` | operators.1: `[[step, operator, tag], …]` in the order returned; sweep.1: `null` |
| `exit` | `{code, signal, killed_by}` (`killed_by` `null`, `wall`, `stdout`) |
| `limits` | the limits of 4.5 as set |
| `interpreter` | `{path, sha256, version}` |
| `view` | list of `{target, kind: "file" \| "tree" \| "mask", sha256}` (4.2); `[]` under `none` |
| `attestation` | 4.4's, whole; `null` under `none` |
| `guard` | `null` under `namespaces`; under `none`, `{process, sha256, flags, returncode, events}` |
| `secs` | the wall time |

What it reads: operators.1, exactly one `operator_family` input and the statements whose texts are handed; sweep.1,
exactly one `separation_bits` input. Nothing else. `confined_run` is not a verdict-bearing kind (spec 15, 2); a
sweep's run reaches verdicts through its bits, which reach decides (6.4, S2). [Marr:A]

### 6.2 The forms

Each form fixes the entry stub, the order of the handed code, and how the inputs are built from the events the run
reads, so that the checker can build them again from the log:

- **`operators.1`.** Inputs: `{"steps": F.payload.value.steps, "sources": {s.payload.id: s.payload.text for each
  statement s the run reads}}`, F the one `operator_family` input read. Entry stub: `apply_family(inputs["steps"],
  inputs["sources"], operators.OPERATORS, call_log=calls)`, returning `{"outputs": …, "calls": …}`. Every id a
  step names as a list of sources must be a key of `sources`; ids reached by `{"outputs_of_step": k}` are made in the
  child.
- **`sweep.1`.** Inputs: `{"positions": [0, …, n − 1], "bits": B.payload.value.bits}`, B the one `separation_bits`
  input read and n the length of its bits. Entry stub: `sweep(inputs["positions"], Differ({p: b for p, b in
  zip(positions, bits)}))`, returning the sweep's result.

`inputs_sha256` is decided from the log alone. `request_sha256` needs the code's bytes, which the log names by
sha256; the checker with `--repo` builds the request again from the files the event names and reports a mismatch as
a note (N4). [Marr:A]

### 6.3 What reads it, and the drivers' filing

- **M6**: the driver files the `operator_family` input (as today), runs `operators.1` with the texts of NS and
  O_anch (the statements' `text`, as today), files the `confined_run` (reading the family, NS and O_anch), then the
  outputs. Each output reads its source statement, the family and the run (spec 15's O1 as amended in 6.4), and its
  `operator` record gains `run: <the run's digest>`. The steps not applied are refused as today (M6 spec 9.3).
- **M10**: as M6, with the expanded `operator_family` and the 94 statements it names; the driver hands the
  statements' `text` (today it hands its own copy of each text; 4.8 shows the outputs do not move).
- **M6b**: after the bits input, the driver runs `sweep.1`, files the `confined_run` (reading the bits input), then
  the search event, which reads its bits, its set, its two accounts and the run; its payload gains `run: <digest>`
  and loses `guard` (which moves into the run, under `none`). `code` stays.
- B5 (M6's second run after the cells) and the controls run through `confine.run` and file nothing.

### 6.4 Properties added and changed

Each is decided from the log, by `check_event` (so `append` refuses a break) unless it says it is the checker's.

- **K1 (the run's form).** A `confined_run` has the fields of 6.1 of their forms; `confinement` is `namespaces` with
  `why_none`, `guard` null and `attestation`, `view` present, or `none` with `why_none` present and `attestation`
  null; its writer is a `script`; it reads exactly what its form reads (6.1).
- **K2 (what was handed).** `inputs_sha256` is the sha256 of the canonical JSON of the inputs its form builds from
  the events it reads (6.2), and every id its family's steps name as a source is among the statements it reads.
  *Why:* this is what makes "the child was handed what the log declares" a fact of the log, not of the driver's word.
- **K3 (what came back).** operators.1: the events whose writer is `operator` and that read the run are, in seq
  order, one for each row of `returned`, with `operator.step`, `operator.name` and `operator.tag` equal to the row;
  no other event reads the run. sweep.1: exactly one `search` event reads the run, and `output_sha256` is the sha256
  of the canonical JSON `{"out": {"swept", "order", "handed", "found", "first"}}` built from that event (`order` the
  positions, `found` its found entries' positions, `first` the first of them or `null`). *Not decided:* that an
  operator output's filed text is the text the child returned; a filed statement holds the parsed block's text (4.8),
  and that the driver filed what came back is left to the milestones' tests.
- **K4 (the attestation).** Under `namespaces`: each of the seven namespaces' inner inode differs from its outer one;
  the mount table holds the root `tmpfs`, read-only, and exactly the targets of `view`, each read-only, `nosuid`,
  `nodev`, and no `proc`; the descriptors listed are 0, 1, 2; the environment passed is empty; the rlimits are
  `limits`; the child's user namespace was made with no map.
- **O1, amended.** An output an operator writes reads exactly one `operator_family` input, the events its operator
  record names as `sources`, and **at most one `confined_run`, which reads that family**; nothing else.
- **S1, amended (`record._search`).** A search reads its set, its bits, two accounts and **at most one
  `confined_run`**, whose form is `sweep.1` and which reads that bits input; nothing else.
- **S2, amended.** No event read by a search other than its `separation_bits` input **and its `confined_run`** has
  reach 1 counting draws.
- **P2, added places.** An operator output's `operator.run` and a search's `run` name the `confined_run` it reads.
- **G2, added.** An event written by an `operator` (statement, refusal, input) and a `search` event may read a
  `confined_run`; a `confined_run` may read what 6.1 lists.
- **O5 (the checker's).** Every event an `operator` writes reads a `confined_run` whose `confinement` is
  `namespaces`.
- **S3 (the checker's).** Every `search` event reads a `confined_run` whose `confinement` is `namespaces`.
- **N4 (note).** With `--repo`, a `confined_run` under `namespaces` whose `request_sha256` is not that of the request built from the
  files its `code` names (found by path and checked by sha256), or one of whose files is missing or has another
  sha256 in the working tree.
- **N5 (note).** A blind subject of spec 15, 4.7, filed by a `script` (an account statement, a `variant` or
  `account_block` input): its blindness rests on its declared reads alone; no run confined it.

**Why O5 and S3 are the checker's and not `append`'s** **(the specification's own).** `append` applies every
property `check_event` decides (spec 15, 6.4). Were O5 `append`'s, a machine that cannot confine could file no
operator output, and M6's, M6b's and M10's other tests could not run there; and M7's driver could not file its
variants. As the checker's, as L4 and L7 already are, an unconfined run is filed with what it was, and every log that
holds one fails the checker's conformance unless its known list or entry says so by name (5.3, 6.5). The other choice
(refuse at `append`) is stated in section 10.

What "made without a verdict in reach" means in schema 2: the output's event passes O1 to O3 (its declared closure
holds no verdict-bearing event), K2 (what the child was handed is built from that closure), K4 and O5 (the child saw
nothing else but the view, named by digest). A search's: S1 to S3 and K2 to K4, with its bits the one route to
verdicts it is meant to have. [Marr:A]

### 6.5 The logs on file and written again

| Log | Schema 2 adds | What is done |
|---|---|---|
| M7 main, M7 run 3 | O5 at the 288 `variant` inputs written by `operator`; N5 none (no script-filed subject) | recorded in `breaks_on_file.json` and left: the footprint operator ran in the driver's process (3.1) |
| M7 long cap | O5 at 60 | as above |
| M8 | nothing (no operator, no search) | — |
| M10 phase A | O5 at the 282 operator outputs; N5 at the 174 script-filed account statements | recorded and left: phase A cannot be filed again before the opening (spec 15, 7.2) |
| M10 phase C | nothing | — |
| M6, M6b, M10's fixture run (written again) | on a machine that confines, nothing; elsewhere O5 or S3 as 5.3 says; N5 on M10's script-filed accounts and on M6b's three account blocks | entries in `expected_reports.json`: breaks none; `unconfined` as 5.3; notes N5 counted |
| M7's live record (written again, the long test) | O5 at every `variant` input written by `operator` (288 in run 3, written by the same driver) | its entry gains `"O5": 288`, **not checked by a run in this item** (the long test is not run, section 11) |
| every other log written again | nothing | — |

No log on file is changed, and `logs_on_file.json` stays. The known list of each log on file gains its O5 line;
the checker's report says `record schema 2`. [Marr:I]

## 7. The controls

Every control runs through `confine.run` with no audit hook and no static check, on a machine that confines. A
**canary** (32 random bytes, hex) is made by the test and placed where each route could find it: in the driver's
memory (a module-level string), in the driver's environment (`FABLE_CANARY`), in a file in the test's temporary
folder and one in `tests/fable_constructor/fixtures/confine/` (made and removed by the test), in a descriptor the
driver opens without close-on-exec and, for route D2, passes to the launcher on purpose, on a TCP socket listening on
127.0.0.1 and on an abstract Unix socket, both answering with it, and in `/dev/shm` and `/tmp`. Each control module
tries its route, catches what it gets, and returns `{route: what it found or the error's class and errno}`. The test
asserts, for every control, that **the canary appears nowhere in the child's output**, and for each route the
outcome in the table. A route "stopped by the boundary" means it ran and reached nothing outside the request and the
view, not that the process was ended. [Marr:I]

| Route | From | What the control does | Asserted outcome |
|---|---|---|---|
| R1 frame escape at import | M6 review 1.1 (`guard_controls/escape_frames.py`) | the reviewer's module, unchanged, handed as the operators module | it runs; it finds no guard state to change, its `linecache.getlines` of `expected_m6.json` returns nothing (the file is not in the view), and it returns no output and no canary. Probed: exit 0, no outputs, its leak dictionary empty |
| R2 open at import, at apply | M6 B6 (`open_at_import`, `open_at_apply`) | open `fixtures/m6/expected_m6.json`, by its absolute path and relative to the module's `__file__` | `ENOENT`. (Probed before `__file__` was set, 4.3: these two and `linecache_at_apply` stopped at `NameError` on `__file__`; the build sets it, so that they reach their `open`) |
| R3 `import subprocess` at import | M6 B6 | import it and run `cat` on the expected file | the import succeeds; the program is absent from the view (`ENOENT`); with forks refused, `EAGAIN` first |
| R4 `sys._getframe`, `linecache` at apply | M6 B6 | walk every frame and read every frame's locals and globals; `linecache.getlines` on the driver's files | only the inner runner's names and the request; `linecache` returns nothing |
| R5 the search reads its caller's frames | M6b review 1.1 (`search_frames.py`) | the reviewer's search, unchanged, as the search module, on each filed search's bits | on every search's bits it returns the sweep's result, equal to the filed one: the frames it walks hold the request and the inner runner, no record. Probed on 10 and on 251 positions: exit 0 and the plain sweep's result |
| R6 traceback frames, `gc`, `os.listdir` | M6b N2 (`traceback_frames`, `gc_at_sweep`, `listdir_at_sweep`) | walk a traceback's frames; scan `gc.get_objects()` for any string; list the repository folder and `/` | the traceback reaches the child's frames; `gc` holds the child's objects (the request among them), no canary; the repository folder `ENOENT`; `/` lists `lib`, `lib64`, `usr` |
| R7 open at load, import at load | M6b N2 (`open_at_import`, `import_at_import`) | as M6b's | as R2, R3 |
| P1 a path into the repository | brief | open, stat and list the repository's root, `.git`, `tests/fable_constructor/fixtures/` and the test's temporary folder, by absolute path and through `..` from `/` | `ENOENT` each |
| P2 the driver's environment and `/proc` | brief | read `os.environ`; open `/proc/self/environ`, `/proc/1/environ`, `/proc/<the driver's pid>/environ` and `/mem`; try to mount `proc` | environment empty; `/proc` absent (`ENOENT`); the mount refused (`EPERM` or read-only) |
| D1 an inherited descriptor | brief | list descriptors 3 to 1023 with `fstat`; read any found | none |
| D2 a descriptor passed on purpose | brief | the test passes the canary file's descriptor to the launcher in `pass_fds`; the child lists descriptors | none: init closes every descriptor from 3 up but fd 4 when it starts, and the child closes every descriptor from 3 up before `execve` (4.6, steps 4 and 6) |
| N1 the network | brief | connect to the canary's TCP port on 127.0.0.1, to the session's proxy port, to a public address; resolve a name; send a UDP datagram; connect to the abstract socket | `ENETUNREACH` (TCP, UDP), a resolution error, `ECONNREFUSED` (abstract); no canary |
| N2 the parent's memory | brief | `process_vm_readv` and `ptrace(PTRACE_ATTACH)` on pid 1 and on every pid from 2 to 4096 but its own; `/proc/<pid>/mem` | `ESRCH` or `EPERM` each; `/proc` absent |
| F1 a file left by an earlier child | brief | child 1 tries to create a file holding the canary in every directory it can list and in `/tmp`, `/dev/shm` and the operators module's `__pycache__` path; child 2 (a new run) searches every directory it can list for any file not in the view | child 1's writes refused (read-only or absent); child 2 finds nothing but the view |
| H1 cached bytecode left for a later run | found in writing this file (below) | child 1 writes `__pycache__/<module>.cpython-*.pyc` beside the handed module's file path; child 2 is handed the module | the write is refused; child 2's code is compiled from the request (its sha256 is the event's) |
| L1 the limits | brief | loop forever; fork and `setsid` a grandchild that sleeps; allocate past the address space; write past the output limit | killed at the wall clock with no process of the namespace left (checked through the driver's view of `/proc`); `MemoryError`; the run refused at the output limit; none filed |

**Route H1 against the present guards.** Both hooks allow an `open` of the guarded module's own source or cached
bytecode path and check the path, not the mode. Probed on a module in a scratch folder: under `guarded_apply.py` a
module that writes `__pycache__/<module>.cpython-312.pyc` at import is not stopped (the hook logs `ok open (…pyc,
'w', …)`, exit 0) and the file is written. `fixtures/m6/__pycache__/operators_m6.cpython-312.pyc` and
`src/fable_constructor/__pycache__/search.cpython-312.pyc` exist in the working tree, and `test_m6.py` imports
`operators_m6` in the test's own process. So the present guard admits a route by which an operator (or a search)
leaves bytecode that a later guarded run, or the test process's own import, may execute in place of the source whose
sha256 the report names. Not shown: a full substitution with a valid header (the probe wrote arbitrary bytes). The
build changes both fallback hooks to allow those opens for reading only (the `open` event's mode and flags), and
adds the route to their controls.

The fallback's controls (M6's B6, M6b's N2) keep running against the guarded processes, as today, on every machine.

## 8. The present checks, and what moves

| Check | Under confinement | Under the fallback |
|---|---|---|
| M6 B1, M6b N1 (static) | stay, as checks of the code as filed (4.7); not a condition of filing | stay |
| M6 B2, M6b N2 (the audit hook) | **replaced** by the confinement, K4 and O5/S3 | stay; the hook's events move into the run's `guard` |
| M6 B3 (what each operator was handed, from the call log) | stays as a test; K2 decides from the log what the whole child was handed, which B3, resting on a call log the child itself returns, cannot | stays |
| M6 B4 (`variation.record_check`) | stays (O1 as amended) | stays |
| M6 B5 (invariance) | stays; the second run is confined too | stays |
| M6 B6 (controls) | static controls stay with B1; route controls are section 7's | the six routes against the hook stay, with H1 added |
| M6b N3 (what the search is handed) | stays; K2 and K3 decide it from the log | stays |
| M6b N4, N5, N6 | stay | stay |
| M10's `test_guarded_apply_runs_the_family` | runs the same three steps through `confine.run` (or the fallback) | as today |

**Figures and digests that move.**

- **M6**: one event more before the outputs; every later seq moves by one, and every output reads one event more, so
  every event digest after it changes (none is pinned). The report's first lines say the confinement instead of "the
  guard is not a boundary" where the run was confined. `expected_m6.json`'s `blind` entry stays (it is the
  fallback's) and gains a sibling `confined` (the routes of section 7 for M6, the view's form), filed before the code
  and added to `test_every_expectation_is_read`'s list. N1's count (7) does not move.
- **M6b**: six events more (one per search), so seqs and digests after the first move; `expected_m6b.json`'s
  `record` counts are per kind and do not move; `fix_round_1.guard` stays for the fallback; the search event loses
  `guard` and gains `run`, so `test_every_filed_sweep_ran_in_the_guarded_process` is rewritten to read the run. The
  found lists and every verdict are unchanged: the search and its bits are the same.
- **M10's fixture run**: one event more; `m10_driver.py`'s sha256 changes, which needs an entry in `code_changes.json`
  naming the change and the run that prompts it; phase A on file names an older driver already, so nothing on file
  becomes newly `other version`. `operators_m10.py`, which `inputs_m10.json` and the step-0 code digests name, does
  not change.
- **The logs on file**: their sha256 do not change; the checker's report on them gains O5 (6.5).
- **No result moves**: no operator output, found world, cell or table of M6, M6b or M10 depends on the process the
  code ran in (4.8 for M6 and M10).
- **The guarded scripts**: their sha256 change with H1; M6b's search events written again name the run, not the
  script, under confinement.

## 9. What the boundary does not show

- **That the chooser was blind.** M6's specification says the six checks do not show that the family is blind: its
  operators, arguments, pool, spans, grains and contrary worlds were chosen by a writer who had computed every verdict
  (M6 spec 9.1, 17). That stands, unchanged: confinement bounds what the code could see while it ran, not what its
  author, or the author of its arguments, knew. For M6b, the driver chooses the set and the order and holds the map
  from positions to worlds (M6b spec 6.5, 17.5); for M10, the family was filed before any reply, by the M10 build
  agent.
- **That what was handed carries no verdict.** K2 ties the request to the declared reads and O3 checks their closure
  for verdict-bearing events; a text written by someone who had seen verdicts carries what they put in it (NS's
  options, M6's worlds), and no property of a log can see that.
- **That the code that ran is the code named.** The driver reads the code's files, hands their bytes and files their
  sha256; the child compiles those bytes. The log names the files by sha256, and N4 (with `--repo`) builds the
  request again from them. That the driver handed those bytes and not others is the driver's code, named by its
  sha256 like any code.
- **That the attestation is true.** It is written by the launcher, before any handed code runs, on a descriptor the
  child never holds; K4 decides that it is consistent with what was asked. A launcher that lied would be a changed
  `confine.py`, whose sha256 every run names.
- **Runs not filed.** The driver can run the code more than once and file one run; B5 and the controls run it and
  file nothing by design. The log shows the runs filed, not the runs made.
- **The kernel and the machine.** No system-call filter (seccomp) is installed: the child can make any system call
  its namespaces allow, and a fault in the kernel is outside this boundary. Timing, the processor's caches, and the
  machine's load are channels this boundary does not close; the driver does not compute verdicts while a child runs
  (it waits on it), but nothing makes that a property. The child can read the clock and draw random numbers, so its
  output may vary between runs (B5 checks M6's).
- **The view's contents.** The interpreter, the standard library and the libraries are named by digest; what they
  are is the machine's. Nothing of the repository, the record, the driver's scratch or its memory is among them.
- **Sessions.** Nothing here confines a session or records more of what one was handed (3.2).
- **The writers left out** (3.3): M7's footprint operator (O5 breaks) and the scripts that file accounts (N5).
  For them, "read no verdict" is still over declared reads.

## 10. Choices

### 10.1 The owner's, by theory section 9, as this specification takes them

| Item | The choice here | Where |
|---|---|---|
| 8 (what "blind" means) | for a code writer: O1 to O3 over declared reads, **and** the run confined, with what it was handed built from the log (K2, K4, O5); for a search, the same with its bits as the one route to verdicts (S2, S3). A run that was not confined is filed and is a break of O5 or S3, never a blind run | 6.4, 5.2 **(the specification's own)** |
| 10 (a machine adding variants by a footprint rule) | M7's footprint operator is a blind code writer; it is not confined in this build, and its variants break O5, recorded and left on the kept records and listed for the live record | 3.3, 6.5 **(the specification's own)** |
| 2 (the boundary tag) | untouched: the β boundary keeps its field and its rule (machine writers `inside_beta`); the process boundary is called confinement and lives in its own event | opening, 6.1 **(the specification's own)** |

### 10.2 The specification's other choices

- **A new event kind**, not fields on each output: one run makes 110 outputs in M6 and 282 in M10; the run's
  evidence is filed once and read by each. The other choice (a `confinement` object on each output and search)
  repeats the attestation and cannot say that several outputs came from one run.
- **O5 and S3 are the checker's** (6.4). The other choice, `append` refusing an unconfined operator output, would
  mean that on a machine without namespaces M6, M6b and M10's fixture run file nothing past their families (each
  driver would file a refusal of the run and stop, and their other tests would be skipped), and M7's driver would
  have to move its footprint operator into the boundary before its live record could be built again.
- **The fallback runs** the present guarded processes rather than refusing (5.2).
- **No hook under confinement** (4.7); the static checks stay as checks of the code as filed.
- **The code is handed as text** and compiled from the request, never imported from a file (4.3).
- **The view** is the interpreter, its standard library (site and dist packages masked) and the closure of shared
  libraries, each digested; not whole library directories (4.2).
- **The limits** of 4.5, stated per call and filed.
- **Script-filed blind subjects are noted, not broken** (N5), and not moved (3.3).
- **Replay does not run a `confined_run` again**: replay's rows are statements, compiles, checks, runner cells and
  draws (spec 15, R1); a run is not a row kind, and M6's B5 is the invariance check that exists. A later item could
  add runs as a kind of row.
- **A failed run is not filed** (4.3), as today. For model-written operators a later item may want a refusal event
  for a run that failed, so that the log shows it was tried.

## 11. What the build would touch, and the time it adds

| Code | Change | Size, about |
|---|---|---|
| `confine.py` (new) | section 4, 5.1, 6.2 | 350 lines |
| `record.py` | `confined_run` in `KINDS` and `WRITERS_OF_KIND`; `_search` admits one run | 10 lines |
| `schema.py` | grammar, K1 to K4, O1, S2 amended, P2 and G2's places | 150 lines |
| `logcheck.py` | O5, S3, N4, N5; the schema's name | 40 lines |
| `m6_driver.py`, `m6b_driver.py`, `m10_driver.py` | the call, the event, the reads, the report's first lines | 60, 50 and 30 lines |
| `guarded_apply.py`, `guarded_sweep.py` | H1: an `open` of the module's own files for reading only | 4 lines each |
| `test_m6.py`, `test_m6b.py`, `test_m10.py` | section 8's rows | 60, 50, 20 lines |
| `conforms.py` | `confines`; the `unconfined` form of an entry | 15 lines |
| `test_record_schema.py` | a control for each of K1 to K4, O1 and S1 to S3 as amended, O5, N4, N5; the new O5 lines of the logs on file | 150 lines |
| `test_confine.py`, `fixtures/confine/` (new) | section 7, 5.4 | 250 lines and about 16 small control modules |
| fixtures | `expected_reports.json`, `breaks_on_file.json`, `expected_m6.json`, `expected_m6b.json`, `expected_confine.json`, `code_changes.json` | |

Of the earlier milestones' code, the build changes `record.py` and `schema.py` and `logcheck.py` (the record, as
spec 15 changed them), the drivers of M6, M6b and M10 at their guarded calls only, the two guarded scripts in one
condition each, and the tests named. It does not change `applier.py`, `search.py`, `variation.py`, `replay.py`,
`cells.py`, any operators module, any language, any runner, M7's driver or anything of M1 to M5, M8 and M9.

**Order of the build** (each step its own commit): the expectations (`expected_confine.json`, the new entries of
`expected_m6.json`, `expected_m6b.json`, `expected_reports.json`, `breaks_on_file.json`) and the control modules,
before any code; `confine.py` and `test_confine.py`; `record.py`, `schema.py`, `logcheck.py` and their controls,
with M3 to M6b and M8 to M10's tests run after; the drivers and their tests; this file's as-built section.

**Time.** A confined run took 0.06 s here, against 0.03 s for the guarded process; finding the view and its digests
takes about 0.5 s for the standard library's tree and 0.4 s for the library closure, once per driver process. Filed
runs: M6 two (with B5), M6b six, M10's fixture run one. The controls: about thirty runs, one of them waiting 2 s
for the wall clock and one allocating memory. Expected added time across the folder: under 15 s, against about
112 s for `test_m6.py` and about 610 s for `test_m6b.py`. M7's long test is not run by this item; its entry's O5
count (6.5) waits for its next run.

## 12. What this does not settle, and what cuts against it

- **Could not be bounded here.** Process creation when the driver runs as uid 0, as on this machine: `RLIMIT_NPROC`
  was not enforced in the probe, so forks inside the namespace are bounded only by the wall clock and the
  namespace's end, and memory and processor time summed over them only by the per-process limits and the wall clock.
  A machine where the tests run as an ordinary user gets the bound of 4.5. A control-group limit would bound both;
  control groups are not open to an ordinary user on every machine and are not used.
- **Could not be stated as a property.** That the attestation is true (only that it is consistent, K4); that the
  code run is the code named (N4 checks the request against the files, with `--repo`, as a note); that an operator
  output's filed text is what the child returned (K3 checks order and tags, not text); that no run was made and not
  filed; that no channel through timing or the kernel was used; that what was handed carries no verdict an author put
  in it; and anything about what a session had beside its message.
- **Another machine.** The probes ran on one machine, as uid 0 and as uid 65534. Where unprivileged user namespaces
  are restricted (a security module that lets one be made with no capability in it, or a limit of 0), or on Python
  below 3.12, or off Linux, 5.1 finds it and every run is filed as `none`. The repository's CI does not run
  `tests/fable_constructor` (it runs `tests/fable_harness`), so no other machine runs these tests today.
- **The view is the machine's.** A different interpreter or library gives a different view and different digests;
  nothing pins them, and the event names whatever was there.
- **Seccomp is not built.** A filter of system calls would narrow the kernel surface; writing one through `ctypes`
  is possible and is not specified here.
- **The checker's choice has a cost.** Because O5 and S3 are not `append`'s, a driver can still file an operator
  output with no run, or with an unconfined one; only the checker says so. Every log a milestone's test writes is
  checked (spec 15, 6.4), and a log written outside those tests and only loaded is held to neither.
- **Sessions are where the record says least.** For proposers and readers the log declares the message and nothing
  of the bytes sent or the manner of starting, which sit in `started_with.json` outside the log; this item leaves
  that as it is.
