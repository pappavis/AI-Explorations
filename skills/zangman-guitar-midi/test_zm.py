import unittest, tempfile, sys
from pathlib import Path
from unittest.mock import patch
from zangman import App


class Toets(unittest.TestCase):
    def setUp(self):
        self.a = App()

    def test_gui(self):
        with patch.object(self.a, "gui") as f:
            self.a.main([])
            f.assert_called_once()

    def test_onmoontlik(self):
        self.assertFalse(self.a.grip([64, 65], 4))

    def test_oop(self):
        self.assertEqual(sum(f for s, f in self.a.grip([40, 45, 50, 55, 59, 64], 4)), 0)

    def test_hoog(self):
        self.assertFalse(self.a.grip([76], 4))
        self.assertTrue(self.a.grip([76], 12))

    def test_strek(self):
        self.assertFalse(self.a.grip([41, 76], 12))

    def test_spore(self):
        with tempfile.TemporaryDirectory() as d:
            for fmt in ("mid", "musicxml"):
                p = Path(d) / ("voorbeeld." + fmt)
                self.a.write(
                    p,
                    [[[64], [], [66], []], [[40], [], [], []], [[36], [], [42], []]],
                    86,
                    "4/4",
                    4,
                )
                self.assertTrue(p.stat().st_size)

    def test_leeg(self):
        with self.assertRaises(ValueError):
            self.a.find("")

    def test_dubbel(self):
        with tempfile.TemporaryDirectory() as d:
            for n in ("abc1.mp3", "abc2.mp3"):
                (Path(d) / n).touch()
            self.a.roots = [Path(d)]
            self.assertEqual(len(self.a.find("abc")), 2)

    def test_midi_default(self):
        import inspect

        self.assertEqual(
            inspect.signature(self.a.convert).parameters["fmt"].default, "mid"
        )

    def test_geen_gp(self):
        with self.assertRaisesRegex(ValueError, "MIDI"):
            self.a.convert("", fmt="gp")

    def test_ssd_afwesig(self):
        with tempfile.TemporaryDirectory() as d:
            self.a.volume = Path(d) / "afwesig"
            with self.assertRaises(FileNotFoundError):
                self.a.check_volume(self.a.volume / "uit")
            with self.assertRaises(FileNotFoundError):
                self.a.check_volume(Path(d) / "ander")

    def test_model_keuse(self):
        with tempfile.TemporaryDirectory() as d:
            self.a.model_dir = Path(d)
            p = Path(d) / "basic-pitch" / "nmp.onnx"
            p.parent.mkdir()
            p.touch()
            self.assertEqual(self.a.preferred_model(Path(d) / "ander"), p)

    def test_geen_interne_uitvoer(self):
        self.a.volume=None
        with self.assertRaises(PermissionError):
            self.a.check_volume(Path.home()/'Zangman')

    def test_venv_skakel(self):
        with tempfile.TemporaryDirectory() as d:
            link=Path(d)/'ven'
            link.symlink_to(sys.prefix,target_is_directory=True)
            self.assertEqual(self.a.select_python([Path(d)/'missing',link],['mido']).parent.parent,link)

    def test_anders_as_model(self):
        with self.assertRaisesRegex(RuntimeError,'VENV_DEPENDENCIES'):
            self.a.select_python([Path(sys.prefix)],['absent_package_zm'])

    def test_herstel(self):
        self.assertTrue(self.a.select_python([Path('/geen/venv'),Path(sys.prefix)],['numpy','mido']).is_file())

    def test_platform(self):
        self.assertEqual(self.a.exe_name('nt'),'Scripts/python.exe')
        self.assertEqual(self.a.exe_name('posix'),'bin/python')

    def test_een_mid(self):
        self.assertEqual(self.a.targets(Path('/tmp/a.mid'),'beginner'),[Path('/tmp/a.mid')])

    def test_twee_mid(self):
        self.assertEqual([x.name for x in self.a.targets(Path('/tmp/a.mid'),'both')],['a - Beginner.mid','a - Advanced.mid'])

    def test_config_uitdruklik(self):
        with patch.dict('os.environ',{'ZM_CONFIG':'/nonexistent/zm.json'}):
            with self.assertRaises(FileNotFoundError):App()

    def test_pakket_model(self):
        with tempfile.TemporaryDirectory() as d:
            self.a.model_dir=Path(d)
            model=Path(d)/'saved_models/icassp_2022/nmp.onnx'
            model.parent.mkdir(parents=True)
            model.touch()
            with patch('importlib.util.find_spec') as spec:
                spec.return_value.submodule_search_locations=[d]
                self.assertEqual(self.a.preferred_model(Path(d)/'afwesig'),model)

    def test_weergawe(self):
        self.assertEqual(self.a.doctor()['version'],'2.2.0')

    def test_een_rol(self):
        import mido
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'een.mid'
            self.a.write(p,[[[64]],[[]],[[]]],100,'4/4',4)
            self.assertEqual(len(mido.MidiFile(p).tracks),2)

    def test_voorspelling(self):
        import numpy as np
        for z in [np.ones((2,132,88)),np.full((2,132,88),np.nan),np.zeros((2,132,8))]:
            with self.assertRaisesRegex(ValueError,'MODEL_OUTPUT'):
                self.a.validate(z)

    def test_tuis(self):
        self.a.volume=None
        self.a.block_home=True
        with self.assertRaisesRegex(PermissionError,'HOME_WRITE_BLOCKED'):
            self.a.check_volume(Path.home()/'voorbeeld')

    def test_aanhou(self):
        import mido
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'toon.mid'
            self.a.write(p,[[[64]]*4,[[]]*4,[[]]*4],90,'4/4',4,{(0,2,64)})
            tr=mido.MidiFile(p).tracks[1]
            self.assertEqual([x.time for x in tr if x.type=='note_off'],[240,240])
