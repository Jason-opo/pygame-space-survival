# Known Issues in the Preserved Game

This preparation fixes resource lookup and shutdown only. The following gameplay behaviors remain visible in the original code.

1. **Weapon decay can disable shooting.** `Player.gunup()` increments both `gun` and `gunpow`. `Player.update()` decrements `gun` every time more than 4,250 ms has elapsed while `gunpow > 1`, but never decreases `gunpow` or clamps the lower bound of `gun`. After one pickup, repeated decay can reach zero or negative values. `shoot()` creates bullets only when `gun >= 1`. Reproduced with a controlled clock.
2. **Luck is not restored after its timer.** A pickup reduces the global drop threshold by 0.1, with a minimum of 0.3. After more than 3,000 ms, `update()` only clears `luckp`; it does not restore the previous threshold. Reproduced with a controlled clock. Returning from the shop recalculates the threshold from purchased upgrades.
3. **Pause and shop time count toward timers.** Sprite updates stop while these screens wait for input, but `pygame.time.get_ticks()` continues. Cooldowns, hiding, and power timers therefore see elapsed time when play resumes.
4. **Returning from the shop resets the player.** It restores three lives, rebuilds health and weapon settings from purchased upgrades, and removes temporary on-screen objects. This is existing behavior, not persistent inventory or a save system.
5. **Late shop progression is not capped at ten.** `g_rate` increases by 1, then subtracts 0.1 if above 10; it continues growing by 0.9 per visit rather than stopping at 10.
6. **Shop prices refresh once per rendered shop iteration.** Multiple click events in one event batch can reuse a price computed before the first purchase. This edge case was identified by inspection, not exercised by the smoke tests.
7. **Multiple simultaneous asteroid hits share one collision result.** Hiding the player after losing a life does not cancel the rest of that frame's already-collected hits. Multiple life losses in one frame are possible; game-over checks equality with zero rather than `<= 0`. This is an inspection finding, not a reproduced normal-play failure.
8. **Score milestone overflow is discarded from progress.** Total score is retained, but `score_p` is set to zero after each shop visit. The progress bar can also exceed its nominal width on the frame crossing a milestone.

Other implementation limits: movement is per-frame, text fonts are constructed during drawing, and importing `main.py` immediately initializes the game and enters its loop. These are reasonable discussion points for a learning project; no architectural rewrite was made.

Small fixes applied: resolve assets from `__file__`, stop the outer loop when closing a paused game, and actually call `pygame.quit()` at final shutdown.
