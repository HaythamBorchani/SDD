# methodology-templates Specification

## Purpose

Package every documented spec-driven methodology as data that anyone can install into their own repository
at a pinned upstream version, with a ready-to-paste prompt for each phase of the method.

## Requirements

### Requirement: One folder per methodology

The repository SHALL hold one folder for each methodology that has a dossier. The folder SHALL describe the
method as data: upstream source, pinned version or commit, licence, prerequisites, install steps, and the
ordered phases with their prompt and human gate. It SHALL also hold a prompt sheet.

#### Scenario: Every dossier method is packaged

- **WHEN** the list of dossier methods is compared with the methodology folders
- **THEN** every dossier method has a folder with the same id, a valid description and a prompt sheet

#### Scenario: A description is malformed

- **WHEN** a methodology description lacks a required field, uses an unknown install step type, or names a
  template file that does not exist
- **THEN** validation reports the methodology and the problem, and the install command refuses to use it

### Requirement: Install a methodology into a target repository

The install command SHALL take a methodology id and a target folder, and set the method up there for the
chosen agent (Claude Code by default, or OpenCode). It SHALL run upstream installers or fetch upstream files
at the pinned ref, copy authored template files, and print the next step to take.

#### Scenario: Install an authored template

- **WHEN** the user installs a method whose files are all authored in this repository into an empty folder
- **THEN** the folder contains the method's rules file, commands and templates, and the command prints the
  first prompt to use

#### Scenario: Install for OpenCode

- **WHEN** the user installs the same method with the OpenCode agent option
- **THEN** rules, commands and skills land in the locations OpenCode reads, instead of the Claude Code ones

#### Scenario: Fetch upstream files at the pinned ref

- **WHEN** a method's install step fetches files from an upstream git repository
- **THEN** the files come from the pinned ref, whatever the repository's latest commit is, and only the listed
  paths are copied

#### Scenario: Unknown methodology

- **WHEN** the user names a methodology id that does not exist
- **THEN** the command fails and lists the available ids

### Requirement: Plan before writing

The install command SHALL check every prerequisite and work out every file it would write before changing the
target. A dry-run option SHALL print the plan and change nothing.

#### Scenario: Dry run

- **WHEN** the user runs the install with the dry-run option
- **THEN** the command prints each step and file it would create, and the target folder is unchanged

#### Scenario: Missing prerequisite

- **WHEN** a tool that a method needs is not installed
- **THEN** the command fails before writing anything, naming the missing tool and how to install it

### Requirement: Never overwrite silently

The install command SHALL refuse to overwrite an existing file in the target unless the user passes a force
option. A refused install SHALL write nothing.

#### Scenario: Conflict without force

- **WHEN** a file the method would copy already exists in the target
- **THEN** the command lists the conflicting files, fails, and leaves the target unchanged

#### Scenario: Conflict with force

- **WHEN** the same install is run with the force option
- **THEN** the existing files are replaced and the install completes

### Requirement: Prompt sheet for each methodology

Each methodology's prompt sheet SHALL give, for every phase in order, a prompt to paste, what the phase
produces, and what the human checks before the next phase. It SHALL also give the install command and link
the dossier.

#### Scenario: Phases match the description

- **WHEN** a methodology's prompt sheet is compared with the phases in its description
- **THEN** every described phase has a section in the prompt sheet
