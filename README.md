# CSC110 Explorations Path | Final Project

In the **Explorations** path, you’ll work in a **team of two or three** (or on your own, after consultation with your instructor) to build an interactive Python program on any topic you care about. Aim for a project roughly the size of **two to three CSC110 homework assignments** that draws on what you’ve learned in the course. You’ll design, build, test, and demonstrate your program together. Each person will also reflect on what they contributed and learned.

## What you’ll create

Choose a problem you want to solve or an experience you want to make. You might build a game, a tool for planning a major, an interactive poem generator, a fractal explorer, a graphing calculator, or a guide to campus resources. Start by identifying what you want someone to be able to do with your program.

| Area | What your project should demonstrate |
|---|---|
| **Core functionality** | The program fulfills its stated purpose. A user can complete its main tasks from start to finish. |
| **Meaningful interaction** | Users make choices or provide input that changes what the program does. Use terminal input or graphical controls and give users clear feedback. |
| **Clear, informative display** | Use graphics or formatted text to communicate what the user needs to know. For example, a game might show the current state of play, while a planning tool might display a labeled table of options. |
| **Data storage and reuse** | Store information in a form that lets the program retrieve, update, and reuse it efficiently at the scale of the project. A list or dictionary may be enough for data needed during a run. Choose storage that lasts across runs when users need to come back to the data later. |
| **Python programming and design** | Use conditionals, loops, and collections where they serve the task. Break the program into focused functions and group related functions into modules. |

Use GitHub to track your work. Your team can work on one computer and push from there, or work in parallel and coordinate changes through Git. Add a header to every Python file, write a docstring for every function, and comment decisions or logic that would be hard to understand from the code alone.

You may use additional imports, algorithms, or modules. Be prepared to explain the code you submit and how your program uses any imports. If you copy a code block, mark its boundaries with comments, cite the original source next to the block, and list it in the references at the top of the file. Teams using Pygame will be interviewed about their understanding of the project code.

Keep a brief, dated work diary as you go. Note what you did, how long you worked, whom you worked with, and what you plan to do next. You’ll use this record in your individual reflection.

## Deadlines

| What’s due | Deadline |
|---|---|
| Proposal | Monday, November 16, 2026 |
| Design | Monday, November 23, 2026 |
| Prototype I | Monday, November 30, 2026 |
| Prototype II | Monday, December 7, 2026 |
| Demo Day | Monday, December 14, 2026, during lunch |
| Final project, video, and individual reflection | **Tuesday, December 22, 2026, at 3:00 p.m.** |

The final submission deadline is firm.

## Proposal

Meet briefly with an instructor to discuss your idea before submitting, you can find the google form for proposals on Moodle.

## Design

Submit a design plan on Moodle. Include your team members, project name, and a short description. Cover the following:

- **Program structure.** List the Python modules you expect to create and the main functions each will contain. Include a diagram showing how the pieces fit together.
- **User experience.** Walk through what a user will do and what the program will display in response. You can sketch screens, menus, or terminal output.
- **Data.** Identify information the program will need again later and describe how you plan to store and retrieve it.
- **Team workflow.** Explain how you’ll work together and use GitHub. Include when you plan to meet in and outside class.

## Prototypes and final submission

Fork this repository for your project code. Be sure to include the modules, data, images, and other files needed to run your code. Refer to supporting files using relative paths, such as `images/map.png`.

For each code milestone, commit and push the version you’re submitting to GitHub before submitting it on Gradescope. Keep `README.md` up to date with team information, a list of the project files and what they contain, any setup steps, and instructions for running and interacting with the program. One person submits the shared project files in Gradescope and adds their teammates to the group submission.

| Milestone | Program and code | User experience and documentation |
|---|---|---|
| **Prototype I** | Our program can run in the console from beginning to end, so we have done with the main code required to run the program. We are still working on the graphics so that we can display it as a game that users can log in to and see their scores compared to others.| User can play a complete Wordle on the console using our code now. It will display the current round, past stats of the player and choices we offer. But we are still working on graphics part. |
| **Prototype II** | We have transitioned the entire game from the console to a complete graphical interface using Pygame, integrating all planned modules. All core and bonus features are implemented, including multiple difficulty levels, player statistics, a ranking system, a log out option, and celebratory animations when winning. We tested main workflows to ensure the game works.  | User can now play the full Wordle game through a convenient layout by clicking and using the keyboard to play Wordle through a Pygame window from start to finish. Players can log in with their name, see their personal past statistics, see the global players' ranking, choose between three difficulty modes, track their live completion timer in each round, and log out to switch accounts or quit easily. |
| **Demo Day** | Submit a stable demo version that shows the main features. Bring a machine on which the program runs. | Walk visitors through what the program does and let them see or try the main interactions. |
| **Final project** | Submit the complete program and all supporting files, incorporating bug fixes and other refinements since Demo Day. | Update the README to match the submitted version. Submit the group video and individual reflections described below. |


## Demo Day

Demo Day is in person on **Monday, December 14, during lunch**. Everyone on the team must attend for credit. Plan to spend half the session presenting your project and half visiting other teams’ projects. Detailed instructions will be shared the day before.

## Project video

Create one **2–4 minute video per team** showing the finished program in use. A screencast with spoken explanation is enough. Focus on what someone can do with the program and leave out background music. One person submits the video in Gradescope and adds their teammates to the group submission.

By submitting the video, you give Smith College and the course instructors permission to use and post it for future versions of CSC110 and other introductory computer science courses. Contact an instructor if you do not wish to grant that permission.

## Individual reflection

Write your **1–2 page reflection** independently and submit it individually on Gradescope. Include:

- Your specific contributions to the project.
- Your dated work diary, including how long you worked and with whom.
- How your team collaborated and what worked well or could have gone better.
- Problems you encountered, how you responded, and what you learned.
- Advice for students undertaking this project in the future.
