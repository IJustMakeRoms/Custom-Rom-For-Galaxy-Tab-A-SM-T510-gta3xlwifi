# Pinned manifest structural validation

Date: 2026-12-26

Source audited: `manifests/upstream-lineage-21-pinned.xml`, copied from the upstream `oddhap/android_build_samsung_gta3xlwifi` repository, branch `lineage-21.0-arm64`.

## Static results

The manifest was parsed using its root-level `default` values and all project opening tags, including the ten project entries that use child elements rather than self-closing XML tags.

| Check | Result |
|---|---:|
| Project entries | 1,430 |
| Unique checkout paths | 1,430 |
| Duplicate checkout paths | 0 |
| Projects with a 40-character hexadecimal commit pin | 1,430 |
| Projects with missing names, paths or resolvable remotes | 0 |
| Declared remote definitions | 11 |
| Remotes actually used by project entries | 2 |
| Entries inheriting the default GitHub remote | 287 |
| Entries using the AOSP remote | 1,143 |

The root-level default is remote `github` and revision `refs/heads/lineage-21.0`. Every project entry overrides/inherits a resolved revision that is a 40-character commit SHA. Ten projects omit an explicit `path`; repo-style path fallback to the project name was applied when checking uniqueness.

## Interpretation and remaining work

These checks establish internal manifest structure and pin formatting. They do **not** establish that all 1,430 remote repositories are currently reachable, that every commit is still fetchable, that Git LFS objects are available, or that the source set builds.

The manifest declares 11 remotes, but the audited project entries use only `github` and `aosp`. The other named remotes are currently unused by project entries in this file.

Next validation should resolve actual fetch URLs for the two used remotes and check a representative and then complete set of repository/commit pairs through GitHub and Android source hosting. That validation must respect API/rate limits and report any inaccessible or moved source without silently substituting a different branch or commit.

This is a static audit only. It does not sync source, download firmware, build, sign, flash, or enable the NiagaraOS ROM workflow.
