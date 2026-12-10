# Changelog

Record changes under **Unreleased** as you work. The **Commit message** block contains the message for the next commit. Update it for each commit and keep the release notes until the release.

For a release, move the notes from **Unreleased** into a new section named after the version. Keep **Commit message** under **Unreleased** and update it for the release commit. Tag that commit with the version prefixed by `v`, for example `git tag -a v0.1.1 -m "Release v0.1.1"`. Push the commit and its tag to publish the version.

## Unreleased

- Added a changelog and documented how to record commits and tag releases.
- Removed release numbers from the project context and master prompt headings.

### Commit message

```text
docs: establish version tracking

Record the initial project snapshot and document the release process.
Remove release numbers from the project context and master prompt.
```

## 0.1.0

- Established the research assignment, project context, and initial architecture decisions.
- Added the draft master prompt and country-parameterized research configuration.
- Added reconstructed architecture discussion summaries in Russian and Estonian.
