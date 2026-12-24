# lc0 Python bindings

Builds of lc0's Python bindings (the `lczero` module) from the official lc0 source, unmodified, for Linux and Windows.
[trainingdata-tool](https://github.com/CallOn84/trainingdata-tool) uses them to annotate games with an lc0 net.

Download them from the [Releases page](https://github.com/CallOn84/lc0/releases). Each release says how to use it.

`.github/workflows/lc0-bindings.yml` builds them. It runs every Monday and publishes a release when lc0 has a new
version. To build a given version by hand, start the workflow from the Actions tab.
