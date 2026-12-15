# CLI setup

Use an existing `belt` installation when available.
The upstream setup guide lists this Node.js entrypoint:

```bash
npx @inferencesh/belt --help
```

For a persistent CLI installation, use the provider's supported setup method for the current platform.
After setup, the user can authenticate with `belt login`.
Do not print credentials or include them in project files.

Source: [pinned CLI setup guide](https://github.com/beltsh/superpowers/blob/ca81c95c6d8ec8cf99ba5114a38b89090bcf75f9/cli-install.md).
This skill bundles no executable and requires no additional platform skill.
