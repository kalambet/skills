# Codex and ChatGPT execution

Use the tools advertised by the current session. A plugin supplies instructions
and resources; it does not supply missing filesystem, shell, connector, network,
or delegation permissions. Read the complete selected skill and linked resources
before acting. Do not assume a native agent's statement that a skill is loaded
is evidence that its current version was read.

When a workflow calls for a specialist, resolve its linked role brief and named
companion skills. Prefer the corresponding native role when available. Otherwise
supply the role brief to an independent generic subagent. In Codex sessions with
native collaboration tools, use spawn, message, follow-up, and wait operations as
documented by that session. Other ChatGPT surfaces may expose different tools;
never invent an unavailable tool call or agent type.

Keep the same participant for later rounds that require its context. Start a cold
reviewer without the design discussion. Stage work within available concurrency,
and keep changes owned by each builder explicit. If independent delegation is
unavailable, state the limitation and provide only the individual assistance the
user requested; do not label sequential personas as independent review.

Role-level read-only language is a behavioral constraint. Use actual restricted
tools/sandboxes where available, and do not claim enforced isolation without
evidence. Inherit the session's model selection unless the user requests otherwise.

Resolve repositories and document sources through available local files or
connected sources. Never assume ~/.agents, a plugin cache path, an author's home
directory, Xcode, real Ansible hosts, or a personal vault exists in the cloud.
Do not claim execution, persistence, independent review, or deployment when only
instructions or source material were available.

For duplicated skill names during migration, select this plugin's qualified
identity and returned resource paths. After migration, use the installed package
as the authoritative source. Repository approval requirements and user permission
boundaries still apply.
