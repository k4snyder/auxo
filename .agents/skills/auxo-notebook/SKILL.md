---
name: auxo-notebook
description: Create, explain, repair or verify a Jupyter notebook (.ipynb) for repeatable data analysis in Python.
---

# Notebook · Make the next run work

Deliver an actual notebook when files are available. In text-only chat provide short, ordered Markdown and Python cells that can be pasted into a fresh notebook. Label a proposed notebook unexecuted if you could not run it. Keep output cells empty until execution. If Jupyter is missing, still provide a valid unexecuted notebook when possible.

1. Open with the user's question, what to change next time and the inputs needed. Identify the working directory. Use a single parameters cell with relative paths and seeds. List the interpreter and required packages. Keep installation separate.
2. Load raw data once. Keep originals unchanged. Validate required columns, key uniqueness where intended, types and units before analysis. Show counts, blanks and exclusions without exposing sensitive rows.
3. Use small functions for transformations. Preserve intermediate counts. Test a tiny example with a known result, then reconcile the real calculation independently. Give each plot or table a short interpretation.
4. Finish with the decision, main limitation and rerun instructions. Avoid hidden state, machine paths, embedded credentials, widget-only results and unnecessary output. Protect existing files.

Inspect any supplied notebook for code or commands that access the network, execute shell commands or write files before running it. Review indirect imports too. Execute trusted cells top to bottom in a fresh kernel. With Jupyter and nbconvert installed, from a safe working folder, use a new output name.

```sh
jupyter nbconvert --to notebook --execute analysis.ipynb --output checked.ipynb --ExecutePreprocessor.timeout=120
```

Inspect the saved result and key numbers. Verify that changing one input changes the right result. If execution fails, name the first failed step, preserve the original, fix the cause if possible and rerun from the beginning.
