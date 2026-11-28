# Technical documentation

Borg Asyut — برج أسيوط is an endless vertical 2D arcade platformer built in Unity 6000.3.29f1 (C#), targeting Windows x64.

## Architecture

The two build scenes are MainMenu and Gameplay. GameManager coordinates the systems and the Menu, Running, Paused and GameOver states.

| Script | Responsibility |
|---|---|
| GameManager | Initializes systems, manages states, pause, restart and scene transitions. |
| PlayerController | Keyboard input, movement, jumping, collisions, wall rebounds and sprite animation. |
| PlatformSpawner | Seeded procedural platforms, reachable routes, difficulty and object pooling. |
| CameraFollow | Vertical camera tracking, rising pressure and danger/death threshold. |
| ScoreManager | Maximum height, floor combos, record events and local high-score persistence. |
| AudioManager | Music, sound effects, voice cues and volume settings. |
| UIManager | Arabic menus, HUD, instructions, credits and game-over screen. |
| BuildingBackdrop | Background artwork presentation. |

Runtime scripts: [Assets/Ma3alem/Scripts](../Assets/Ma3alem/Scripts).

## Physics and gameplay

- Unity Physics2D: Rigidbody2D, BoxCollider2D and ground contact detection. Player movement is processed in FixedUpdate.
- Horizontal acceleration, braking and momentum affect movement and jump height. Jump release cuts upward velocity; coyote time and jump buffering improve responsiveness.
- Gravity and a falling-speed cap control descent. Wall rebounds support momentum; flips animate the visual sprite.
- The seeded route generator considers jump reachability, platform width, spacing and player movement limits. Object pooling reuses platforms.
- Camera pressure increases continuously. Falling below the death threshold ends the run.
- Score is the maximum-height score (floor of height × 10) plus combo bonuses; the best score is stored locally.
- Four stages begin at floors 1, 26, 56 and 91. Difficulty does not reset at a stage boundary.

## Verification

See [testing status](../TESTING_CHECKLIST.md). Source checks and historical Unity results are distinct from fresh gameplay testing.
