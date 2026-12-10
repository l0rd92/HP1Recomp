from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ReleasePackageContractTests(unittest.TestCase):
    def test_required_player_files_exist(self):
        for relative in (
            "VERSION",
            "LICENSE",
            "THIRD_PARTY_NOTICES.md",
            "RELEASE_NOTES.md",
            "docs/assets/hp1recomp-logo.png",
            "docs/assets/hp1recomp-icon.png",
            "assets/psxrecomp.ico",
            "assets/psxrecomp.png",
            "assets/startup-logo.png",
            "launcher_assets/img/boxart.tga",
            "launcher_assets/img/brand_psx.tga",
            "recomp-ui/recomp_ui.cmake",
            "packaging/release/START_HERE.txt",
            "packaging/release/input.ini",
            "tools/package_release.ps1",
        ):
            self.assertTrue((ROOT / relative).is_file(), relative)

    def test_readme_uses_the_original_png_logo(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn('src="docs/assets/hp1recomp-logo.png"', readme)
        self.assertNotIn('src="docs/assets/hp1recomp-logo.svg"', readme)

    def test_runtime_stages_the_startup_logo(self):
        cmake = (ROOT / "CMakeLists.txt").read_text(encoding="utf-8")
        packager = (ROOT / "tools/package_release.ps1").read_text(encoding="utf-8")
        self.assertIn("assets/startup-logo.png", cmake)
        self.assertIn('assets\\startup-logo.png', packager)

    def test_release_build_uses_and_packages_recomp_ui(self):
        cmake = (ROOT / "CMakeLists.txt").read_text(encoding="utf-8")
        packager = (ROOT / "tools/package_release.ps1").read_text(encoding="utf-8")
        modules = (ROOT / ".gitmodules").read_text(encoding="utf-8")
        self.assertIn("set(PSX_RECOMP_UI ON", cmake)
        self.assertIn("LAUNCHER_BOXART", cmake)
        self.assertIn("LAUNCHER_BRAND", cmake)
        self.assertIn("RetroPortingToolKit/recomp-ui.git", modules)
        self.assertIn("-DPSX_RECOMP_UI=ON", packager)
        self.assertIn('$BuiltAssets = Join-Path $BuildPath "assets"', packager)
        self.assertIn('"recomp-ui-LICENSE.txt"', packager)

    def test_release_build_keeps_routine_diagnostics_quiet(self):
        main = (ROOT / "psxrecomp/runtime/src/main.cpp").read_text(encoding="utf-8")
        crash = (ROOT / "psxrecomp/runtime/src/crash_trace.c").read_text(encoding="utf-8")
        self.assertIn("#ifndef PSX_NO_DEBUG_TOOLS\n        captures_path = resolve_overlay_capture_path", main)
        self.assertIn("#ifndef PSX_NO_DEBUG_TOOLS\n        /* Continuous heartbeat", main)
        self.assertIn("#ifndef PSX_NO_DEBUG_TOOLS\n    /* Clean exits", crash)

    def test_release_packager_includes_license_notices(self):
        script = (ROOT / "tools/package_release.ps1").read_text(encoding="utf-8")
        self.assertIn('Join-Path $Root "LICENSE"', script)
        self.assertIn('Join-Path $Root "THIRD_PARTY_NOTICES.md"', script)
        self.assertIn('"PSXRecomp-LICENSE.txt"', script)
        self.assertIn('Join-Path $Root "psxrecomp\\LICENSE"', script)
        self.assertIn('Join-Path $Root "recomp-ui\\LICENSE"', script)
        self.assertIn('"recomp-ui-fonts-NOTICE.md"', script)
        self.assertIn('"recomp-ui-images-NOTICE.md"', script)

    def test_packager_guards_private_and_retail_state(self):
        script = (ROOT / "tools/package_release.ps1").read_text(encoding="utf-8")
        for marker in (
            '"*.cue"',
            '-Filter "*.bin"',
            '"*.mcd"',
            '"disc.cfg"',
            '"settings.toml"',
            '"overlay_captures.json"',
            '"psx_freeze_dump_*.json"',
        ):
            self.assertIn(marker, script)

    def test_release_mapping_supports_dpad_and_left_stick(self):
        mapping = (ROOT / "packaging/release/input.ini").read_text(encoding="ascii")
        self.assertIn("up = dpup,lefty-", mapping)
        self.assertIn("down = dpdown,lefty+", mapping)
        self.assertIn("left = dpleft,leftx-", mapping)
        self.assertIn("right = dpright,leftx+", mapping)

    def test_hp1_defaults_to_proportional_dualshock_input(self):
        config = (ROOT / "game.toml").read_text(encoding="utf-8")
        mapping = (ROOT / "packaging/release/input.ini").read_text(encoding="ascii")
        self.assertIn('default_mode = "analog"', config)
        self.assertIn('p1_device = "gamepad"', config)
        self.assertIn("deadzone = 6553", config)
        self.assertIn("deadzone = 6553", mapping)


if __name__ == "__main__":
    unittest.main()
