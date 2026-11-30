# Campaña de validación en Windows del predecesor (T42 y T33)

Actividad `windows-validation-campaign` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales en la segunda pasada de recuperación; **no es una
autoridad**. La evidencia canónica y el conocimiento consolidado están en las
autoridades de destino.

## Objetivo

Conservar la evidencia bruta de tres ejecuciones en Windows del Responsable (registros, códigos de salida, entorno, estado de las colas y reclamaciones) cuyo resultado está resumido en las autoridades y que no puede repetirse sin el Responsable.

## Autoridades de destino

- `doc/project-management/t42-results.rst`
- `doc/quality/experiments/t33-process-tree-termination.rst`

## Evidencia publicada

- `doc/quality/experiments/t33-windows-results-f3e041a.json`
- `doc/quality/experiments/t33-windows-results-candidate-1.json`

## Procedencia

- /mnt/user-data/uploads/qmd-validation-251126215215.7z y qmd-validation-251126215710.7z (SHA-256 2d9f24b3b73eccf68f0254b14a3852a81e0087d4850a00cb36d9675919bfedfd, idénticos) extraídos en /tmp/val2 y /tmp/val3
- /mnt/user-data/uploads/qmd-t42.7z (SHA-256 2a39a09d9da8f463709647e6f930ab0bfed7885453f9cec92accc57509656532) extraído en /tmp/t42-evidence
- /mnt/user-data/uploads/qmd-evidence-ddffe96.7z (SHA-256 ed44805969e475474a1d64fa9eeaaf6de72f675c62051ffa9a17853c384c38a8) extraído en /tmp/ev-ddffe96

## Artefactos conservados

| Ruta | Papel | SHA-256 | Origen |
|---|---|---|---|
| `runs/20261125-222227-ddffe96cb470/run.txt` | result | `1fda37d27cf9…` | `ev-ddffe96/20261125-222227-ddffe96cb470/run.txt` |
| `runs/20261125-222227-ddffe96cb470/queues/5.2/queue-state/queue.sqlite3` | result | `3b6afe14d1a8…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.2/state/queue.sqlite3` |
| `runs/20261125-222227-ddffe96cb470/queues/5.2/queue-state/ffmpeg-verification.json` | result | `bbf173c288de…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.2/state/ffmpeg-verification.json` |
| `runs/20261125-222227-ddffe96cb470/queues/5.2/queue-state/logs/queued-media-downloader.log` | result | `3a3b2721a501…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.2/state/logs/queued-media-downloader.log` |
| `runs/20261125-222227-ddffe96cb470/queues/5.7-r2/queue-state/queue.sqlite3` | result | `fcd2007561ad…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.7-r2/state/queue.sqlite3` |
| `runs/20261125-222227-ddffe96cb470/queues/5.7-r2/queue-state/ffmpeg-verification.json` | result | `bbf173c288de…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.7-r2/state/ffmpeg-verification.json` |
| `runs/20261125-222227-ddffe96cb470/queues/5.7-r2/queue-state/output-claims/079eb57db53da9f0d52c83bac472cc223f5a7000e7bd353ddcb901aad31ad0c9.claim` | result | `a2f02d309d48…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.7-r2/state/output-claims/079eb57db53da9f0d52c83bac472cc223f5a7000e7bd353ddcb901aad31ad0c9.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.7-r2/queue-state/logs/queued-media-downloader.log` | result | `3cad1f086859…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.7-r2/state/logs/queued-media-downloader.log` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/queue.sqlite3` | result | `48465ed951b0…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/queue.sqlite3` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/ffmpeg-verification.json` | result | `bbf173c288de…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/ffmpeg-verification.json` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/output-claims/3e7ba3ac1420869626b4738dbdc1cb1f7be3297f13308be68ee0f53dbf0ddc0e.claim` | result | `7a245536ce7e…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/output-claims/3e7ba3ac1420869626b4738dbdc1cb1f7be3297f13308be68ee0f53dbf0ddc0e.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/output-claims/f7dd5637801f340874f224bb697fec14a3cc18195d3e61c04aee1d6c9edf78e4.claim` | result | `3e3f9679d31e…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/output-claims/f7dd5637801f340874f224bb697fec14a3cc18195d3e61c04aee1d6c9edf78e4.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/output-claims/8d3e940e13fa8c9c497ba0cae9d9d898913b0596c931db6a56ccd891c607ebc7.claim` | result | `a88644223423…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/output-claims/8d3e940e13fa8c9c497ba0cae9d9d898913b0596c931db6a56ccd891c607ebc7.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/output-claims/636abdb67605951c4853b47694511355353a144d459a6b9e218a833832b8ec89.claim` | result | `6c9ee7b5625c…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/output-claims/636abdb67605951c4853b47694511355353a144d459a6b9e218a833832b8ec89.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/output-claims/3a82780550fc70daaa319fba174ac0f4207ca0dcad580e40f170fba612b843d9.claim` | result | `3e035e09d499…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/output-claims/3a82780550fc70daaa319fba174ac0f4207ca0dcad580e40f170fba612b843d9.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/output-claims/724e689c42b8fd0c67cc18ac94476b9e73d4fcb816c2fb7dffaa7aae8f9ee88d.claim` | result | `26dfeb08f5b6…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/output-claims/724e689c42b8fd0c67cc18ac94476b9e73d4fcb816c2fb7dffaa7aae8f9ee88d.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/output-claims/aa4170b3b3c71e2533fc105ec6d680e3210756d18c49cb629fa69309e4cb39d3.claim` | result | `25886a41d395…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/output-claims/aa4170b3b3c71e2533fc105ec6d680e3210756d18c49cb629fa69309e4cb39d3.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/output-claims/a2682e519cf9808fb31de784adbd5e4826290c1ac4c66710beb3231f3a56e638.claim` | result | `2c14feae8124…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/output-claims/a2682e519cf9808fb31de784adbd5e4826290c1ac4c66710beb3231f3a56e638.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/output-claims/07454234c17fcea4cb4cbd3ff14bec1371446f2b7dc1ed949dabd83a985e5d24.claim` | result | `837352191934…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/output-claims/07454234c17fcea4cb4cbd3ff14bec1371446f2b7dc1ed949dabd83a985e5d24.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/output-claims/2ae56f4a173b8a9236431dcbd30a23e87ce6ea152c750619338377b1f3806f19.claim` | result | `61942b3ff136…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/output-claims/2ae56f4a173b8a9236431dcbd30a23e87ce6ea152c750619338377b1f3806f19.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/output-claims/b22fd9730a6b8a6d25d090d1a03fa0379aca034686cc5836b96007b92ace44fb.claim` | result | `0201bdd466e1…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/output-claims/b22fd9730a6b8a6d25d090d1a03fa0379aca034686cc5836b96007b92ace44fb.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/output-claims/c5fcf4b173e3fa74b526926e263ac2791ab2b793cf1777739ef51242bb6251a1.claim` | result | `b5cd28316d04…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/output-claims/c5fcf4b173e3fa74b526926e263ac2791ab2b793cf1777739ef51242bb6251a1.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/output-claims/d6e2b959b35c7583bb5bf89282da524ebb16acb6f9f3009246e5c47fc2f95c22.claim` | result | `c9d1dc3329de…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/output-claims/d6e2b959b35c7583bb5bf89282da524ebb16acb6f9f3009246e5c47fc2f95c22.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.5/queue-state/logs/queued-media-downloader.log` | result | `855c8b033cb0…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.5/state/logs/queued-media-downloader.log` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/queue.sqlite3` | result | `73305c344487…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/queue.sqlite3` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/ffmpeg-verification.json` | result | `bbf173c288de…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/ffmpeg-verification.json` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/output-claims/c30ccca2fd26250a658e20a5108217b09bc43b73b67235e311a5a596d2c9d031.claim` | result | `928536a5d27d…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/output-claims/c30ccca2fd26250a658e20a5108217b09bc43b73b67235e311a5a596d2c9d031.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/output-claims/f4d3ca520fa0c3cbf499bd4a0defb11db44ecccc2a3a7b94b31b56e2b54492db.claim` | result | `575c69d5c0b3…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/output-claims/f4d3ca520fa0c3cbf499bd4a0defb11db44ecccc2a3a7b94b31b56e2b54492db.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/output-claims/77c32c3a59712f227ea1db378d3d6c68c7f36ce582b8165fb49e4d79ad82fb84.claim` | result | `47812c2732df…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/output-claims/77c32c3a59712f227ea1db378d3d6c68c7f36ce582b8165fb49e4d79ad82fb84.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/output-claims/e404138f7fe566bf0e1df4d1498c05b83f9aa196d1c840520f78ece9a4ac9096.claim` | result | `2ad94801d960…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/output-claims/e404138f7fe566bf0e1df4d1498c05b83f9aa196d1c840520f78ece9a4ac9096.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/output-claims/791113c90a4e2f969874d2195e0bd50ac7e19717973c6ee7d584302cc8b7f8cb.claim` | result | `fe2291f97187…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/output-claims/791113c90a4e2f969874d2195e0bd50ac7e19717973c6ee7d584302cc8b7f8cb.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/output-claims/2bf6197776b777faf1af4b7c70cd642cc51d8e2ed247075bc62ff6832a0f0c68.claim` | result | `f60b8aa315ad…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/output-claims/2bf6197776b777faf1af4b7c70cd642cc51d8e2ed247075bc62ff6832a0f0c68.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/output-claims/b187937f80574287b0c4c2335da00f1503b824aaafe9ab0813013aa61e005590.claim` | result | `c26456ad5df4…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/output-claims/b187937f80574287b0c4c2335da00f1503b824aaafe9ab0813013aa61e005590.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/output-claims/8bca942bf4d4fe92b3ae9343fec4fae0910e83687e7a31b6b6ebcf9419627f85.claim` | result | `d851791e6a71…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/output-claims/8bca942bf4d4fe92b3ae9343fec4fae0910e83687e7a31b6b6ebcf9419627f85.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/output-claims/010f6606f1a617673b6708b9c2fd60b403589d8e54fbe69a670a3f6a40540a5b.claim` | result | `1b56ef9d92fc…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/output-claims/010f6606f1a617673b6708b9c2fd60b403589d8e54fbe69a670a3f6a40540a5b.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/output-claims/9b18a64af441e4e94317ab6b897d532ac476d526bbd6403a864344a500d0f664.claim` | result | `0a47672d24c0…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/output-claims/9b18a64af441e4e94317ab6b897d532ac476d526bbd6403a864344a500d0f664.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/output-claims/40c9329aabc1e3e8b6ae0178cbd5e5e486f896abdb3e52802303a3730bf62f35.claim` | result | `89dac528e12d…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/output-claims/40c9329aabc1e3e8b6ae0178cbd5e5e486f896abdb3e52802303a3730bf62f35.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/output-claims/2232acc2e0168be9ca4f3860477e31e87f9b160fc89093c4b4167cd17c880a70.claim` | result | `479d939f4532…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/output-claims/2232acc2e0168be9ca4f3860477e31e87f9b160fc89093c4b4167cd17c880a70.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/output-claims/e74ce5c3a326aec1e2f2df9e5b1330c0119b9f455025686c7f143079e99c20c4.claim` | result | `1feb07f5ca06…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/output-claims/e74ce5c3a326aec1e2f2df9e5b1330c0119b9f455025686c7f143079e99c20c4.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.4/queue-state/logs/queued-media-downloader.log` | result | `b05c770ad48d…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.4/state/logs/queued-media-downloader.log` |
| `runs/20261125-222227-ddffe96cb470/queues/5.7/queue-state/queue.sqlite3` | result | `f88940cc8208…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.7/state/queue.sqlite3` |
| `runs/20261125-222227-ddffe96cb470/queues/youtube-check/queue-state/queue.sqlite3` | result | `7c4c235c30ee…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/youtube-check/state/queue.sqlite3` |
| `runs/20261125-222227-ddffe96cb470/queues/youtube-check/queue-state/ffmpeg-verification.json` | result | `bbf173c288de…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/youtube-check/state/ffmpeg-verification.json` |
| `runs/20261125-222227-ddffe96cb470/queues/youtube-check/queue-state/logs/queued-media-downloader.log` | result | `b3e87c0cfa63…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/youtube-check/state/logs/queued-media-downloader.log` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/queue.sqlite3` | result | `62c32d5d4d44…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/queue.sqlite3` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/ffmpeg-verification.json` | result | `bbf173c288de…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/ffmpeg-verification.json` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/276dbbee7e688eb0c019920a67e1ceaa76f2614efb23c1efb899a36c64d18abc.claim` | result | `4016d114ce2f…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/276dbbee7e688eb0c019920a67e1ceaa76f2614efb23c1efb899a36c64d18abc.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/c8c13b389ab487f3995f5ca98b8dae3b62fb376389f9406957cb6b5c2e5836b9.claim` | result | `f9f4e1323515…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/c8c13b389ab487f3995f5ca98b8dae3b62fb376389f9406957cb6b5c2e5836b9.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/b645d4e02548db9bed00f59a30dad02c5bb326bcd826c5b84ffa945e6b81bcdb.claim` | result | `ce7b9c2a8ec8…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/b645d4e02548db9bed00f59a30dad02c5bb326bcd826c5b84ffa945e6b81bcdb.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/ce94bde5e6729b7d752e23dca83e4a8e55a58f179e43e8cdc66317603e74f93a.claim` | result | `e74a1f57b69a…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/ce94bde5e6729b7d752e23dca83e4a8e55a58f179e43e8cdc66317603e74f93a.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/72d11813511ac3a1dc674ddd33629b86c66b7667cdb47110aeb7be6857462253.claim` | result | `a3fef1ceddf6…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/72d11813511ac3a1dc674ddd33629b86c66b7667cdb47110aeb7be6857462253.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/4c3ac688720d42f924aefce9b53b154376afb14b7fbadcbf189871ec9b97653a.claim` | result | `ca85740f8bdc…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/4c3ac688720d42f924aefce9b53b154376afb14b7fbadcbf189871ec9b97653a.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/c49960c9fad71e8206a5699a0ef1ce749060b99c439e8f01bbdda0ee9a016111.claim` | result | `fe8cba63e22a…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/c49960c9fad71e8206a5699a0ef1ce749060b99c439e8f01bbdda0ee9a016111.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/f8c45eeb550306c97f0c675c5c43c9ad733b1a895d73578f799b2fa117e82b95.claim` | result | `a50969eb1686…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/f8c45eeb550306c97f0c675c5c43c9ad733b1a895d73578f799b2fa117e82b95.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/c8b770e422dddf2087a5a5ebf45f7f2282f5cf66d3af2eea8f4a65e414e59db4.claim` | result | `8a3b7640c61d…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/c8b770e422dddf2087a5a5ebf45f7f2282f5cf66d3af2eea8f4a65e414e59db4.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/8cf20b33e4e4f73b484c94ea7734d60832287163a47aca34cee635eb2cc5923c.claim` | result | `7e6c7360964b…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/8cf20b33e4e4f73b484c94ea7734d60832287163a47aca34cee635eb2cc5923c.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/7e24643cb432bc57e5dfcd12e64f9da591e56538054f4fdb22bef9346d5ed706.claim` | result | `2a4a27cceda6…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/7e24643cb432bc57e5dfcd12e64f9da591e56538054f4fdb22bef9346d5ed706.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/debf3258875fca653bf0bed8c334acdc793aca8990005b071cbe0912119ffd94.claim` | result | `796c2233e8e4…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/debf3258875fca653bf0bed8c334acdc793aca8990005b071cbe0912119ffd94.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/c6c1d03e393b688d816d0fa3da6aaa56c68372758e6e631113bf7badfacc9840.claim` | result | `e2ac85df0b43…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/c6c1d03e393b688d816d0fa3da6aaa56c68372758e6e631113bf7badfacc9840.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/3b85a80a53ec473d61e9f876ad38563f3573fb4891388942e95bc1962afce57a.claim` | result | `a80439ecd43a…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/3b85a80a53ec473d61e9f876ad38563f3573fb4891388942e95bc1962afce57a.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/67b26b58f121ebfedbef5e7bbab119e4a59e395e614ad8517fb823900b7cea36.claim` | result | `d974770b7ba1…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/67b26b58f121ebfedbef5e7bbab119e4a59e395e614ad8517fb823900b7cea36.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/output-claims/fdad83d7b6b55f5225d351a06ab6b449c5dab34145eacebc04d517e2cd101093.claim` | result | `8c727b15ad10…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/output-claims/fdad83d7b6b55f5225d351a06ab6b449c5dab34145eacebc04d517e2cd101093.claim` |
| `runs/20261125-222227-ddffe96cb470/queues/5.3/queue-state/logs/queued-media-downloader.log` | result | `5222e41d06fc…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.3/state/logs/queued-media-downloader.log` |
| `runs/20261125-222227-ddffe96cb470/queues/5.7-r3/queue-state/queue.sqlite3` | result | `773d64f6e559…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.7-r3/state/queue.sqlite3` |
| `runs/20261125-222227-ddffe96cb470/queues/5.7-r3/queue-state/ffmpeg-verification.json` | result | `bbf173c288de…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.7-r3/state/ffmpeg-verification.json` |
| `runs/20261125-222227-ddffe96cb470/queues/5.7-r3/queue-state/logs/queued-media-downloader.log` | result | `40bb7d85b0f0…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/5.7-r3/state/logs/queued-media-downloader.log` |
| `runs/20261125-222227-ddffe96cb470/queues/diagnose/queue-state/queue.sqlite3` | result | `11838e0f94da…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/diagnose/state/queue.sqlite3` |
| `runs/20261125-222227-ddffe96cb470/queues/diagnose/queue-state/ffmpeg-verification.json` | result | `bbf173c288de…` | `ev-ddffe96/20261125-222227-ddffe96cb470/queues/diagnose/state/ffmpeg-verification.json` |
| `runs/20261125-222227-ddffe96cb470/evidence/queue-5.2.log` | result | `fc1b0a19a50c…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/queue-5.2.log` |
| `runs/20261125-222227-ddffe96cb470/evidence/queue-5.7-r2.log` | result | `36d223e81d0c…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/queue-5.7-r2.log` |
| `runs/20261125-222227-ddffe96cb470/evidence/queue-5.3.log` | result | `2a3d8f491d8e…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/queue-5.3.log` |
| `runs/20261125-222227-ddffe96cb470/evidence/diagnose.log` | result | `5ca9ed84dabd…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/diagnose.log` |
| `runs/20261125-222227-ddffe96cb470/evidence/queue-5.2-2.log` | result | `ec9634f9239f…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/queue-5.2-2.log` |
| `runs/20261125-222227-ddffe96cb470/evidence/queue-5.5.log` | result | `1e9cb09bed4c…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/queue-5.5.log` |
| `runs/20261125-222227-ddffe96cb470/evidence/queue-5.4.log` | result | `07df74dbf555…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/queue-5.4.log` |
| `runs/20261125-222227-ddffe96cb470/evidence/environment.txt` | result | `dfd09e049849…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/environment.txt` |
| `runs/20261125-222227-ddffe96cb470/evidence/suite-pytest-windows.log` | result | `2ba18d15de37…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/suite-pytest-windows.log` |
| `runs/20261125-222227-ddffe96cb470/evidence/dependencies.log` | result | `5cc3476423c5…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/dependencies.log` |
| `runs/20261125-222227-ddffe96cb470/evidence/downloaded-files.csv` | result | `78cfeeaf8995…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/downloaded-files.csv` |
| `runs/20261125-222227-ddffe96cb470/evidence/queue-5.7-r2-recovered.log` | result | `bc726a1ecf52…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/queue-5.7-r2-recovered.log` |
| `runs/20261125-222227-ddffe96cb470/evidence/processes-5.7-r2-after-abort.txt` | result | `fae6a41f3a39…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/processes-5.7-r2-after-abort.txt` |
| `runs/20261125-222227-ddffe96cb470/evidence/exit-codes.txt` | result | `0a39f140f132…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/exit-codes.txt` |
| `runs/20261125-222227-ddffe96cb470/evidence/suite-run-checks.log` | result | `20bbb1667c40…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/suite-run-checks.log` |
| `runs/20261125-222227-ddffe96cb470/evidence/queue-5.7-r3-purge.log` | result | `028f7b2bc771…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/queue-5.7-r3-purge.log` |
| `runs/20261125-222227-ddffe96cb470/evidence/queue-5.7-r3.log` | result | `028f7b2bc771…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/queue-5.7-r3.log` |
| `runs/20261125-222227-ddffe96cb470/evidence/queue-5.7.log` | result | `60dd71052261…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/queue-5.7.log` |
| `runs/20261125-222227-ddffe96cb470/evidence/queue-5.6.log` | result | `4a6f467d4260…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/queue-5.6.log` |
| `runs/20261125-222227-ddffe96cb470/evidence/suite-pytest-network.log` | result | `21fbe1226a34…` | `ev-ddffe96/20261125-222227-ddffe96cb470/evidence/suite-pytest-network.log` |
| `runs/t42-candidate-1/queues/5.1/queue-state/queue.sqlite3` | result | `771936ddf96f…` | `t42-evidence/qmd-t42/t42-candidate-1/queues/5.1/state/queue.sqlite3` |
| `runs/t42-candidate-1/queues/5.1/queue-state/ffmpeg-verification.json` | result | `bbf173c288de…` | `t42-evidence/qmd-t42/t42-candidate-1/queues/5.1/state/ffmpeg-verification.json` |
| `runs/t42-candidate-1/queues/5.1/queue-state/output-claims/2e80efd00389bcbb0adbe4b5e48a713bb65c93056f1727c1c1efd89a638c348d.claim` | result | `3eeccede55bb…` | `t42-evidence/qmd-t42/t42-candidate-1/queues/5.1/state/output-claims/2e80efd00389bcbb0adbe4b5e48a713bb65c93056f1727c1c1efd89a638c348d.claim` |
| `runs/t42-candidate-1/queues/5.1/queue-state/logs/queued-media-downloader.log` | result | `bf1247b32068…` | `t42-evidence/qmd-t42/t42-candidate-1/queues/5.1/state/logs/queued-media-downloader.log` |
| `runs/t42-candidate-1/evidence/step3-pytest-network.log` | result | `00254e1629ea…` | `t42-evidence/qmd-t42/t42-candidate-1/evidence/step3-pytest-network.log` |
| `runs/t42-candidate-1/evidence/environment.txt` | result | `d247fa537552…` | `t42-evidence/qmd-t42/t42-candidate-1/evidence/environment.txt` |
| `runs/t42-candidate-1/evidence/step3-pytest-windows.log` | result | `7d7473c9fa7c…` | `t42-evidence/qmd-t42/t42-candidate-1/evidence/step3-pytest-windows.log` |
| `runs/t42-candidate-1/evidence/step4-t33-experiment.log` | result | `7358c13980c6…` | `t42-evidence/qmd-t42/t42-candidate-1/evidence/step4-t33-experiment.log` |
| `runs/t42-candidate-1/evidence/exit-codes.txt` | result | `da6979225e38…` | `t42-evidence/qmd-t42/t42-candidate-1/evidence/exit-codes.txt` |
| `runs/t42-candidate-1/evidence/step3-run-checks.log` | result | `e7efd0426710…` | `t42-evidence/qmd-t42/t42-candidate-1/evidence/step3-run-checks.log` |
| `runs/t42-candidate-1/evidence/queue-5.1.log` | result | `432ef4aab062…` | `t42-evidence/qmd-t42/t42-candidate-1/evidence/queue-5.1.log` |
| `runs/t42-candidate-1/evidence/candidate.txt` | result | `d807ed575957…` | `t42-evidence/qmd-t42/t42-candidate-1/evidence/candidate.txt` |
| `runs/20261125-214035-f3e041a1dafe/run.txt` | result | `31175bcc390c…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/run.txt` |
| `runs/20261125-214035-f3e041a1dafe/queues/5.1/queue-state/queue.sqlite3` | result | `660152638bac…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/queues/5.1/state/queue.sqlite3` |
| `runs/20261125-214035-f3e041a1dafe/queues/5.1/queue-state/ffmpeg-verification.json` | result | `bbf173c288de…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/queues/5.1/state/ffmpeg-verification.json` |
| `runs/20261125-214035-f3e041a1dafe/queues/5.1/queue-state/output-claims/bfeb83b48690fcacb1d8760d000ea60198faf1687ad168e5b54e487f7679a49f.claim` | result | `d77aa047ee79…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/queues/5.1/state/output-claims/bfeb83b48690fcacb1d8760d000ea60198faf1687ad168e5b54e487f7679a49f.claim` |
| `runs/20261125-214035-f3e041a1dafe/queues/5.1/queue-state/output-claims/2d418931ec57d090daffc167d3d02f3e8a9ecd1bf03c540bbe2f6d77ad2cbb44.claim` | result | `3874974fac27…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/queues/5.1/state/output-claims/2d418931ec57d090daffc167d3d02f3e8a9ecd1bf03c540bbe2f6d77ad2cbb44.claim` |
| `runs/20261125-214035-f3e041a1dafe/queues/5.1/queue-state/logs/queued-media-downloader.log` | result | `32247cdfb3de…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/queues/5.1/state/logs/queued-media-downloader.log` |
| `runs/20261125-214035-f3e041a1dafe/queues/diagnose/queue-state/queue.sqlite3` | result | `11838e0f94da…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/queues/diagnose/state/queue.sqlite3` |
| `runs/20261125-214035-f3e041a1dafe/queues/diagnose/queue-state/ffmpeg-verification.json` | result | `bbf173c288de…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/queues/diagnose/state/ffmpeg-verification.json` |
| `runs/20261125-214035-f3e041a1dafe/evidence/diagnose.log` | result | `5ca9ed84dabd…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/evidence/diagnose.log` |
| `runs/20261125-214035-f3e041a1dafe/evidence/environment.txt` | result | `04d41c125380…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/evidence/environment.txt` |
| `runs/20261125-214035-f3e041a1dafe/evidence/suite-pytest-windows.log` | result | `7b78c5fc53a4…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/evidence/suite-pytest-windows.log` |
| `runs/20261125-214035-f3e041a1dafe/evidence/dependencies.log` | result | `5cc3476423c5…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/evidence/dependencies.log` |
| `runs/20261125-214035-f3e041a1dafe/evidence/process-tree-termination.log` | result | `736511ff2c89…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/evidence/process-tree-termination.log` |
| `runs/20261125-214035-f3e041a1dafe/evidence/exit-codes.txt` | result | `150aa6fd296b…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/evidence/exit-codes.txt` |
| `runs/20261125-214035-f3e041a1dafe/evidence/suite-run-checks.log` | result | `e23d65bf420d…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/evidence/suite-run-checks.log` |
| `runs/20261125-214035-f3e041a1dafe/evidence/queue-5.1.log` | result | `8f382d03a62a…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/evidence/queue-5.1.log` |
| `runs/20261125-214035-f3e041a1dafe/evidence/suite-pytest-network.log` | result | `5eca3ac30cab…` | `val2/qmd-validation/runs/20261125-214035-f3e041a1dafe/evidence/suite-pytest-network.log` |

Los nombres de origen se conservan (identidad por nombre y SHA-256), aunque no
sigan *kebab-case*.

## Cómo reproducir

- No reproducible sin una nueva ejecución del Responsable en Windows: la carpeta conserva lo que esas ejecuciones registraron.
- Los JSON t33 de cada ejecución son idénticos (blob Git) a la evidencia publicada y no se duplican aquí.

## Limitaciones

- Los medios descargados (Me at the zoo, .webm y .opus) son contenido de terceros y no se conservan; su SHA-256 está en recovery-inventory/inventory.tsv.
- El directorio state/ de cada cola se renombra a queue-state/ porque .gitignore ignora state/ sin ancla; la ruta original figura en el manifiesto.
- Los archivos -wal y -shm vacíos o versionados no se copian (blob idéntico en la historia).
- t42-candidate-1/evidence/step3-run-checks.log contiene en una ruta el nombre de la cuenta local de Windows, que ya figura en los dos JSON t33 publicados.

## No conservado (con disposición)

- Disposición archivo por archivo, agregada por directorio de origen y regla:
  `recovery-inventory/inventory.tsv` (filas de los directorios de procedencia).

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
