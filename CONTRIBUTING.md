# Contributing

1. Follow the build instructions in README.md using a fresh Python 3.14 environment.
2. Change the master geometry in src/design.py and run python build.py Regular first. The initial 90-unit stem, 80-unit horizontal stroke and 12-unit overshoot anchor the system. Use the six-unit grid for proportion and adjust curves optically.
3. Compare the title, mixed case, critical pairs and figures. Check 16, 20 and 44 px and a large display size. Describe any intentional changes to spacing and counter shape.
4. Rebuild all cuts, run the tests, regenerate UFO exports and website assets. An export will overwrite the UFO snapshot with the same name. Keep external edits in a separate directory and port them to the Python source.
5. Run FontBakery as described in TOOLS.md. Include before and after proofs and updated QA results with a change.

Use original outlines. Document the provenance and license of any new dependencies. Keep the OFL and copyright notice with redistributed font files. Avoid committing local environments or credentials.
