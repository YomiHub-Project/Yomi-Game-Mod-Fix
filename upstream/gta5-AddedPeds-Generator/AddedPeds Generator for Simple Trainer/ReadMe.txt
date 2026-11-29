This batch file generates settings of AddedPeds section in
trainerv.ini for Simple Trainer.

Here's step by step.

1. Extract the downloaded file into a folder anywhere you like.

2. Edit AddedPeds.csv.

2-1. Don't change the first line.

2-2. A line beginning with ";" is treated as a comment line.

2-3. There're place holders "%1", "%2", "%3" and "%4".
     "%1" / "%2" / "%3" / "%4" is replaced with the 1st/2nd/3rd/4th
     field in the line respectively.

     For instance:

       2,1,a_f_y_bevhills_01,In-game - %3

         %1: 2
         %2: 1
         %3: a_f_y_bevhills_01
         %4: In-game - %3

       Note: Replacing is not recursive.

3. Run AddedPedsGenerator.bat

4. AddedPeds.ini will be generated.

5. Replace settings of AddedPeds section in trainerv.ini with contents in AddedPeds.ini



Changes:

Date            Version   Notes
Sep. 26, 2017     1.0     The initial version.



Author:

https://www.gta5-mods.com/users/DeathOverload



