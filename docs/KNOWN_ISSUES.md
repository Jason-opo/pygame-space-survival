# Fixed and Remaining Issues

The single-file design is retained. Resource lookup and shutdown were fixed during preparation; temporary weapon and luck expiry were subsequently fixed at the owner's request.

1. **Fixed: weapon decay could disable shooting.** `gunpow - 1` now counts the actual temporary projectiles. Decay decrements both `gun` and `gunpow`, stopping when no temporary projectiles remain. Pickups at the 20-projectile cap only refresh the timer, preventing excess decay from consuming shop upgrades.
2. **Fixed: luck did not expire.** The first pickup saves the pre-pickup threshold in `luck_base`. Repeated pickups retain that baseline and refresh the shared timer. The main loop restores the saved threshold after more than 3,000 ms, before collision/drop checks, then clears `luckp`. A new player created after shopping starts with no active temporary effect.
3. **Pause and shop time count toward timers.** Sprite updates stop while these screens wait for input, but `pygame.time.get_ticks()` continues. Cooldowns, hiding, and power timers therefore see elapsed time when play resumes.
4. **Returning from the shop resets the player.** It restores three lives, rebuilds health and weapon settings from purchased upgrades, and removes temporary on-screen objects. This is existing behavior, not persistent inventory or a save system.
5. **Late shop progression is not capped at ten.** `g_rate` increases by 1, then subtracts 0.1 if above 10; it continues growing by 0.9 per visit rather than stopping at 10.
6. **Shop prices refresh once per rendered shop iteration.** Multiple click events in one event batch can reuse a price computed before the first purchase. This edge case was identified by inspection, not exercised by the smoke tests.
7. **Multiple simultaneous asteroid hits share one collision result.** Hiding the player after losing a life does not cancel the rest of that frame's already-collected hits. Multiple life losses in one frame are possible; game-over checks equality with zero rather than `<= 0`. This is an inspection finding, not a reproduced normal-play failure.
8. **Score milestone overflow is discarded from progress.** Total score is retained, but `score_p` is set to zero after each shop visit. The progress bar can also exceed its nominal width on the frame crossing a milestone.

Other implementation limits: movement is per-frame, text fonts are constructed during drawing, and importing `main.py` immediately initializes the game and enters its loop. These are reasonable discussion points for a learning project; no architectural rewrite was made.

Small fixes applied: resolve assets from `__file__`, stop the outer loop when closing a paused game, and actually call `pygame.quit()` at final shutdown.
