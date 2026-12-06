# Personal plugin operations

The repository is the portable source. Edit skills/prompts here, then rebuild the
OpenAI target; do not edit installed caches. Account-specific state lives under
`~/.local/share/agent-skills/migrations/2026-12-06-codex-cloud/`, not in Git.

## Build and update

```sh
uv run --script scripts/build_skill_packages.py adapters/openai/packages.yaml \
  --output ~/.local/share/agent-skills/build/openai \
  --private-learning ~/.config/agent-skills/private/learning
scripts/test-skill-packages.sh
scripts/test-adapters.sh ~/.agents
scripts/sync-adapters.sh --check --target codex
```

Increment the package version for a new release. Keep an account-only upload
overlay outside the repository: preserve current cloud-added `author`,
`interface.developerName`, and any existing compatibility-manifest presentation,
updating both manifest versions together. Rebuilding the portable manifest alone
can replace that presentation with generic defaults on update. Compare the final
upload to the generated source and allow only these explicit account fields.

Use the existing backend plugin
IDs in local `cloud.json`, inspect the current release, then call Plugin Creator's
`update_plugin` with that release as `expected_release_id`. Updates overlay files:
compare old/new inventories and explicitly delete obsolete paths. Read back the
complete release and compare authored bytes; account author metadata and a legacy
compatibility manifest may be injected by the service. Never repeat creation on
an uncertain outcome; inspect the saved identities/account first.

Creation installed these two personal plugins in the account. Verify installation
separately. On Codex 0.155.1, the native app-server exposes the relevant operations:

1. `initialize` with clientInfo, then the `initialized` notification.
2. `plugin/list` with `marketplaceKinds: ["created-by-me-remote"]` and
   `forceRefetch: true`; retain its exact `remotePluginId` and local `id`.
3. If installation is needed, `plugin/install` with the backend ID as `pluginName`
   and `remoteMarketplaceName: "created-by-me-remote"`. A friendly-name install
   failed for private plugins in this version.
4. `plugin/reconcile`, then `skills/list` with the real cwd and `forceReload: true`.
   Check failed IDs, materializations, skill errors, enabled state, and exact paths.

Recheck the installed protocol on upgrades with
`codex app-server generate-json-schema --out <temporary-directory>`. This is a
versioned procedure, not a promise that every client has the same API. Creating
or listing a plugin alone does not establish that its skill files are loaded.

## Plugin and standalone source selection

The persistent choice is **plugin mode**: 38 canonical-path exclusions, both
remote plugins active. Other harnesses still discover the canonical source.
Automatic Claude imports remain off; vendor updates must be selected explicitly.

For a temporary CLI standalone session, the tested override is `skills.config`
containing the 38 canonical paths with `enabled=true` and the 38 current installed
plugin skill paths with `enabled=false`. The verified rule array is saved locally
as `standalone-tested-overrides.json`. Resolve current plugin paths after every
release; do not reuse a versioned cache path blindly. Pass the equivalent TOML
array through `codex -c 'skills.config=[...]'` or a deliberately selected config
profile. Preserve any unrelated skill rules when constructing the override.

Do **not** rely on local `plugins."name@created-by-me-remote".enabled=false`:
the experiment left all remote skills active. Exact-path skill suppression was
verified instead. No persistent standalone profile or extra skill directory was
installed. The default configuration remains plugin mode after the experiment.

IDE support has not been live-tested. If selecting standalone persistently for
IDE, change only the recorded exact-path entries and suppress the current plugin
paths too; reverse only those changes to restore plugin mode. This is a global
source choice unless the particular client is proven to honor a separate profile.
It is not automatic simultaneous plugin/IDE selection.

## Recovery

The local migration directory contains `baseline.json`, `cutover-settings.json`,
`uninstall-results.json`, original packages, original hashes, preserved native
roles/prompts/configuration, and the retired snapshot. Keep this directory private.

The supported package recovery flow was exercised with Oracle:

```sh
codex plugin marketplace add ~/.local/share/agent-skills/migrations/2026-12-06-codex-cloud --json
codex plugin add oracle@kalambet-recovery --json
```

For an actual rollback, reinstall only required backed-up packages using their
names from the local recovery marketplace. Restore their recorded enabled states;
select one source to prevent overlap with the new plugins. Restore only this
migration's skill-path rules, rather than overwriting the whole current config.
Recover the synced snapshot or prompt wrappers only when their original paths
are still absent or unchanged. The ownership manifest must match restored files.
Do not overwrite newer work or copy files directly into a managed cache.

The recovery test install and marketplace registration were removed after proof;
backup files remain. Re-enabling automatic imports can recreate all old copies.
The service's private plugins need not be deleted to roll back local discovery.
