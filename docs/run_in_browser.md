# Run the project from a web browser

The GitHub website is suitable for browsing and editing source files. To execute Python and launch the dashboard without installing software on your computer, use a cloud development environment such as GitHub Codespaces (if enabled for your account/repository).

## GitHub Codespaces

1. Open the repository on GitHub.
2. Select **Code** → **Codespaces**.
3. Select **Create codespace on main** (or the repository's default branch).
4. Wait for the browser-based VS Code environment to load.
5. Open the terminal in Codespaces and run:

   ```bash
   pip install -r requirements.txt
   pip install -e .
   python scripts/generate_data.py
   python scripts/train_model.py
   ```

6. Start the dashboard:

   ```bash
   streamlit run app.py --server.address 0.0.0.0
   ```

7. When Codespaces detects the forwarded Streamlit port (8501), open the forwarded port in the browser.

If Codespaces is unavailable on your account, you can still inspect and edit the files on GitHub, but running Python requires a local Python environment or another supported cloud IDE.

## Important

The generated CSV and trained model are local runtime artifacts and are intentionally ignored by Git. Re-run the generation and training commands in a fresh environment. Do not add private experimental data to a public repository without written institutional approval.
