# Changelog

All notable changes to `theory-cloud-design` are recorded here.
This file is maintained by
[release-please](https://github.com/googleapis/release-please) from
Conventional Commits on the `staging → premain → main` branch flow.
Do not hand-edit released sections; add a Conventional Commit and let
the release pipeline populate the next entry.

## [2.3.0](https://github.com/theory-cloud/theory-cloud-design/compare/v2.2.0...v2.3.0) (2026-12-23)


### Features

* **tokens:** ship the focus ring token block ([86692df](https://github.com/theory-cloud/theory-cloud-design/commit/86692df2eea3abdf51fceb5b63978d8d7d41c81c))


### Bug Fixes

* **assets:** refuse a build directory that resolves outside the checkout ([4817745](https://github.com/theory-cloud/theory-cloud-design/commit/48177452d71aaf0fb832d6c8f599457f47ed58f3))
* **clean:** delete only this checkout's build outputs ([3d19502](https://github.com/theory-cloud/theory-cloud-design/commit/3d195025573cb02a96057e977d6dd2d11c2d1ab7))
* **clean:** prove every cleanup target is inside this checkout before deleting ([49ab1ea](https://github.com/theory-cloud/theory-cloud-design/commit/49ab1eade3373f5a8cb786a81763a626f4695c07))
* **deps:** move the FaceTheory pin to v5.3.0 ([89f80dc](https://github.com/theory-cloud/theory-cloud-design/commit/89f80dc036cf5ccfdb78e6b75ab6d820259ae5b1))
* **deps:** move the FaceTheory pin to v5.3.0 ([2278cdf](https://github.com/theory-cloud/theory-cloud-design/commit/2278cdffef888a742d9464b2b1c3a34f6629fb1e))
* **deps:** move the FaceTheory validation pin to v6.1.0 ([a9ff252](https://github.com/theory-cloud/theory-cloud-design/commit/a9ff252e3f02ac5e20d6743f67cf0ce757c1a267))
* **deps:** move to FaceTheory 5.3.1 ([7f7c164](https://github.com/theory-cloud/theory-cloud-design/commit/7f7c1641c9a0ddc7bfdb064e777e6d68ca3b9450))
* **deps:** move to FaceTheory 5.3.1 ([d4c07c6](https://github.com/theory-cloud/theory-cloud-design/commit/d4c07c61869c3c5e42e75d77105dcef078f3bf66))
* **evidence:** gate the cleanup paths on refusal and sentinel cases ([75ca541](https://github.com/theory-cloud/theory-cloud-design/commit/75ca54186d06c4985043a45981ee73dae620e529))
* **evidence:** project the release-notes class so a back-merge is release-only ([79c6c37](https://github.com/theory-cloud/theory-cloud-design/commit/79c6c37ca478796e7a3efc49c9dbf196be18951f))
* **evidence:** project the release-notes class so a back-merge is release-only ([ba18e55](https://github.com/theory-cloud/theory-cloud-design/commit/ba18e55fbbd5704ad308c20d01b6606d4b33cac6))
* **evidence:** re-collect after normalizing the new check's file mode ([2c54e32](https://github.com/theory-cloud/theory-cloud-design/commit/2c54e3291941842a01b038ab1bb8fdb63ee86ea9))
* **evidence:** re-collect the records the cleanup guards and the new gate stale ([93d0ac6](https://github.com/theory-cloud/theory-cloud-design/commit/93d0ac61a8382dd2beda4a90850a3388562d9aa5))
* **evidence:** re-collect the records the FaceTheory 5.3.1 pin stales ([72aa4a1](https://github.com/theory-cloud/theory-cloud-design/commit/72aa4a14efd4f735e2f2a12cbf0039a91fb6c1c6))
* **evidence:** re-collect the records the release-notes projection stales ([e871690](https://github.com/theory-cloud/theory-cloud-design/commit/e871690db9c4f0112ff2dac8dfab9ba0f17331b3))
* **evidence:** re-collect the records the shell-portability gate stales ([b4b39da](https://github.com/theory-cloud/theory-cloud-design/commit/b4b39daf8076dbcada2d9048251dbf23374d1c35))
* **evidence:** re-collect the records the verifier mode changes ([59a8f3e](https://github.com/theory-cloud/theory-cloud-design/commit/59a8f3ea70825ba6e1e8b41dca13af55b5c5801c))
* **evidence:** re-collect the rubric record the premain release output stales ([df32555](https://github.com/theory-cloud/theory-cloud-design/commit/df32555639f3dc05984e883c25e41100cbefae56))
* **evidence:** refresh the records the FaceTheory 5.3.0 pin stales ([d339ded](https://github.com/theory-cloud/theory-cloud-design/commit/d339ded56132044a854fb672fdd9d46471858ad0))
* **evidence:** run the gate verifier on bash 3.2 and fail closed ([597183a](https://github.com/theory-cloud/theory-cloud-design/commit/597183a00efce2834a5668ace9d5e07179715d34))
* **evidence:** run the gate verifier on bash 3.2 and fail closed ([b8df890](https://github.com/theory-cloud/theory-cloud-design/commit/b8df890224e772aee8eb2563fdce01ffd3156ce2))
* **release:** back-merge main 2.2.0 into staging ([ed0dc47](https://github.com/theory-cloud/theory-cloud-design/commit/ed0dc471582767d91ea4c1d7a8fac3601dce656f))
* **release:** back-merge main 2.2.0 into staging ([060018b](https://github.com/theory-cloud/theory-cloud-design/commit/060018b39178c0036b95b118e1bba7184067c086))
* **release:** back-merge premain into staging after the [#108](https://github.com/theory-cloud/theory-cloud-design/issues/108) promotion ([05f75f2](https://github.com/theory-cloud/theory-cloud-design/commit/05f75f2fede2fe53a58132e0629ab583b368479c))
* **release:** back-merge premain into staging after the [#108](https://github.com/theory-cloud/theory-cloud-design/issues/108) promotion ([b3677e2](https://github.com/theory-cloud/theory-cloud-design/commit/b3677e2239d4d0455dca902111ee1f0d6063e6be))
* **release:** back-merge premain into staging after the framework promotion ([836901c](https://github.com/theory-cloud/theory-cloud-design/commit/836901cb0e97f5cad9c0a829782f70a0414814df))
* **release:** back-merge premain into staging before design release ([56cb829](https://github.com/theory-cloud/theory-cloud-design/commit/56cb8294f8f954ccb8a09a3ab27a606b2f01efa6))
* **release:** back-merge premain into staging before design release ([2699f8f](https://github.com/theory-cloud/theory-cloud-design/commit/2699f8fe2294722e85e926625b254b8db8553292))
* **release:** promote staging 89f80dc0 to premain (FaceTheory 5.3.0) ([8d64c36](https://github.com/theory-cloud/theory-cloud-design/commit/8d64c3697f492b5efdfce155ecd4800a8d9bdc81))
* **release:** promote staging to premain for design release ([dacd533](https://github.com/theory-cloud/theory-cloud-design/commit/dacd5335dd2f18cfebb99d4b9bbe67b306bd278f))
* **release:** promote staging to premain with FaceTheory 5.3.1 ([330b0eb](https://github.com/theory-cloud/theory-cloud-design/commit/330b0ebd72818747d36c1b8e887082cb30ca3174))
* **release:** promote staging to premain with the release-notes evidence class ([2f31e29](https://github.com/theory-cloud/theory-cloud-design/commit/2f31e294731bddf123faffdf7aadc9a682856678))


### Documentation

* **brand:** state the measured contrast roles and rendered-state rules ([c715804](https://github.com/theory-cloud/theory-cloud-design/commit/c7158049d4d54e133b482f8b055078c6fbab9972))
* **design:** fold P2-10 measurement and parity notes into the brand pack ([204f7d1](https://github.com/theory-cloud/theory-cloud-design/commit/204f7d183197efe191da5b1c5b0540da53e2c45e))
* **design:** record the THE-4020 interaction refinement measurements ([7653e37](https://github.com/theory-cloud/theory-cloud-design/commit/7653e375845176919c27bc840f6a02fae552cd51))
* **release:** record the 2.2.0 against v2.2.0-rc.8 token parity (THE-4021 parity half) ([5cf7389](https://github.com/theory-cloud/theory-cloud-design/commit/5cf7389bed7fd626fde23b9e71bede479423c235))


### Maintenance

* **evidence:** re-collect records after folding P2-10 notes into brand pack ([5a949b4](https://github.com/theory-cloud/theory-cloud-design/commit/5a949b4f152ba14ab0dfb3cc13cfd6ec23d1d63e))
* **evidence:** re-collect rubric records in the Linux producer for P2-10 ([59886e4](https://github.com/theory-cloud/theory-cloud-design/commit/59886e40c17cedcf9b0e81bc4a2f233911c4b9f5))
* ignore materialized Vibe host config (.vibe/) ([eed925f](https://github.com/theory-cloud/theory-cloud-design/commit/eed925f60e813cf04d3316968cbefd4868c68c49))
* ignore materialized Vibe host config (.vibe/) ([7c23648](https://github.com/theory-cloud/theory-cloud-design/commit/7c23648928b2c647a123d2e7e48de767264c9bb9))
* **premain:** release 2.2.0-rc.8 ([3398a53](https://github.com/theory-cloud/theory-cloud-design/commit/3398a53b8885adfeff5fd588a23c750bebce1f0c))
* **premain:** release 2.2.0-rc.8 ([7914068](https://github.com/theory-cloud/theory-cloud-design/commit/7914068f62e2d0db10c84b902ed0293eb7e189b5))
* **premain:** release 2.2.0-rc.9 ([c7a2cfc](https://github.com/theory-cloud/theory-cloud-design/commit/c7a2cfc3162954290ad1febd26758b786839532d))
* **premain:** release 2.2.0-rc.9 ([6de459f](https://github.com/theory-cloud/theory-cloud-design/commit/6de459f40d3e0f2345e83a1e21b25f9dd9634d9b))


### Tests

* **contrast:** assert the focus-ring contract (failing first) ([87ab008](https://github.com/theory-cloud/theory-cloud-design/commit/87ab0080d21a273fc038216bb54f49121c9f104a))
* **contrast:** make the §6 colour roles executable in npm run check ([70da7a5](https://github.com/theory-cloud/theory-cloud-design/commit/70da7a5c81a160abda7623522151a45ed5446375))

## [2.2.0-rc.9](https://github.com/theory-cloud/theory-cloud-design/compare/v2.2.0-rc.8...v2.2.0-rc.9) (2026-12-23)


### Features

* **tokens:** ship the focus ring token block ([86692df](https://github.com/theory-cloud/theory-cloud-design/commit/86692df2eea3abdf51fceb5b63978d8d7d41c81c))


### Bug Fixes

* **assets:** refuse a build directory that resolves outside the checkout ([4817745](https://github.com/theory-cloud/theory-cloud-design/commit/48177452d71aaf0fb832d6c8f599457f47ed58f3))
* **clean:** delete only this checkout's build outputs ([3d19502](https://github.com/theory-cloud/theory-cloud-design/commit/3d195025573cb02a96057e977d6dd2d11c2d1ab7))
* **clean:** prove every cleanup target is inside this checkout before deleting ([49ab1ea](https://github.com/theory-cloud/theory-cloud-design/commit/49ab1eade3373f5a8cb786a81763a626f4695c07))
* **deps:** move the FaceTheory validation pin to v6.1.0 ([a9ff252](https://github.com/theory-cloud/theory-cloud-design/commit/a9ff252e3f02ac5e20d6743f67cf0ce757c1a267))
* **evidence:** gate the cleanup paths on refusal and sentinel cases ([75ca541](https://github.com/theory-cloud/theory-cloud-design/commit/75ca54186d06c4985043a45981ee73dae620e529))
* **evidence:** project the release-notes class so a back-merge is release-only ([79c6c37](https://github.com/theory-cloud/theory-cloud-design/commit/79c6c37ca478796e7a3efc49c9dbf196be18951f))
* **evidence:** project the release-notes class so a back-merge is release-only ([ba18e55](https://github.com/theory-cloud/theory-cloud-design/commit/ba18e55fbbd5704ad308c20d01b6606d4b33cac6))
* **evidence:** re-collect after normalizing the new check's file mode ([2c54e32](https://github.com/theory-cloud/theory-cloud-design/commit/2c54e3291941842a01b038ab1bb8fdb63ee86ea9))
* **evidence:** re-collect the records the cleanup guards and the new gate stale ([93d0ac6](https://github.com/theory-cloud/theory-cloud-design/commit/93d0ac61a8382dd2beda4a90850a3388562d9aa5))
* **evidence:** re-collect the records the release-notes projection stales ([e871690](https://github.com/theory-cloud/theory-cloud-design/commit/e871690db9c4f0112ff2dac8dfab9ba0f17331b3))
* **evidence:** re-collect the records the shell-portability gate stales ([b4b39da](https://github.com/theory-cloud/theory-cloud-design/commit/b4b39daf8076dbcada2d9048251dbf23374d1c35))
* **evidence:** re-collect the records the verifier mode changes ([59a8f3e](https://github.com/theory-cloud/theory-cloud-design/commit/59a8f3ea70825ba6e1e8b41dca13af55b5c5801c))
* **evidence:** re-collect the rubric record the premain release output stales ([df32555](https://github.com/theory-cloud/theory-cloud-design/commit/df32555639f3dc05984e883c25e41100cbefae56))
* **evidence:** run the gate verifier on bash 3.2 and fail closed ([597183a](https://github.com/theory-cloud/theory-cloud-design/commit/597183a00efce2834a5668ace9d5e07179715d34))
* **evidence:** run the gate verifier on bash 3.2 and fail closed ([b8df890](https://github.com/theory-cloud/theory-cloud-design/commit/b8df890224e772aee8eb2563fdce01ffd3156ce2))
* **release:** back-merge premain into staging after the [#108](https://github.com/theory-cloud/theory-cloud-design/issues/108) promotion ([05f75f2](https://github.com/theory-cloud/theory-cloud-design/commit/05f75f2fede2fe53a58132e0629ab583b368479c))
* **release:** back-merge premain into staging after the [#108](https://github.com/theory-cloud/theory-cloud-design/issues/108) promotion ([b3677e2](https://github.com/theory-cloud/theory-cloud-design/commit/b3677e2239d4d0455dca902111ee1f0d6063e6be))
* **release:** back-merge premain into staging before design release ([56cb829](https://github.com/theory-cloud/theory-cloud-design/commit/56cb8294f8f954ccb8a09a3ab27a606b2f01efa6))
* **release:** back-merge premain into staging before design release ([2699f8f](https://github.com/theory-cloud/theory-cloud-design/commit/2699f8fe2294722e85e926625b254b8db8553292))
* **release:** promote staging to premain for design release ([dacd533](https://github.com/theory-cloud/theory-cloud-design/commit/dacd5335dd2f18cfebb99d4b9bbe67b306bd278f))
* **release:** promote staging to premain with the release-notes evidence class ([2f31e29](https://github.com/theory-cloud/theory-cloud-design/commit/2f31e294731bddf123faffdf7aadc9a682856678))


### Documentation

* **brand:** state the measured contrast roles and rendered-state rules ([c715804](https://github.com/theory-cloud/theory-cloud-design/commit/c7158049d4d54e133b482f8b055078c6fbab9972))
* **design:** fold P2-10 measurement and parity notes into the brand pack ([204f7d1](https://github.com/theory-cloud/theory-cloud-design/commit/204f7d183197efe191da5b1c5b0540da53e2c45e))
* **design:** record the THE-4020 interaction refinement measurements ([7653e37](https://github.com/theory-cloud/theory-cloud-design/commit/7653e375845176919c27bc840f6a02fae552cd51))
* **release:** record the 2.2.0 against v2.2.0-rc.8 token parity (THE-4021 parity half) ([5cf7389](https://github.com/theory-cloud/theory-cloud-design/commit/5cf7389bed7fd626fde23b9e71bede479423c235))


### Maintenance

* **evidence:** re-collect records after folding P2-10 notes into brand pack ([5a949b4](https://github.com/theory-cloud/theory-cloud-design/commit/5a949b4f152ba14ab0dfb3cc13cfd6ec23d1d63e))
* **evidence:** re-collect rubric records in the Linux producer for P2-10 ([59886e4](https://github.com/theory-cloud/theory-cloud-design/commit/59886e40c17cedcf9b0e81bc4a2f233911c4b9f5))


### Tests

* **contrast:** assert the focus-ring contract (failing first) ([87ab008](https://github.com/theory-cloud/theory-cloud-design/commit/87ab0080d21a273fc038216bb54f49121c9f104a))
* **contrast:** make the §6 colour roles executable in npm run check ([70da7a5](https://github.com/theory-cloud/theory-cloud-design/commit/70da7a5c81a160abda7623522151a45ed5446375))

## [2.2.0-rc.8](https://github.com/theory-cloud/theory-cloud-design/compare/v2.2.0-rc.7...v2.2.0-rc.8) (2026-11-30)


### Bug Fixes

* **deps:** move the FaceTheory pin to v5.3.0 ([89f80dc](https://github.com/theory-cloud/theory-cloud-design/commit/89f80dc036cf5ccfdb78e6b75ab6d820259ae5b1))
* **deps:** move the FaceTheory pin to v5.3.0 ([2278cdf](https://github.com/theory-cloud/theory-cloud-design/commit/2278cdffef888a742d9464b2b1c3a34f6629fb1e))
* **deps:** move to FaceTheory 5.3.1 ([7f7c164](https://github.com/theory-cloud/theory-cloud-design/commit/7f7c1641c9a0ddc7bfdb064e777e6d68ca3b9450))
* **deps:** move to FaceTheory 5.3.1 ([d4c07c6](https://github.com/theory-cloud/theory-cloud-design/commit/d4c07c61869c3c5e42e75d77105dcef078f3bf66))
* **evidence:** re-collect the records the FaceTheory 5.3.1 pin stales ([72aa4a1](https://github.com/theory-cloud/theory-cloud-design/commit/72aa4a14efd4f735e2f2a12cbf0039a91fb6c1c6))
* **evidence:** refresh the records the FaceTheory 5.3.0 pin stales ([d339ded](https://github.com/theory-cloud/theory-cloud-design/commit/d339ded56132044a854fb672fdd9d46471858ad0))
* **release:** back-merge main 2.2.0 into staging ([ed0dc47](https://github.com/theory-cloud/theory-cloud-design/commit/ed0dc471582767d91ea4c1d7a8fac3601dce656f))
* **release:** back-merge main 2.2.0 into staging ([060018b](https://github.com/theory-cloud/theory-cloud-design/commit/060018b39178c0036b95b118e1bba7184067c086))
* **release:** back-merge premain into staging after the framework promotion ([836901c](https://github.com/theory-cloud/theory-cloud-design/commit/836901cb0e97f5cad9c0a829782f70a0414814df))
* **release:** promote staging 89f80dc0 to premain (FaceTheory 5.3.0) ([8d64c36](https://github.com/theory-cloud/theory-cloud-design/commit/8d64c3697f492b5efdfce155ecd4800a8d9bdc81))
* **release:** promote staging to premain with FaceTheory 5.3.1 ([330b0eb](https://github.com/theory-cloud/theory-cloud-design/commit/330b0ebd72818747d36c1b8e887082cb30ca3174))


### Maintenance

* ignore materialized Vibe host config (.vibe/) ([eed925f](https://github.com/theory-cloud/theory-cloud-design/commit/eed925f60e813cf04d3316968cbefd4868c68c49))
* ignore materialized Vibe host config (.vibe/) ([7c23648](https://github.com/theory-cloud/theory-cloud-design/commit/7c23648928b2c647a123d2e7e48de767264c9bb9))
* **main:** release 2.2.0 ([22c14c1](https://github.com/theory-cloud/theory-cloud-design/commit/22c14c1a4d5b6f86e208834635221d19dc2a5661))
* **main:** release 2.2.0 ([e09179c](https://github.com/theory-cloud/theory-cloud-design/commit/e09179c34cdf02e17424131bda61da56030f3b07))

## [2.2.0](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.9...v2.2.0) (2026-11-18)


### Features

* **ci:** verify a locally produced evidence record on staging pull requests ([c370a75](https://github.com/theory-cloud/theory-cloud-design/commit/c370a756b796570fe2344836b23832eeeb45cc8f))
* **ci:** verify a locally produced evidence record on staging pull requests ([463cbce](https://github.com/theory-cloud/theory-cloud-design/commit/463cbcec84ec8ac1603a27f6b5da16718f3e5232))


### Bug Fixes

* **deps:** adopt FaceTheory v4.0.6 ([038dcfc](https://github.com/theory-cloud/theory-cloud-design/commit/038dcfca8e455f1c5fde7e29a9f853e8cd989df4))
* **deps:** adopt FaceTheory v4.0.6 ([1f2cf71](https://github.com/theory-cloud/theory-cloud-design/commit/1f2cf712fac3cedccecf6c9e689da09f00199ba0))
* **deps:** pin FaceTheory v5.2.0 for the contract typecheck ([d0ba319](https://github.com/theory-cloud/theory-cloud-design/commit/d0ba3198846372a04d30bfe867a9611845767821))
* **release:** move to FaceTheory v5.2.0 and make the release lane work from the code-owner approval ([9f4a88e](https://github.com/theory-cloud/theory-cloud-design/commit/9f4a88e1931344030d04659e7a472f97d6a5f16c))
* **release:** run promotion-hygiene from the code-owner review ([e4ae386](https://github.com/theory-cloud/theory-cloud-design/commit/e4ae38673aabc5b0952e7dab94339c5cf7474006))


### Maintenance

* **deps:** align the brand pack with the FaceTheory 4.2.0 baseline ([c28e829](https://github.com/theory-cloud/theory-cloud-design/commit/c28e8294b4019a3d57ee288ec32c4501e205abec))
* **deps:** move the FaceTheory validation pin to v4.2.0 ([c732ac7](https://github.com/theory-cloud/theory-cloud-design/commit/c732ac718410bdb043ce7deb07e5ce59d5bb12f8))
* **deps:** move the FaceTheory validation pin to v5.0.0 ([a57d316](https://github.com/theory-cloud/theory-cloud-design/commit/a57d3164dbb4aeb814bd41a8dc4e829c6e76acd9))
* **deps:** move the FaceTheory validation pin to v5.0.0 ([cf94795](https://github.com/theory-cloud/theory-cloud-design/commit/cf947951c64673772cae6a2939f3cce1fecd27e5))
* **deps:** refresh the in-cooldown @types/node pin to 24.19.0 ([c85ef3e](https://github.com/theory-cloud/theory-cloud-design/commit/c85ef3ea6bc52d1e7476b7b1fa43269196d32a78))
* **deps:** refresh the raster toolchain pin to cairosvg 2.9.1 ([fa84741](https://github.com/theory-cloud/theory-cloud-design/commit/fa84741169ef188d37bacff244d0d1dd5970131a))
* gitignore root .theorymcp/ materialization markers ([58b4c17](https://github.com/theory-cloud/theory-cloud-design/commit/58b4c17190d285756ab145cd671b9a16924b23b7))
* ignore .kimi-code and root AGENTS.md materialized content ([6cc50ec](https://github.com/theory-cloud/theory-cloud-design/commit/6cc50ec1878b2e9624297cdcb1f61ea481b0d6f7))
* ignore .kimi-code and root AGENTS.md materialized content ([7c92cc8](https://github.com/theory-cloud/theory-cloud-design/commit/7c92cc8a76c9c3f86cff7dee6f3b52721f599a4e))
* ignore root TheoryMCP materialization markers ([d0916de](https://github.com/theory-cloud/theory-cloud-design/commit/d0916de6062bba10d11295eb8c1b212e1d89bbbf))
* **premain:** release 2.2.0-rc.7 ([0d25e88](https://github.com/theory-cloud/theory-cloud-design/commit/0d25e882f77015975afd08e9b39fe7f04c243e24))
* **premain:** release 2.2.0-rc.7 ([c60993d](https://github.com/theory-cloud/theory-cloud-design/commit/c60993d812873525af2bed5e29c9ffbe05981455))


### Build System

* **deps:** move the raster Pillow pin to 13.0.0 to close the advisories ([858b05e](https://github.com/theory-cloud/theory-cloud-design/commit/858b05ef71fdc8d462422b12fe3571e39479e601))
* **deps:** pin FaceTheory v5.1.1 for the token contract typecheck ([a661a1c](https://github.com/theory-cloud/theory-cloud-design/commit/a661a1c6db906987dc1b3879015ba5c3e99e3b94))
* **deps:** pin the raster toolchain's full resolved set ([a4c797a](https://github.com/theory-cloud/theory-cloud-design/commit/a4c797ae2ea949a70193250a1a4248539a3e9946))

## [2.2.0-rc.7](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.1-rc.7...v2.2.0-rc.7) (2026-11-18)


### Features

* **ci:** verify a locally produced evidence record on staging pull requests ([c370a75](https://github.com/theory-cloud/theory-cloud-design/commit/c370a756b796570fe2344836b23832eeeb45cc8f))
* **ci:** verify a locally produced evidence record on staging pull requests ([463cbce](https://github.com/theory-cloud/theory-cloud-design/commit/463cbcec84ec8ac1603a27f6b5da16718f3e5232))


### Bug Fixes

* **deps:** adopt FaceTheory v4.0.6 ([038dcfc](https://github.com/theory-cloud/theory-cloud-design/commit/038dcfca8e455f1c5fde7e29a9f853e8cd989df4))
* **deps:** adopt FaceTheory v4.0.6 ([1f2cf71](https://github.com/theory-cloud/theory-cloud-design/commit/1f2cf712fac3cedccecf6c9e689da09f00199ba0))
* **deps:** pin FaceTheory v5.2.0 for the contract typecheck ([d0ba319](https://github.com/theory-cloud/theory-cloud-design/commit/d0ba3198846372a04d30bfe867a9611845767821))
* **release:** move to FaceTheory v5.2.0 and make the release lane work from the code-owner approval ([9f4a88e](https://github.com/theory-cloud/theory-cloud-design/commit/9f4a88e1931344030d04659e7a472f97d6a5f16c))
* **release:** run promotion-hygiene from the code-owner review ([e4ae386](https://github.com/theory-cloud/theory-cloud-design/commit/e4ae38673aabc5b0952e7dab94339c5cf7474006))


### Maintenance

* **deps:** align the brand pack with the FaceTheory 4.2.0 baseline ([c28e829](https://github.com/theory-cloud/theory-cloud-design/commit/c28e8294b4019a3d57ee288ec32c4501e205abec))
* **deps:** move the FaceTheory validation pin to v4.2.0 ([c732ac7](https://github.com/theory-cloud/theory-cloud-design/commit/c732ac718410bdb043ce7deb07e5ce59d5bb12f8))
* **deps:** move the FaceTheory validation pin to v5.0.0 ([a57d316](https://github.com/theory-cloud/theory-cloud-design/commit/a57d3164dbb4aeb814bd41a8dc4e829c6e76acd9))
* **deps:** move the FaceTheory validation pin to v5.0.0 ([cf94795](https://github.com/theory-cloud/theory-cloud-design/commit/cf947951c64673772cae6a2939f3cce1fecd27e5))
* **deps:** refresh the in-cooldown @types/node pin to 24.19.0 ([c85ef3e](https://github.com/theory-cloud/theory-cloud-design/commit/c85ef3ea6bc52d1e7476b7b1fa43269196d32a78))
* **deps:** refresh the raster toolchain pin to cairosvg 2.9.1 ([fa84741](https://github.com/theory-cloud/theory-cloud-design/commit/fa84741169ef188d37bacff244d0d1dd5970131a))
* gitignore root .theorymcp/ materialization markers ([58b4c17](https://github.com/theory-cloud/theory-cloud-design/commit/58b4c17190d285756ab145cd671b9a16924b23b7))
* ignore .kimi-code and root AGENTS.md materialized content ([6cc50ec](https://github.com/theory-cloud/theory-cloud-design/commit/6cc50ec1878b2e9624297cdcb1f61ea481b0d6f7))
* ignore .kimi-code and root AGENTS.md materialized content ([7c92cc8](https://github.com/theory-cloud/theory-cloud-design/commit/7c92cc8a76c9c3f86cff7dee6f3b52721f599a4e))
* ignore root TheoryMCP materialization markers ([d0916de](https://github.com/theory-cloud/theory-cloud-design/commit/d0916de6062bba10d11295eb8c1b212e1d89bbbf))
* **main:** release 2.1.9 ([3c28f46](https://github.com/theory-cloud/theory-cloud-design/commit/3c28f461669ae52aa65716507363cd4604006db1))
* **main:** release 2.1.9 ([f481ea3](https://github.com/theory-cloud/theory-cloud-design/commit/f481ea3b5635fa93efed89426416592816d82509))


### Build System

* **deps:** move the raster Pillow pin to 13.0.0 to close the advisories ([858b05e](https://github.com/theory-cloud/theory-cloud-design/commit/858b05ef71fdc8d462422b12fe3571e39479e601))
* **deps:** pin FaceTheory v5.1.1 for the token contract typecheck ([a661a1c](https://github.com/theory-cloud/theory-cloud-design/commit/a661a1c6db906987dc1b3879015ba5c3e99e3b94))
* **deps:** pin the raster toolchain's full resolved set ([a4c797a](https://github.com/theory-cloud/theory-cloud-design/commit/a4c797ae2ea949a70193250a1a4248539a3e9946))

## [2.1.9](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.8...v2.1.9) (2026-08-03)


### Bug Fixes

* **deps:** adopt FaceTheory v4.0.5 ([8bc1ff2](https://github.com/theory-cloud/theory-cloud-design/commit/8bc1ff276daf32566a28504ac33456e5ace1fa18))
* **deps:** adopt FaceTheory v4.0.5 ([b7d0198](https://github.com/theory-cloud/theory-cloud-design/commit/b7d0198439b41b55d239c657a2dae7b9960876d9))
* **deps:** bump Pillow to patched 12.3.0 ([ae8f447](https://github.com/theory-cloud/theory-cloud-design/commit/ae8f44798cec6a851706604ce3aa51dfe94be62d))
* **deps:** refresh audited dependency resolutions ([f52ff8c](https://github.com/theory-cloud/theory-cloud-design/commit/f52ff8c1da2fc75c4662727ee8b965ece24ed779))
* **deps:** resolve high-severity dependabot findings ([c200ecf](https://github.com/theory-cloud/theory-cloud-design/commit/c200ecfe0e99ce64b264385f07a801b8bc456efb))


### Maintenance

* **premain:** release 2.1.1-rc.7 ([f7bf7b0](https://github.com/theory-cloud/theory-cloud-design/commit/f7bf7b04085ac76cf246d90b17ca522678141985))
* **premain:** release 2.1.1-rc.7 ([7511df3](https://github.com/theory-cloud/theory-cloud-design/commit/7511df3c63e2e1a39059adc429c39ae5f706a4f1))
* **ts:** commit allow-remote=root npmrc for npm 12 (THE-2805) ([a08a0e9](https://github.com/theory-cloud/theory-cloud-design/commit/a08a0e9b3abe48811238974cf5a0448f2078183d))
* **ts:** commit allow-remote=root npmrc for npm 12 (THE-2805) ([ece2979](https://github.com/theory-cloud/theory-cloud-design/commit/ece297991d56ee6ae544a3cba8b398cbcb576d05))

## [2.1.1-rc.7](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.1-rc.6...v2.1.1-rc.7) (2026-08-03)


### Bug Fixes

* **deps:** adopt FaceTheory v4.0.5 ([8bc1ff2](https://github.com/theory-cloud/theory-cloud-design/commit/8bc1ff276daf32566a28504ac33456e5ace1fa18))
* **deps:** adopt FaceTheory v4.0.5 ([b7d0198](https://github.com/theory-cloud/theory-cloud-design/commit/b7d0198439b41b55d239c657a2dae7b9960876d9))
* **deps:** bump Pillow to patched 12.3.0 ([ae8f447](https://github.com/theory-cloud/theory-cloud-design/commit/ae8f44798cec6a851706604ce3aa51dfe94be62d))
* **deps:** refresh audited dependency resolutions ([f52ff8c](https://github.com/theory-cloud/theory-cloud-design/commit/f52ff8c1da2fc75c4662727ee8b965ece24ed779))
* **deps:** resolve high-severity dependabot findings ([c200ecf](https://github.com/theory-cloud/theory-cloud-design/commit/c200ecfe0e99ce64b264385f07a801b8bc456efb))


### Maintenance

* **main:** release 2.1.8 ([70748e3](https://github.com/theory-cloud/theory-cloud-design/commit/70748e3817b1e118f6a8efe6eac5b6cf98028a0e))
* **ts:** commit allow-remote=root npmrc for npm 12 (THE-2805) ([a08a0e9](https://github.com/theory-cloud/theory-cloud-design/commit/a08a0e9b3abe48811238974cf5a0448f2078183d))
* **ts:** commit allow-remote=root npmrc for npm 12 (THE-2805) ([ece2979](https://github.com/theory-cloud/theory-cloud-design/commit/ece297991d56ee6ae544a3cba8b398cbcb576d05))

## [2.1.8](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.7...v2.1.8) (2026-07-08)


### Bug Fixes

* **package:** decouple FaceTheory validation ([b87a456](https://github.com/theory-cloud/theory-cloud-design/commit/b87a4561e24e32a7bb602a3241c5c946390bb207))
* **package:** decouple FaceTheory validation ([37e13c6](https://github.com/theory-cloud/theory-cloud-design/commit/37e13c687665a1c2980a947bb55cb346f266781d))

## [2.1.7](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.6...v2.1.7) (2026-05-31)


### Bug Fixes

* **package:** update FaceTheory pin to 3.4.4 ([7647211](https://github.com/theory-cloud/theory-cloud-design/commit/76472110b069baea40b3c1435862772be40f429a))


### Maintenance

* **premain:** release 2.1.1-rc.5 ([04c3510](https://github.com/theory-cloud/theory-cloud-design/commit/04c3510e0d9f0b3f8bb40000b369de7a10061fe3))
* **premain:** release 2.1.1-rc.5 ([823f97e](https://github.com/theory-cloud/theory-cloud-design/commit/823f97ed58871105de32076e9f17f7e5f81521c9))
* **release:** back-merge main after v2.1.6 ([171dce2](https://github.com/theory-cloud/theory-cloud-design/commit/171dce2c23767b959f763ed1c5de0da581d8dc71))

## [2.1.1-rc.5](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.1-rc.4...v2.1.1-rc.5) (2026-05-31)


### Bug Fixes

* **package:** update FaceTheory pin to 3.4.4 ([7647211](https://github.com/theory-cloud/theory-cloud-design/commit/76472110b069baea40b3c1435862772be40f429a))


### Maintenance

* **main:** release 2.1.6 ([41bea9f](https://github.com/theory-cloud/theory-cloud-design/commit/41bea9f6099983a69ea714b966fb0ab5f90ec35b))
* **main:** release 2.1.6 ([87141df](https://github.com/theory-cloud/theory-cloud-design/commit/87141df9ae16f4f4d8a9ca63d89aa4bd8ff4e0b6))
* **release:** back-merge main after v2.1.6 ([171dce2](https://github.com/theory-cloud/theory-cloud-design/commit/171dce2c23767b959f763ed1c5de0da581d8dc71))

## [2.1.6](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.5...v2.1.6) (2026-05-27)


### Maintenance

* **package:** pin FaceTheory v3.4.1 ([16bdc96](https://github.com/theory-cloud/theory-cloud-design/commit/16bdc96ab7f6fa36f668661071d8916d76739a63))
* **package:** pin FaceTheory v3.4.1 ([e82b78f](https://github.com/theory-cloud/theory-cloud-design/commit/e82b78f911efa4b6d774e73156b73323b7354e2c))
* **premain:** release 2.1.1-rc.4 ([67cd25c](https://github.com/theory-cloud/theory-cloud-design/commit/67cd25c3bec7bc4307a34dd943acc782031fdd11))
* **premain:** release 2.1.1-rc.4 ([1e668d0](https://github.com/theory-cloud/theory-cloud-design/commit/1e668d0a55c9516033c44a184a0a1ca642b6c157))
* **release:** merge staging into premain ([8d13ba7](https://github.com/theory-cloud/theory-cloud-design/commit/8d13ba779d9ac13d09e2cc561aa01d686faf6db1))
* **release:** promote staging to premain ([cb3cb1d](https://github.com/theory-cloud/theory-cloud-design/commit/cb3cb1d876a664751d8e44e5b1f76f67b6967d70))

## [2.1.1-rc.4](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.1-rc.3...v2.1.1-rc.4) (2026-05-27)


### Maintenance

* **main:** release 2.1.5 ([56c2a5b](https://github.com/theory-cloud/theory-cloud-design/commit/56c2a5b4e0c107b62cdddcb0f06665bf9a6fa6e1))
* **package:** pin FaceTheory v3.4.1 ([16bdc96](https://github.com/theory-cloud/theory-cloud-design/commit/16bdc96ab7f6fa36f668661071d8916d76739a63))
* **package:** pin FaceTheory v3.4.1 ([e82b78f](https://github.com/theory-cloud/theory-cloud-design/commit/e82b78f911efa4b6d774e73156b73323b7354e2c))
* **release:** merge staging into premain ([8d13ba7](https://github.com/theory-cloud/theory-cloud-design/commit/8d13ba779d9ac13d09e2cc561aa01d686faf6db1))
* **release:** promote staging to premain ([cb3cb1d](https://github.com/theory-cloud/theory-cloud-design/commit/cb3cb1d876a664751d8e44e5b1f76f67b6967d70))

## [2.1.1-rc.3](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.1-rc.2...v2.1.1-rc.3) (2026-05-23)


### Maintenance

* **main:** release 2.1.4 ([b6b833e](https://github.com/theory-cloud/theory-cloud-design/commit/b6b833e8bffbf66e1cb41bbcdec1f506871a443b))
* **main:** release 2.1.4 ([1bf8433](https://github.com/theory-cloud/theory-cloud-design/commit/1bf84334b105a580dea9bacd57f321a96947ab3a))
* **package:** pin FaceTheory v3.2.2 ([3cb867f](https://github.com/theory-cloud/theory-cloud-design/commit/3cb867f49a8df23d708bfd219061e056b03e6940))
* **package:** pin FaceTheory v3.3.0 ([e67575a](https://github.com/theory-cloud/theory-cloud-design/commit/e67575a0dd0b25aa7dbabf91f0009a0656c446a2))
* **package:** pin FaceTheory v3.3.0 ([93f4302](https://github.com/theory-cloud/theory-cloud-design/commit/93f430223d3ba2cafb33f4afabfd7b789dcca368))

## [2.1.5](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.4...v2.1.5) (2026-05-23)


### Maintenance

* **package:** pin FaceTheory v3.2.2 ([3cb867f](https://github.com/theory-cloud/theory-cloud-design/commit/3cb867f49a8df23d708bfd219061e056b03e6940))
* **package:** pin FaceTheory v3.3.0 ([e67575a](https://github.com/theory-cloud/theory-cloud-design/commit/e67575a0dd0b25aa7dbabf91f0009a0656c446a2))
* **package:** pin FaceTheory v3.3.0 ([93f4302](https://github.com/theory-cloud/theory-cloud-design/commit/93f430223d3ba2cafb33f4afabfd7b789dcca368))

## [2.1.4](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.3...v2.1.4) (2026-05-16)


### Maintenance

* **package:** pin FaceTheory v3.1.2 ([5e4ede5](https://github.com/theory-cloud/theory-cloud-design/commit/5e4ede5ea8801e3dbeb118b1fd4f711e70398888))
* **premain:** release 2.1.1-rc.2 ([01afc23](https://github.com/theory-cloud/theory-cloud-design/commit/01afc23c418109e5bb153e96e282ebc98f6e3110))
* **premain:** release 2.1.1-rc.2 ([18b6ab3](https://github.com/theory-cloud/theory-cloud-design/commit/18b6ab3bc68b7e1dfe2d743bd349742976761c47))

## [2.1.1-rc.2](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.1-rc.1...v2.1.1-rc.2) (2026-05-16)


### Maintenance

* **main:** release 2.1.3 ([f0a146b](https://github.com/theory-cloud/theory-cloud-design/commit/f0a146b374b757b7a6608eae6d4a3b0c54b96eaa))
* **main:** release 2.1.3 ([873bd27](https://github.com/theory-cloud/theory-cloud-design/commit/873bd27f9b865824ae2fa8532f8c484e69dec302))
* **package:** pin FaceTheory v3.1.2 ([5e4ede5](https://github.com/theory-cloud/theory-cloud-design/commit/5e4ede5ea8801e3dbeb118b1fd4f711e70398888))

## [2.1.3](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.2...v2.1.3) (2026-05-12)


### Maintenance

* **package:** pin FaceTheory v3.1.1 ([c6abf41](https://github.com/theory-cloud/theory-cloud-design/commit/c6abf41457f422bf1a4ba28ea0eb089ed1240d6a))
* **premain:** release 2.1.1-rc.1 ([9827eb8](https://github.com/theory-cloud/theory-cloud-design/commit/9827eb8e2e9efb4746a4f912795709b4e20ac501))
* **premain:** release 2.1.1-rc.1 ([bd498e0](https://github.com/theory-cloud/theory-cloud-design/commit/bd498e0512d12a23e8dc99430a5e48e3868959ba))
* **release:** back-merge main after v2.1.2 ([ece919e](https://github.com/theory-cloud/theory-cloud-design/commit/ece919ed2cd67518e6ebf8fe496bbdd85bdcbc55))

## [2.1.1-rc.1](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.1-rc...v2.1.1-rc.1) (2026-05-12)


### Bug Fixes

* **release:** repair release PR workflow guards ([d10a101](https://github.com/theory-cloud/theory-cloud-design/commit/d10a1013ec9ec7430ac550ea6800eb478373fd02))
* **release:** stop release PR self-triggers ([3f8981a](https://github.com/theory-cloud/theory-cloud-design/commit/3f8981a1dbef33b91d1922d41342ae8929a7e204))


### Documentation

* **changelog:** clean 2.1.1 release notes ([61050b3](https://github.com/theory-cloud/theory-cloud-design/commit/61050b3e7dc0bb518618aa5a0672896356bca7d4))


### Maintenance

* **main:** release 2.1.1 ([d95520a](https://github.com/theory-cloud/theory-cloud-design/commit/d95520ac23d2d0978c221dce24131f47bde215c7))
* **main:** release 2.1.1 ([f133b55](https://github.com/theory-cloud/theory-cloud-design/commit/f133b5572a145bc2297d597325aa548f2e955c88))
* **main:** release 2.1.2 ([d892eef](https://github.com/theory-cloud/theory-cloud-design/commit/d892eef3dbf4a9f01b54b1585dfe3e98f1b28fca))
* **main:** release 2.1.2 ([1e099f1](https://github.com/theory-cloud/theory-cloud-design/commit/1e099f153d0358ed25e8e23055fcf0353e7074bd))
* **package:** pin FaceTheory v3.1.1 ([c6abf41](https://github.com/theory-cloud/theory-cloud-design/commit/c6abf41457f422bf1a4ba28ea0eb089ed1240d6a))
* **release:** back-merge main after v2.1.2 ([ece919e](https://github.com/theory-cloud/theory-cloud-design/commit/ece919ed2cd67518e6ebf8fe496bbdd85bdcbc55))

## [2.1.2](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.1...v2.1.2) (2026-05-11)


### Bug Fixes

* **release:** repair release PR workflow guards ([d10a101](https://github.com/theory-cloud/theory-cloud-design/commit/d10a1013ec9ec7430ac550ea6800eb478373fd02))

## [2.1.1](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.0...v2.1.1) (2026-05-11)


### Bug Fixes

* **release:** make all commit types release-bearing ([6fcb5bc](https://github.com/theory-cloud/theory-cloud-design/commit/6fcb5bc5a8672c1b65cb888ff5a1f771cb635aef))
* **release:** stop release PR self-triggers ([3f8981a](https://github.com/theory-cloud/theory-cloud-design/commit/3f8981a9da8e09ee3f6ac1d197a0837773e6e67a))


### Maintenance

* **package:** pin FaceTheory v3.0.0 ([0c2272c](https://github.com/theory-cloud/theory-cloud-design/commit/0c2272c1f62cda8638f29bb67f97ded7aac08a24))
* **package:** pin FaceTheory v3.1.0 ([52c878c](https://github.com/theory-cloud/theory-cloud-design/commit/52c878ccd386c5e3822d58cb928276a021417668))
* **release:** sync main into staging ([346fcd6](https://github.com/theory-cloud/theory-cloud-design/commit/346fcd6da69e247e50de2640f755483a1380d127))

## [2.1.1-rc](https://github.com/theory-cloud/theory-cloud-design/compare/v2.1.0...v2.1.1-rc) (2026-05-11)


### Bug Fixes

* **release:** make all commit types release-bearing ([6fcb5bc](https://github.com/theory-cloud/theory-cloud-design/commit/6fcb5bc5a8672c1b65cb888ff5a1f771cb635aef))


### Maintenance

* **package:** pin FaceTheory v3.0.0 ([0c2272c](https://github.com/theory-cloud/theory-cloud-design/commit/0c2272c1f62cda8638f29bb67f97ded7aac08a24))
* **package:** pin FaceTheory v3.1.0 ([52c878c](https://github.com/theory-cloud/theory-cloud-design/commit/52c878ccd386c5e3822d58cb928276a021417668))
* **release:** sync main into staging ([346fcd6](https://github.com/theory-cloud/theory-cloud-design/commit/346fcd6da69e247e50de2640f755483a1380d127))

## [2.1.0](https://github.com/theory-cloud/theory-cloud-design/compare/v2.0.0...v2.1.0) (2026-04-17)


### Features

* **pkg:** expose raw brand assets via wildcard exports subpath ([d08ff49](https://github.com/theory-cloud/theory-cloud-design/commit/d08ff496fdafd349d3c260c35dbc1f94d74035a4))
* **pkg:** expose raw brand assets via wildcard exports subpath ([2c349b7](https://github.com/theory-cloud/theory-cloud-design/commit/2c349b710177165505a72a28e63884552d8e5968))


### Bug Fixes

* **ci:** drop developer-editable files from release-pr paths-ignore ([3bbda67](https://github.com/theory-cloud/theory-cloud-design/commit/3bbda67864391c37377ed2637179623cf25a9221))
* **ci:** drop developer-editable files from release-pr paths-ignore ([dcaa2b7](https://github.com/theory-cloud/theory-cloud-design/commit/dcaa2b7f38e48d2f97234dca7a47eb4b4b39ed5b))

## [2.0.0-rc.1](https://github.com/theory-cloud/theory-cloud-design/compare/v2.0.0-rc...v2.0.0-rc.1) (2026-04-17)


### Features

* **pkg:** expose raw brand assets via wildcard exports subpath ([d08ff49](https://github.com/theory-cloud/theory-cloud-design/commit/d08ff496fdafd349d3c260c35dbc1f94d74035a4))
* **pkg:** expose raw brand assets via wildcard exports subpath ([2c349b7](https://github.com/theory-cloud/theory-cloud-design/commit/2c349b710177165505a72a28e63884552d8e5968))


### Bug Fixes

* **ci:** drop developer-editable files from release-pr paths-ignore ([3bbda67](https://github.com/theory-cloud/theory-cloud-design/commit/3bbda67864391c37377ed2637179623cf25a9221))
* **ci:** drop developer-editable files from release-pr paths-ignore ([dcaa2b7](https://github.com/theory-cloud/theory-cloud-design/commit/dcaa2b7f38e48d2f97234dca7a47eb4b4b39ed5b))

## [2.0.0-rc](https://github.com/theory-cloud/theory-cloud-design/compare/v1.0.0...v2.0.0-rc) (2026-04-17)


### ⚠ BREAKING CHANGES

* **assets:** the primary Theory Cloud mark geometry, the monochrome variants, the favicon set, and the OG card all change visibly. Every consumer app (FaceTheory, autheory, theory-mcp-server) will render a different brand surface when it re-pins the next `@theory-cloud/design` release.
* **deps:** the peer-dependency range no longer accepts FaceTheory 0.5.x. Consumer apps (FaceTheory itself, autheory, theory-mcp-server) must install `theory-cloud-facetheory-0.6.0.tgz` (or any newer `^0.6.0`) alongside the next `@theory-cloud/design` release tarball.

### Features

* **assets:** adopt new Theory Cloud mark and wordmark lockup ([585c72e](https://github.com/theory-cloud/theory-cloud-design/commit/585c72e2c0020a55b80cbb758a62575356d6e3d5))
* **deps:** bump @theory-cloud/facetheory peer to ^0.6.0 ([7e730d2](https://github.com/theory-cloud/theory-cloud-design/commit/7e730d21805c75f7e12908a2cd83216ef08492c2))

## 1.0.0 (2026-04-17)


### Features

* **assets:** complete icon asset set ([2016024](https://github.com/theory-cloud/theory-cloud-design/commit/2016024a967069cd43f65d5d5bf52a74638f67ee))
* **package:** scaffold @theory-cloud/design package ([ebd2b0e](https://github.com/theory-cloud/theory-cloud-design/commit/ebd2b0e78d6b43667638e7e0680a5c04c7941d94))
* theory-cloud-design v0.1.0 brand-pack foundation ([3a92528](https://github.com/theory-cloud/theory-cloud-design/commit/3a925289e5f7ff24335923743f0de453bf580c8c))
* **tokens:** add Core, MCP, and Auth surface variants ([efd4713](https://github.com/theory-cloud/theory-cloud-design/commit/efd471389d324dcae3bcdfa6ab6529fe78765308))
* **tokens:** add Theory Cloud base token palette ([89e2584](https://github.com/theory-cloud/theory-cloud-design/commit/89e2584ed46054e8b125a6442920149120e1cede))


### Bug Fixes

* **assets:** make OG card self-contained and render-deterministic ([f0cf83b](https://github.com/theory-cloud/theory-cloud-design/commit/f0cf83b901b409ce0c579c4a2ac60574d0c7f3b2))

## [Unreleased]

The next release will be cut by release-please when this milestone PR
merges to `main` and the subsequently opened release PR is merged.
Expected contents for the first release (`v0.1.0`):

- **Base token palette** (`@theory-cloud/design/tokens`) — dark-first
  StitchTokenSet populated with Midnight, Core Blue, Violet Signal,
  Ice White, Steel, Mist, Graphite, Phi Gold, aligned with §27.C.
- **Surface variants** — `theoryCloudCoreTokens`,
  `theoryCloudMcpTokens`, `theoryCloudAuthTokens`, composing over the
  base per §29.F Surface Accent Strategy.
- **Icon asset set** — primary SVG, Ice White and Graphite monochrome
  variants, favicon PNGs at 16 / 32 / 48 / 192 / 512 px, multi-
  resolution favicon.ico, and a 1200 × 630 OG card generated from an
  SVG master.
- **Package scaffold** — `@theory-cloud/design` with subpath exports
  for `.`, `./tokens`, `./tokens/core`, `./tokens/mcp`, `./tokens/auth`,
  `./assets`; peer-dependency on `@theory-cloud/facetheory@^0.5.0`.
- **Release pipeline** — release-please on the three-branch flow,
  producing an immutable `theory-cloud-design-${VERSION}.tgz` asset on
  each published release.

Once cut, `v0.1.0` will be pinnable at:

```
https://github.com/theory-cloud/theory-cloud-design/releases/download/v0.1.0/theory-cloud-design-0.1.0.tgz
```
