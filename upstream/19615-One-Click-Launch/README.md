# A simple way to automitize running Genshin Impact with 3dmigoto mod launcher.

1. In genshin.bat change path to **mod** folder and **genshin** folder (open this file with text editor, f.e. notepad)
2. To make an executable, run iexpress as an **administrator** (simply type it in windows search)

   ![image](https://github.com/user-attachments/assets/44a4baba-6469-408a-ac7d-9d2a3d0bc6b2)

3. In iexpress:
   1. "Create new Self Extraction Directive file" -> Next
   2. "Extract files and run an installation command" -> Next
   3. Any name, f.e. "Genshin Mods" -> Next
   4. "no prompt" -> Next
   5. Do not display a licencse -> Next
   6. Add -> find a **genshin.bat** file -> Next
   7. Install Program: `cmd /c genshin.bat`, Post Install Command: None -> Next
   8. Default(recommended) -> Next
   9. No message -> Next
   10. Select a place and name for your executable: Browse -> select folder -> write a name, f.e. GenshinMods.exe -> Save -> Next
   11. No restart -> Next
   12. Dont save -> Next
   13. Next
   14. Finish
       Now you have an executable that will automaticly run mods and Genshin Impact, but we still have a place to do it simplier.
4. Go to Task Scheduler (simply type it in windows search)

   ![image](https://github.com/user-attachments/assets/5c8f5b81-82c3-44f2-a9ee-8ddd4016bd44)


5. In Task Scheduler:

   1. "Create Task..." on the right side.

   ![image](https://github.com/user-attachments/assets/91ce22cf-7252-431b-a66d-8af17f43e170)


   2. Give it any name, f.e. GenshinModsTask
   3. Check "Run with highest privileges" box
   4. Go to "Actions" section:
      1. Action: Start a program
      2. Program/script: Browse -> Add a "GenshinMods.exe" executable -> Ok -> Ok

6. Go to desktop:
   1. Right Click -> New -> Shortcut
   2. Typethe location of the item: `C:\Windows\System32\schtasks.exe /run /TN GenshinModsTask` -> Next
   3. Type a name for this shortcut: Name it as you want, f.e. GenshinMods -> Finish
   4. If yoy want to change the icon of it: Right click a shortcut -> Properties -> Change Icon -> Download any icon (file with .ico extension) or simply choose the one i have here: "GensinIcon.ico" -> Ok -> Apply -> Ok

Thats all.
