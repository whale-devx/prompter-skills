# Package security and attribution review

Reviewed on 30 November 2026 against `fb4bdb49a76bc91ce3f5069ef398ef4887db8b52` and the package license addition documented below.

## Files and trust boundary

The installed skill contains Markdown instructions and one optional Markdown reference. It declares no executable hook, shell command, credential, external service or runtime package dependency. Node and the Skills CLI are used by the documented installation method. Python and the optional Agent Skills reference validator are development tools.

The host supplies the model, context, available tools and permission enforcement. The skill asks for relevant authorized read-only context, treats retrieved material as data, and requires a scoped decision before consequential dispatch. A generated prompt can carry user data to a new recipient. Review its inputs, destination and approval boundary before handoff. The Codex trial exercised a quoted external instruction and publication restrictions in synthetic examples. Its small sample does not establish a general safety rate. [Behavior evidence](../evals/2026-11-30-codex.md)

## License and provenance

The repository [MIT license](../LICENSE) names whale-dev as the copyright holder. A verbatim copy now ships in [the skill directory](../skills/prompter/LICENSE), so users who install only the skill receive the notice. Keep both files in sync when updating the notice.

The [research synthesis](RESEARCH.md) identifies the projects and specification that informed the design. Package inspection found the Prompter instructions, a discovery guide and the license. The package contains no vendored dependency tree or third-party skill. The evaluation records and development scripts stay outside the installed directory.
