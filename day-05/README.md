# Day 5: Async and await

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day5.png)

> How: open Day 5 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day5.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Network calls return a Future
- await waits without freezing the screen
- Try a 500 again, stop at 404

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-flutter-mobile` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-flutter-mobile.git` (first time only), then `%cd cbc-internship-flutter-mobile` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-05` (it is fine if it is already there).
3. Make the file `day-05/async_load.dart`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-05/async_load.dart =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-05/async_load.dart`. Colab: start a new cell with the line `%%writefile day-05/async_load.dart`, paste the script under it and run the cell.
4. Make the file `day-05/run.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-05/run.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-05/run.py`. Colab: start a new cell with the line `%%writefile day-05/run.py`, paste the script under it and run the cell.
5. Run it from the repo folder: `python day-05/run.py`. Colab: `!python day-05/run.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day5.png`.
7. Open your repo in GitHub Codespaces or VS Code and pull the latest starter files (`git pull`).
8. Make day-05/async_load.dart and day-05/run.py, then run: `python day-05/run.py`
9. Show how long the loading took.
10. Finish `day-05/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day5.png` and add the line `![output](output_day5.png)`.
11. Save it on GitHub: `git add .` then `git commit -m "Day 5: Async and await"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
12. Open https://github.com/<your-username>/cbc-internship-flutter-mobile/tree/main/day-05 and check your files are there. Copy that address, paste it in the Day 5 box below and press Send. Day 6 opens at once.
13. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-flutter-mobile` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Load all bookings from a flaky API.

## Run
```
python day-05/run.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
