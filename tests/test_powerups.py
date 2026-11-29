"""Regression tests for temporary bonuses, without starting an interactive game."""
import ast
import inspect
import os
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch

os.environ['SDL_VIDEODRIVER'] = 'dummy'
os.environ['SDL_AUDIODRIVER'] = 'dummy'
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
import pygame

SOURCE = Path(__file__).resolve().parents[1] / 'main.py'


class NoKeys:
    def __getitem__(self, key):
        return False


class PowerupTests(unittest.TestCase):
    def setUp(self):
        # Load definitions and real resources, stopping before the top-level loop.
        tree = ast.parse(SOURCE.read_text(encoding='utf-8'))
        loop_index = next(i for i, node in enumerate(tree.body)
                          if isinstance(node, ast.While))
        module = ast.Module(body=tree.body[:loop_index], type_ignores=[])
        self.game = {'__file__': str(SOURCE), '__name__': '__test__'}
        exec(compile(module, str(SOURCE), 'exec'), self.game)
        for name in ('all_sprites', 'rocks', 'bullets', 'powers'):
            self.game[name] = pygame.sprite.Group()
        self.keys = patch('pygame.key.get_pressed', return_value=NoKeys())
        self.keys.start()

    def tearDown(self):
        self.keys.stop()
        pygame.quit()

    def update_at(self, player, time):
        with patch('pygame.time.get_ticks', return_value=time):
            player.update()

    def pickup_at(self, player, time):
        with patch('pygame.time.get_ticks', return_value=time):
            player.gunup()

    def test_single_weapon_bonus_expires_once_and_can_still_shoot(self):
        player = self.game['Player']()
        self.pickup_at(player, 1000)
        self.assertEqual(player.gun, 2)
        self.update_at(player, 5250)
        self.assertEqual(player.gun, 2)
        self.update_at(player, 5251)
        self.assertEqual((player.gun, player.gunpow), (1, 1))
        self.update_at(player, 20000)
        self.assertEqual(player.gun, 1)
        with patch('pygame.time.get_ticks', return_value=20000):
            player.shoot()
        self.assertEqual(len(self.game['bullets']), 1)

    def test_stacked_weapon_bonuses_preserve_shop_firepower(self):
        player = self.game['Player']()
        player.gun = 6
        self.pickup_at(player, 1000)
        self.pickup_at(player, 2000)
        self.assertEqual(player.gun, 8)
        self.update_at(player, 5251)  # Refreshed by the second pickup.
        self.assertEqual(player.gun, 8)
        for now, expected in ((6251, 7), (10502, 6), (20000, 6)):
            self.update_at(player, now)
            self.assertEqual(player.gun, expected)

    def test_weapon_cap_does_not_create_extra_decay(self):
        player = self.game['Player']()
        player.gun = 16  # Maximum shop base.
        for _ in range(12):
            self.pickup_at(player, 1000)
        self.assertEqual((player.gun, player.gunpow), (20, 5))
        with patch('pygame.time.get_ticks', return_value=1300):
            player.shoot()
        self.assertEqual(len(self.game['bullets']), 20)
        for i in range(1, 8):
            self.update_at(player, 1000 + 4251 * i)
        self.assertEqual((player.gun, player.gunpow), (16, 1))

    def run_luck_loop(self, base, steps):
        """Exercise real pickup collisions and expiry in the actual main loop."""
        position = 0
        now = 0
        snapshots = []

        def events():
            nonlocal position, now
            caller = inspect.currentframe().f_back
            state = caller.f_globals
            if caller.f_code.co_name == 'draw_init':
                return [pygame.event.Event(pygame.KEYUP, key=pygame.K_SPACE)]
            self.assertLess(position, len(steps), 'Game failed to exit')
            if position == 0:
                state['luck'] = base
                state['rocks'].empty()
                state['all_sprites'].empty()
                state['all_sprites'].add(state['player'])
            now, action = steps[position]
            position += 1
            if action == 'pickup':
                power = state['Power'](state['player'].rect.center)
                power.type = 'luck'
                power.speedy = 0
                state['powers'].add(power)
                state['all_sprites'].add(power)
            if position == len(steps):
                return [pygame.event.Event(pygame.QUIT)]
            return []

        def display_update():
            caller = inspect.currentframe().f_back
            if caller.f_code.co_name == '<module>':
                state = caller.f_globals
                snapshots.append((state['luck'], state['player'].luckp))

        with patch('pygame.event.get', new=events), \
                patch('pygame.time.get_ticks', side_effect=lambda: now), \
                patch('pygame.display.update', new=display_update):
            runpy.run_path(str(SOURCE), run_name='__main__')
        self.assertEqual(len(snapshots), len(steps))
        self.assertFalse(pygame.get_init())
        return snapshots

    def test_luck_restores_default_threshold_and_supports_next_pickup(self):
        values = self.run_luck_loop(.924, [
            (1000, 'pickup'), (4000, 'wait'), (4001, 'wait'),
            (5000, 'pickup'), (8001, 'wait')])
        for actual, expected in zip(values, [(.824, 1), (.824, 1), (.924, 0),
                                            (.824, 1), (.924, 0)]):
            self.assertAlmostEqual(actual[0], expected[0])
            self.assertEqual(actual[1], expected[1])

    def test_repeated_luck_refreshes_timer_and_preserves_shop_baseline(self):
        values = self.run_luck_loop(.824, [
            (1000, 'pickup'), (2000, 'pickup'), (4001, 'wait'),
            (5000, 'wait'), (5001, 'wait')])
        for actual, expected in zip(values, [(.724, 1), (.624, 1), (.624, 1),
                                            (.624, 1), (.824, 0)]):
            self.assertAlmostEqual(actual[0], expected[0])
            self.assertEqual(actual[1], expected[1])

    def test_luck_floor_still_restores_maximum_shop_baseline(self):
        steps = [(1000 + i * 100, 'pickup') for i in range(10)]
        values = self.run_luck_loop(.424, steps + [(4901, 'wait')])
        self.assertAlmostEqual(values[-2][0], .3)
        self.assertAlmostEqual(values[-1][0], .424)
        self.assertEqual(values[-1][1], 0)


if __name__ == '__main__':
    unittest.main()
