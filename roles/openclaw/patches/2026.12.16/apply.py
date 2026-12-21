#!/usr/bin/env python3
"""Apply the OpenClaw 2026.12.16 FreeBSD compatibility patches."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import tempfile


SQLITE_IDENTITY_PATCHES = (
    (
        'dist/sqlite-worker-identity-kzL74rET.mjs',
        'b2aff19891d3d8ef8a30cd9956237e1cb1729427248aff5d6fb476fef35e8b3b',
        '9abb389dc35ab55b7e1f89a2fcbbd327ede910915934330e18554c61c7af875c',
        1,
    ),
    (
        'dist/sqlite-database-admission-TBzHhQ5c.mjs',
        'a9e212f939372ee0993a5af224bb39ab428a4af25cd4b9a50f95abb649b06521',
        'effe1cfa5b359c6f2daa98d6c9ceaabe9695f9772af92fd1e13414f565119a00',
        1,
    ),
    (
        'dist/sqlite-database-admission-record-BmgnPfbP.mjs',
        '9ed668e071484ef7262abd9daae2ad52e8599370d13ef82bc5c9d98d82e99363',
        '7abe693d8c9bc6dce80ac2bcf4dab992986366f7106a1ee3919e82a62bdf655f',
        1,
    ),
    (
        'dist/openclaw-state-db-B6e1gU1e.mjs',
        '2183c6e8e38644e14d3a0e427bd37a6f0c58186ef2bda9fc908a2afa9005e2bf',
        '7fd2307b788e9c6a1bce3f5c299892ca3fab3a73768b0b2a6869991d7acd6c7a',
        2,
    ),
    (
        'dist/managed-handoff-runtime.mjs',
        'bdc41902b0562f87a949b87d6ecbe08de598abd3249365ba585965e75ce28e52',
        'dff0d7441a984ee20ec9d97519f62c880f14b2c6ba6349327a5ed8e01a9a1768',
        5,
    ),
    (
        'dist/package-update-activation-recovery.mjs',
        '20d9e858bba58f1867703036098d2656a35c5b17c90a5565368572236e4b01a8',
        '9b4b6135721ee6e66447b60e877144d99e6c98a6f9ed515b8ff53180a364c4ef',
        5,
    ),
    (
        'dist/agents/code-mode-node.worker-logger-file-worker-DYpEe0DC.mjs',
        '0b7772a76284ca084ba2e221ec7bb6ca9c3be54b977a7c509cf7618060d6725f',
        'a0e142ffa6d88dc1e5c5563f0579c8b4d5b3995f2dc84e57fd2c21afecde96da',
        1,
    ),
    (
        'dist/agents/code-mode-node.worker.js',
        '15d8a2a32401119ead03a64ac8d6137d25bd44c0dbd88905e829d816e3825fd6',
        '84ee20eeebe16145cb38c6f68a017b1817cc23df5b18c67d08f7d4f8df865d37',
        2,
    ),
    (
        'dist/agents/harness/native-hook-relay-client.worker.js',
        '2e6609de1aa879b49abae9b0d1a675ebae4d362133ad1d7feb235cf98416905b',
        'db8d8181f589aa4b6e9b4421fc913510f8b56ceb8e05ee1f88589a91d737a9bc',
        3,
    ),
    (
        'dist/agents/identity-avatar-file.worker-logger-file-worker-COuy5Wpy.mjs',
        '81629d6677c1acff7e2fc43f168fe86f9164bb35e087c8e0b7b965d37809ca0e',
        'd81c52228f7b3c6de68a6ac95a7d1571c2bf9a338f4c564a42056418488ce80f',
        1,
    ),
    (
        'dist/agents/identity-avatar-file.worker.js',
        '20d2866ee67d1ffe18c3127c6e78e8489194a25dd598fc1a842bf824e48f50b7',
        '1c891298698343c5aace813f8a467dd534f696e849ca63e9d7a7ac5b9628a904',
        2,
    ),
    (
        'dist/agents/identity-file.worker-logger-file-worker-QKbXZqob.mjs',
        'baf72ca8b045af60a5347a2210c1e5da314e9d1ae55f9fa42d6c717c0667ee40',
        '7871f0f92133f5450f8d712034632fd93cca0092473748ba54d4b6fffe9be1cf',
        1,
    ),
    (
        'dist/agents/identity-file.worker.js',
        '1763ca16cce0ccdd3c0b9d9f9d66c94df874954bf8c1c08008dda57e3dd424b0',
        'bf6dd2da43a88abb0a9ab48a145e08ebe1c9fefc9ac3f0fb853feb556449c8c0',
        2,
    ),
    (
        'dist/agents/plugin-model-catalog-read.worker-worker-task-pool-BQbw_QJi.mjs',
        '5082c234bf6aa5b35fc5191c7c6b00b5270259f985caf67dc431677db0f72b86',
        'c300f7a17480e4bf0a1607c3dc765bd54cf3d17a1ba796f9b62c7ea7876d3766',
        3,
    ),
    (
        'dist/agents/sessions/tools/file-tool-planning.worker-logger-file-worker-Gc_82LTz.mjs',
        '6a6c294b32b9773af3a2da9a1ae679d0b6e6a8a3ae2755e3d5ee2bb340b671d5',
        '3805b4cdae8f6789d852ee3e7761b39eb5a4bcca5eda353a25514375219b6364',
        1,
    ),
    (
        'dist/agents/sessions/tools/file-tool-planning.worker.js',
        '404f028581a92daeab48a1fca151b45f7e208083f88bfdcbb3d757049341ce2a',
        '8201654ba0f1bff0667093fa82e93b19df269d18353bf9bd198003625216c491',
        2,
    ),
    (
        'dist/canvas/widget-script-syntax.worker-logger-file-worker-BkCosu8I.mjs',
        'c4dda1ccc69f56038e7ceb050a9b64decfe2717f682a2b6b6d53790d73c3d3ea',
        '9964918700de89bbdfa0596da463e69b363fb041fc1393816ee8e25c65e1368b',
        1,
    ),
    (
        'dist/canvas/widget-script-syntax.worker.js',
        'd2d860977f245e7d1349ee16620278ec3d35920f6b2f41757f01468dc397cc2d',
        '43be5476880323163e5e0e7fac53e0c2d87fd08eab27b914a5d5eb31b839f9c3',
        2,
    ),
    (
        'dist/config/sessions/disk-budget.worker-agent-database-preparation-context-CEjdKlYN.mjs',
        'af12a4d90a382e336de7a8cb98ac5d4b2a9f8e94aff1473dd50d4bf240947dd2',
        '58ed244c1b3082f16885bc49d8430ac083763b90ebffc7bd19706f2bf043e8d4',
        2,
    ),
    (
        'dist/config/sessions/disk-budget.worker-openclaw-state-maintenance-context-DBdCiHpF.mjs',
        '6ce04363203a6d6fb825f372e72ee03653af47bb5ce01db7521b30f0ee303133',
        '640d2add65615a32d83c12f4b9ab16d91dcedcfb0abb31d9f4f0e0fb6781b01a',
        2,
    ),
    (
        'dist/config/sessions/disk-budget.worker-sqlite-worker-operation-scope-9_l1gtZ0.mjs',
        '92b0946e3b7e6689801b6abef046d3d797e058df9bb6c77899938c8f3329485a',
        '3800a254f7b73d76f3276ae128eb6835de5c23fe2df8bf2c0ad8acbdacf5324c',
        1,
    ),
    (
        'dist/config/sessions/session-transcript-reconcile.worker-worker-task-pool-CsCJE7wo.mjs',
        '41d46af06ad3c08c60ee18345bd1fc61427422c22248f6ddfbb5493d626a1b45',
        '551da4358349bc4f3c727450511646991aa0a4d7d4c7eaaeee1e7928ef749ee4',
        3,
    ),
    (
        'dist/config/sessions/session-transcript-reconcile.worker.js',
        '1e02abef4eb9fd7e0a26b11796ec485f6944a18ecaefa94cbc0a336c5ab2c68e',
        '03f110d1da3dae69a6143f5f8997135949dfe360078310d36636d67a8c63c855',
        2,
    ),
    (
        'dist/cron/store/read-only.worker-linux-exec-cgroup-DDCAtyzD.mjs',
        'd1b1e59cea52b80ff3535a5f2b6004b6e9f18c71e7eb211328dd7e90a9aae36b',
        '36736a76da7524f7a22aca8424e87489846e7852cb1188223ec6933c29148d73',
        3,
    ),
    (
        'dist/gateway/control-ui-file.worker-logger-file-worker-DkIklHqU.mjs',
        '4041bfeae002ae9ddfd99002eca4e311ec214613142fe49f4b286fd47a0754ba',
        'c4b3a3c59249accb53de4442a58a7acbb699804a4b54c6934af2ee36edec5492',
        1,
    ),
    (
        'dist/gateway/control-ui-file.worker.js',
        'f12417c927fd48cc8ad01164f3d850dcacc25da361f7d807a4b0bece59dfc092',
        '0d70bd438aa80bd48c7df51506b66ccec1b50ba0f40c85b8973335cdbc2cc421',
        2,
    ),
    (
        'dist/gateway/control-ui-public-session-card.worker-logger-file-worker-CUUlt22g.mjs',
        '0ec7da0657ad08114e8c9e2424454645516f00a60124a65550ea3a9eab004026',
        'e4edbab5ef5bc0a4eb99bb37cf9ac20719a28b2d412cbd52626f9ecfbbbda245',
        1,
    ),
    (
        'dist/gateway/control-ui-public-session-card.worker.js',
        'dd5fdf9262fed5a01a0b507c3b4f09a28ea2be2f2e5211a6839a7c6b25011881',
        'e913f79c0c235ddfda61843078a6612b51ddf7a849f6097187c2bb59409da815',
        2,
    ),
    (
        'dist/gateway/cron-stream-matcher.worker-logger-file-worker-DYRbyjmQ.mjs',
        '684e78f5823a73c0382d3a5cfbaab40df8ea01e8dbff4640c8efc63b6f385248',
        'ed161a9db4c1adb7f07a950a317d001265dd763e4bfd8a90c20af5fa9f5324e1',
        1,
    ),
    (
        'dist/gateway/cron-stream-matcher.worker.js',
        '8fab84016bf149f89f4b79c4ba0a594c644daa2d44e828aa391becd4e14b11f8',
        'ced702d05d9ecda24ef674306c33e37e0a94b6185fa7f648c6fb7b58f0ffa57d',
        2,
    ),
    (
        'dist/infra/exec-realpath.worker-logger-file-worker-BpvLv8f4.mjs',
        '0516c20cf34a1e24847317db3437698a29fcd2ff3c3cc4dfcfa2a2564b60b445',
        '3e8f7680d667a40cfa6daa6474b6adcae74f3f4868728b6566f6efccfd225ff2',
        1,
    ),
    (
        'dist/infra/exec-realpath.worker.js',
        '0cec52ad3e3882afe0f6046ec291bcdb0fccb515d3109e0523747d5fb8b65e91',
        '0d134f68c424e9aea19f4df678e1784f18ee2fdec03f49246deaf65d7b2d2935',
        2,
    ),
    (
        'dist/infra/fs-safe-copy.worker-runtime-CCLCHjx3.mjs',
        '1ab7153b3fd8e22da05e76b5b33d4ad71ce2ec672e06fe4a7694accce79f5559',
        '6d60aef00d8bbecbc6d0faba993c66db24d1aaa59f01cc9d7f788aa81fc7a54d',
        2,
    ),
    (
        'dist/infra/fs-safe-copy.worker-sqlite-database-admission-SiVhYnZo.mjs',
        '27cc2200701a99a029c1af9dce1349d378e56fd374645c0545d27d5255d1cc2b',
        'e27ca766631d30b07122e5d4699f5496525d41768fed5dfeff9d7aff561b5fed',
        1,
    ),
    (
        'dist/infra/fs-safe-copy.worker-sqlite-reader-lifecycle-DVbnYv_5.mjs',
        'a2bbafc04e3167eb6c0250908d6ce5ad62361c45e562864a3d5d28c96cf44cf6',
        'a8cfb58eb3611046fe5aba56a01e79d50bbd7eb362380f572add08637eb0e3ca',
        2,
    ),
    (
        'dist/infra/git-operation.worker-sqlite-database-admission-7jp-yNU8.mjs',
        '9158e8864ba3d01a7ab44db037a2c2d0ac1a6d6351312e54f465c09733ba5787',
        '72417c04256eb3e7b3f2aeda9f151cb0fd39f5eecfbb2560063a3350cf05faf8',
        1,
    ),
    (
        'dist/infra/git-operation.worker.js',
        'ad999971f738576b65495b2020a1dea3d8adde434222ba5d87cbcf837d2572e1',
        '0f9832c6d6c5980eba44f537aaf3d50c79221fdb9650884ecd2d07272b181cd1',
        2,
    ),
    (
        'dist/infra/secret-file-read.worker-logger-file-worker-DbuBab01.mjs',
        '5c865593726d097b40b9f08edab97f7e97e26ee83bf0ebd71490544b39b5976b',
        '18e200b5b9be00813ea5b608eaeb1523e77330a214707bd561028c753ca61310',
        1,
    ),
    (
        'dist/infra/secret-file-read.worker.js',
        'c860efbac9e6c7fe6e7308d0c392ded28d4328459f00fbe8eaf6c88f43033c65',
        'd5309c3458cc6a24979b3ec622453d5d1b390e520277a1b95afd5ca50c6215a5',
        2,
    ),
    (
        'dist/infra/shared-worker-host-openclaw-state-db-D2UP01cy.mjs',
        'f291a978b343221a170fa7d2dfe8fe9d385f1ad69e65de003798d179264ead57',
        '36076f12bd2c0bb48e39ceab664101fe3b922d3b02bf1c277e373048bbb9b68d',
        2,
    ),
    (
        'dist/infra/shared-worker-host-pool-state-Cd0FOjWC.mjs',
        'dfd8acf15a9cee30d8c25438a9aa4b4e384e02614b4a283ff2c71e72e2a25671',
        '272e4936c2e3a76c0b739d1c4342eb001f7fca635f72e43e067c39d15a432404',
        3,
    ),
    (
        'dist/infra/sqlite-readonly-openclaw-state-db-existing-write-3SA5ABv7.mjs',
        'a913554ececd9e58ec171280745a1fde039dd426ea088d71b7d1f97f1c6d6d23',
        '8a069c2fdffad89c5faea906d493904ead2d11f46022af640aeed0b635974ac0',
        2,
    ),
    (
        'dist/infra/sqlite-readonly-sqlite-private-snapshot-fork-Bw06esxa.mjs',
        '62266f0bd313d54c6cef7af2ba30cab99d70431a0db10e0cacf9af1c27cc1ca3',
        'c6ff9e71444f4966138b70b1d61f701cb3496300ba3d06d2682e87edb945e6b7',
        1,
    ),
    (
        'dist/infra/sqlite-readonly-sqlite-reader-lifecycle-RtPj7ga9.mjs',
        '144e076552c80f95942c8d4fdf909aa7229b69ae22dea37426b2caa2e061b33b',
        '3a2f4059096a2955189896972b84c5a59f5c88a31050ec5295c3985f1d2cf382',
        3,
    ),
    (
        'dist/logging/logger-file.worker-logger-file-worker-Ps52mjbN.mjs',
        'fefae832508e17a4525c57e2585f755ab4c294defb1898d1a2f762247cc7324f',
        'b0253d70a8e2551aac6c43beecb68877d17067f4adc6ceff067c3b628246fb9b',
        1,
    ),
    (
        'dist/logging/logger-file.worker.js',
        'a435bd11620196aaf20421f81917f1b2f447161f3da6dd7c42401f23613dccb9',
        '48c777e64691b5fc3463e80fd74c43e20bd3d41350c72c27cddf39a80ae7018f',
        2,
    ),
    (
        'dist/media/attachment-processor.worker-logger-file-worker-DbY8-sbK.mjs',
        'd850d8397fa3422010b4f44a90a39008807485cd413ddf9a84765688dd4b8536',
        'e1c20bd04de26710af09b233e5f90244a9e1b942d9318f15d738f3d2b73d4764',
        1,
    ),
    (
        'dist/media/attachment-processor.worker.js',
        'd13964512a4e8901a82329458ff74e47df340315129ff110004663eafda0402e',
        'd4ba367f4c8d44cfd8662ba452e25e0f050d6a09afd95af0b1cd4e17783c6ceb',
        2,
    ),
    (
        'dist/media/image-processor.worker-logger-file-worker-CQll_pd1.mjs',
        'b7040a2f87964222db924d3a3b13143c4e6b32e890f539683388f02077c94cfa',
        '3027b03d0376f38ba0d20296080dc80c3059f131c7d9ac59ab8d73eaa7f03f8c',
        1,
    ),
    (
        'dist/media/image-processor.worker.js',
        '223bfa25f6157d82a7fdd86cf0acefd8ee438e20de9c346676d738252cd2cb74',
        'f57309acdf60bf5fb819bc571cbf015b0d5dff222f0190590f9161eb623284be',
        2,
    ),
    (
        'dist/native-hook-relay/openclaw-state-db-BKmhZXHQ.mjs',
        '3b86f7376e6dd03d59e13d6f2db74107bf3e5aff1168ea50ba5fc95b5a85ba32',
        '9d6d7304dc8b9d3b9600ff33e0a3c5f7f94b15bdf2386e0653a95bc60462cd84',
        2,
    ),
    (
        'dist/native-hook-relay/sqlite-database-admission-C3zR_M0t.mjs',
        '88a18aa08145800332c9e23091ac187a4f491b0e1b330f9131aceeed640423b2',
        'a1eb18967ac5b110414581a2ee000f994cc27940d1caa287063fccbb4b50cef4',
        2,
    ),
    (
        'dist/native-hook-relay/sqlite-worker-identity-DuWkeyGv.mjs',
        'cde9c72aaf42f769ad5ab90886312fbcee923a4a6e89a4671eb481c253a559a0',
        '34889d6befd19d6ec719bbd21b7f04b993b08aa941bfffcf9bf144865a22a90a',
        1,
    ),
    (
        'dist/native-resource-private/runtime-worker-url-C_o8fi24.mjs',
        'd7d136d7b6c2e85407ac484291f60e6334a4ac70eb61bb0de15749a0928b5e38',
        '761d10d031f21e96a677a0fe6ea148bd1453f67c23c50eaff314260604179b6f',
        3,
    ),
    (
        'dist/plugins/plugin-generation-preparation.worker.js',
        'e9bd66c2d6b6775a2622025ca3eaf7b31bf546def0920cb11cd25ce031e18b66',
        'efd2316d586776a1ad2ffc1ddab07fd7cac7e41b6bd2e062d0606dd93df078f3',
        1,
    ),
    (
        'dist/plugins/plugin-preparation-worker-native-lifecycle-C7LrM_4V.mjs',
        'cc30151c37ecbe5dc1c1232497f35de2820a4a2667d5eba2e632f17ed7c0017a',
        'e4eac9bdca3c93ab65f31ac9719c928f181726aeba63a09e5960f241d03c6c07',
        3,
    ),
    (
        'dist/process/spawn-broker/worker-logger-file-worker-DIwN3Ntm.mjs',
        '12418758ca3dffa025f0ab3f126ca9c244ad00e5bf810ebf763e6a60ebe69f3a',
        '8ed72649077e8193e044dcdf634a33a8146b3ff35a33a989679764340d348a95',
        3,
    ),
    (
        'dist/process/supervisor/service-child-group-anchor-worker-task-pool-Biqm4Jkz.mjs',
        '77333ec409b2353d61e7377047933bf16ea4e39355f053e0900d2bf63ed76a81',
        '790bd2124613fba0c8f05b1ce255e7558fe244515a17496a91194ba042002e41',
        3,
    ),
    (
        'dist/state/openclaw-state-lease-heartbeat.worker-node-version-CK2aCgjn.mjs',
        'be7907a2c09aea3c772b82504b18504ae3ee633dd30ab6edf717704c8448dffd',
        '99d94eb14cb7b2cedb12c84a366e6b42267525deb6f446b3552efff6c9f60332',
        3,
    ),
)
KEY = re.compile(
    r'(function databaseFileIdentityKey\(\w+\)\s*\{\s*return\s*|file:)'
    r'`?\$\{(\w+)\.dev\}:\$\{\2\.ino\}`'
)
HELPERS = """
function freebsdSqliteStatPart(value) {
  if (typeof value !== "bigint" || value < -(1n << 63n) || value >= (1n << 63n))
    throw new RangeError("Unsupported FreeBSD SQLite stat identity");
  return BigInt.asUintN(64, value);
}
function freebsdSqliteStatKey(file) {
  return freebsdSqliteStatPart(file.dev) + ":" + freebsdSqliteStatPart(file.ino);
}
"""

DOCTOR_ADMISSION_PATCHES = (
    (
        'dist/agents/plugin-model-catalog-read.worker.js',
        '354e0afddd53b1730c10a79dbc5df64ab90bceeeadf5281f55070fddd0f7e506',
        'ceff58661a216696be08bae85d5191d19d89f2e7a7b6d6d85724cf7d9eca0fa2',
        1,
    ),
    (
        'dist/config/sessions/disk-budget.worker-openclaw-agent-db-metadata-DUs3B1r6.mjs',
        '88106114b3c26b0f2764e9bb49a3a6b4f395e98431f8f4732a4f246645540696',
        'f4b8ce002281b0f1e6fad8e37c8844f3879e04f092ac42d059681f0a8b3df0b2',
        1,
    ),
    (
        'dist/infra/shared-worker-host-openclaw-agent-db-identity-CdCXdU2Q.mjs',
        'b6a56ca4419b88997ca92361bcdae630cb590291d10a6def438482f80492779e',
        '1003e2a4ba42dcca473aea426c216f92051fca7d614bd0e8637088750bc71ab9',
        2,
    ),
    (
        'dist/infra/sqlite-readonly-openclaw-state-db-readonly-BQJL6wxL.mjs',
        '767ad4fcc9f1ccefb4972eb13a7f2f1e8719afaeb056a28090b4f917a18c72b8',
        'b1e58d63e67c020cfdaf616bd31badd2879dab0ba7566e7a877675f680ec5a56',
        1,
    ),
    (
        'dist/native-hook-relay/openclaw-agent-db-metadata-CMDOhBeL.mjs',
        '6a74bbc82792f974ff4257c2395fef4c3603de90f33a83a8d9dc8125f00141f6',
        'a13f175f303bf1e34a31fe34dd510d8068adc11600c596c47c59dcd383da119e',
        1,
    ),
    (
        'dist/openclaw-agent-db-identity-DQDsQ8br.mjs',
        '6f87a9a0ba7ad266ecf2bee67788fe409d3f264f397de52d9c0d5f069d29b078',
        '5228c2c88c4db9d0c82efd670ad7ec7fe68725549c9ce9b60abfaf882f79ede2',
        2,
    ),
)

PROCESS_CENSUS_PATCHES = (
    (
        'dist/agents/code-mode-node.worker-logger-file-worker-DYpEe0DC.mjs',
        'a0e142ffa6d88dc1e5c5563f0579c8b4d5b3995f2dc84e57fd2c21afecde96da',
        'dcd5b27f63d8de3a25dcef44240a4353c29ba1ad341bde16ea353856703e31b8',
        'C',
    ),
    (
        'dist/agents/harness/native-hook-relay-client.worker.js',
        'db8d8181f589aa4b6e9b4421fc913510f8b56ceb8e05ee1f88589a91d737a9bc',
        'fb9e7aad3ebe04d50d20888f4002b94d891d4b6626a6d0aa3f4f1438c0bded80',
        'C',
    ),
    (
        'dist/agents/identity-avatar-file.worker-logger-file-worker-COuy5Wpy.mjs',
        'd81c52228f7b3c6de68a6ac95a7d1571c2bf9a338f4c564a42056418488ce80f',
        'c2fb12052262110f488f3c49d5a998c1589e4aa632fc2ed3ad7caab76dd8840f',
        'C',
    ),
    (
        'dist/agents/identity-file.worker-logger-file-worker-QKbXZqob.mjs',
        '7871f0f92133f5450f8d712034632fd93cca0092473748ba54d4b6fffe9be1cf',
        'd84325f4639e63a2a469d8f5b7e358de2608b28362b6d1a9ac80e21d248f7d88',
        'C',
    ),
    (
        'dist/agents/plugin-model-catalog-read.worker-service-child-group-ownership-DOhy5dKT.mjs',
        '8a5cdb83b322a005ca520457361055ef6497cf103b910b6360e5654091c35aaa',
        '0edda0b229abfb985d4a0e7ec622ca9659eade4daa984aeb6ae5a651b2bcb040',
        'C',
    ),
    (
        'dist/agents/sessions/tools/file-tool-planning.worker-logger-file-worker-Gc_82LTz.mjs',
        '3805b4cdae8f6789d852ee3e7761b39eb5a4bcca5eda353a25514375219b6364',
        '53515441cda530048f95063a1b1e53c262236e17d3b66ee1d74b28c4c3126947',
        'C',
    ),
    (
        'dist/canvas/widget-script-syntax.worker-logger-file-worker-BkCosu8I.mjs',
        '9964918700de89bbdfa0596da463e69b363fb041fc1393816ee8e25c65e1368b',
        '98e30a59283f9c103dea3c560da5e41b066088639bbc7bc1fa63ce5db04e3233',
        'C',
    ),
    (
        'dist/config/sessions/disk-budget.worker-sqlite-worker-operation-scope-9_l1gtZ0.mjs',
        '3800a254f7b73d76f3276ae128eb6835de5c23fe2df8bf2c0ad8acbdacf5324c',
        '468840076f6c9723e1a8ae73dc0771d54ebde40e869f9d9a1a2de75ad748d813',
        'C',
    ),
    (
        'dist/config/sessions/session-transcript-reconcile.worker-service-child-group-ownership-CM2UsfNj.mjs',
        'a8698a29e78ec78cad659d93d25a559eaf12c9bcb55805a163dd050576e1a317',
        'f1b8182e176b3fd2825bec262a7cb4b97e17f5c31bc29f3b4d59c2e827536d3c',
        'C',
    ),
    (
        'dist/cron/store/read-only.worker-worker-task-pool-BVgM7WvJ.mjs',
        'b42abdc5f631f3e0489cc302837b26bc5b4407b7bfefd14114d04785251c7bd9',
        '166b53065888cb146d344a0f1ddae880b7659e0271e2c37ef5b282debf018208',
        'C',
    ),
    (
        'dist/gateway/control-ui-file.worker-logger-file-worker-DkIklHqU.mjs',
        'c4b3a3c59249accb53de4442a58a7acbb699804a4b54c6934af2ee36edec5492',
        '9e807d3e9a7a5eb87e7053ecc75a05d58ac204dab2ef2d8348d4ec53cba2c903',
        'C',
    ),
    (
        'dist/gateway/control-ui-public-session-card.worker-logger-file-worker-CUUlt22g.mjs',
        'e4edbab5ef5bc0a4eb99bb37cf9ac20719a28b2d412cbd52626f9ecfbbbda245',
        '865ccac3674bb2acea033e8f4010b964ee7fda08edd92b8d7675025a039697db',
        'C',
    ),
    (
        'dist/gateway/cron-stream-matcher.worker-logger-file-worker-DYRbyjmQ.mjs',
        'ed161a9db4c1adb7f07a950a317d001265dd763e4bfd8a90c20af5fa9f5324e1',
        'bd349aece0fc2a9dc5dcacc1490116474872d67ef9ba91589bd3147b8c2c4be8',
        'C',
    ),
    (
        'dist/infra/exec-realpath.worker-logger-file-worker-BpvLv8f4.mjs',
        '3e8f7680d667a40cfa6daa6474b6adcae74f3f4868728b6566f6efccfd225ff2',
        '7e62ba85267175ad52131df565f0fdd3da8abd103f5d43e1da6e37ac8faf7a78',
        'C',
    ),
    (
        'dist/infra/fs-safe-copy.worker-service-child-group-ownership-BH4uexSa.mjs',
        '22afce93d4c4fd9c81934ec8320642358bc42ab8427cdc7700c716535430dacc',
        'aad674bea0d0a7b64758b6db10aaebde4aeb9955fc128f65ee0900ae06f93da5',
        'C',
    ),
    (
        'dist/infra/git-operation.worker-execa-protocol-na28wxoF.mjs',
        'f3beb2550ee6a81a0d3ac0334b81793d54d6a53e044f22398fef7ff00fed0c2b',
        '0945e1ccb4a5c07e45f84451941daa0b1bcc0a5c40db3706cbcff61e57856701',
        'C',
    ),
    (
        'dist/infra/secret-file-read.worker-logger-file-worker-DbuBab01.mjs',
        '18e200b5b9be00813ea5b608eaeb1523e77330a214707bd561028c753ca61310',
        'bcb1898944843bc3ec1332638ddd86d6fc2e8bba24b8be5a366a6b6c4271431e',
        'C',
    ),
    (
        'dist/infra/shared-worker-host-worker-task-pool-B9i_-vtJ.mjs',
        'cb4ff6321282a08d9c63619acb73d5bdc4660d88d5c00f9884ee736f02458f91',
        '98a16603e367b41f709fa1223b2be9d0af42081ff0217ea40f41fddb31822c9a',
        'C',
    ),
    (
        'dist/infra/sqlite-readonly-worker-task-pool-xp7lyl5g.mjs',
        '22d27b249682b4f20e92392ba097707f4effa481be017c24f99137de90fdfd73',
        '23b43786235c85c5ff6faa90429a1671ee2229117a67682f8a14affd6c3370a0',
        'C',
    ),
    (
        'dist/logging/logger-file.worker-logger-file-worker-Ps52mjbN.mjs',
        'b0253d70a8e2551aac6c43beecb68877d17067f4adc6ceff067c3b628246fb9b',
        '82b40fc4eaefbd49dcd44cefba04d09c68bda7e8f2f48c806a9664fdb1328b2c',
        'C',
    ),
    (
        'dist/managed-handoff-runtime.mjs',
        'dff0d7441a984ee20ec9d97519f62c880f14b2c6ba6349327a5ed8e01a9a1768',
        '93b9faa193f6561ddf069f08c848146cb30678d8b9d44b5158f32c024c5dde0e',
        'C',
    ),
    (
        'dist/media/attachment-processor.worker-logger-file-worker-DbY8-sbK.mjs',
        'e1c20bd04de26710af09b233e5f90244a9e1b942d9318f15d738f3d2b73d4764',
        'cf5fffd1b69a9fe5cebb5557e5b2d56009d2ffc6ec2fa95cf27ee6bbb4e3afe3',
        'C',
    ),
    (
        'dist/media/image-processor.worker-logger-file-worker-CQll_pd1.mjs',
        '3027b03d0376f38ba0d20296080dc80c3059f131c7d9ac59ab8d73eaa7f03f8c',
        'de2be1585ec84b12227900384dde25915141a1a6a2cbd4c7aaebee68d152d971',
        'C',
    ),
    (
        'dist/native-hook-relay/service-child-group-ownership-Bp9g8Lao.mjs',
        '4cda25080a1b7b7b4858062486d88048edc240677348424f86c40e3e3aba4f86',
        '256559efdbfd9f741c722368ecaed3e268f15eece69eb7e6718d49c87c3e836e',
        'C',
    ),
    (
        'dist/native-resource-private/service-child-group-ownership-DwJbdRta.mjs',
        '1bff51de8d705a5db4c16b5ef7731258a7c5e0e2a39dd449d7205dd7b5e290cb',
        '1e14d74dc3ccd69a83ea1adb0b496be9f21840102852d41ebfa377927cebc8eb',
        'C',
    ),
    (
        'dist/package-update-activation-recovery.mjs',
        '9b4b6135721ee6e66447b60e877144d99e6c98a6f9ed515b8ff53180a364c4ef',
        '069171e6e60e9a50e86c829dfa478872198476d04a8ada24f495601caca95855',
        'C',
    ),
    (
        'dist/plugins/plugin-preparation-service-child-group-ownership-8OHJML5U.mjs',
        'd499c4836aaf343306d128e13d5af683c14f5cc1d2e671b33acc1b3a39bee57d',
        'f5e510dea29cc710b045a928b38e58c9c90d447516c237e2fd402b36e1b74bbb',
        'C',
    ),
    (
        'dist/process/spawn-broker/worker.js',
        'aa64975c14ec3f20596c44c899b27803f7378731269a03b4452111076b97dbb4',
        '595bdae5fc3c92a9850e3a9c9995405d2b6597f1a610ca07d34f6c71825873a3',
        'C',
    ),
    (
        'dist/process/supervisor/service-child-group-anchor-service-child-group-ownership-0TPg2H4e.mjs',
        'f2a25fa815c37f221385ae737388edf57aab72227ce22d7f5fc0b90a66dd00ae',
        '49d6ea0564ead4bec1fb3189e5390d437b8574216800e455bc51020628afcac7',
        'CR',
    ),
    (
        'dist/service-child-group-ownership-DXtSPosU.mjs',
        '5c5898c719c09d366045afb44d70665f64a1ea20acf905a50491edf65bcaf133',
        'f3e3521729871933b50a68aca252ca495203a96656887689d5bf26f87a65e44a',
        'CR',
    ),
    (
        'dist/state/openclaw-state-lease-heartbeat.worker-worker-task-pool-DnfakWvI.mjs',
        '4a5a5f635505afc978556581b8b9f0824c6fc36fe40ff0170344c98d36169931',
        '4c5436fdb444abc99dd40a9e4471e0112be4fa81560fce80782a575088113bf0',
        'C',
    ),
)

CODEX_PATCH = (
    "dist/.setup/transport-stdio-iBEdHVjo.mjs",
    "783bf19d2c36d9f05d1d37567134b04b8c14ba5737070241acadefa2e26aac6d",
    "c92f815ce8d798bb58ff3948b2697d311e78d8bc7f08e7ac7e1fa2fba8a9040d",
    1,
)
CODEX_OLD = "\treturn readProcessOutput(pids ? ["
CODEX_NEW = (
    '\tconst freebsdColumns = process.platform === "freebsd" ? '
    'PROCESS_COLUMNS.split(",").flatMap((column) => ["-o", column]) : null;\n'
    '\treturn readProcessOutput(freebsdColumns ? (pids ? '
    '[...freebsdColumns, "-p", pids.join(",")] : ["-ax", ...freebsdColumns]) : pids ? ['
)


def replacement(match):
    lead, metadata = match.groups()
    normalize = f'process.platform==="freebsd"?freebsdSqliteStatKey({metadata})'
    original = match[0][len(lead):]
    if lead == "file:":
        return 'file:${' + normalize + ': `' + original + '}`'
    return lead + ' (' + normalize + ': ' + original + ')'


ADMISSION_COMPARISON = re.compile(
    r'(function isOpenClawAgentDatabasePathCurrent(?:Async)?\(e\).{0,500}?t\.identity===)'
    r'(`\$\{([nr])\.dev\}:\$\{\3\.ino\}`)'
)
PROCESS_CENSUS = re.compile(
    r'\[\s*([`"])-A\1,\s*\1-o\1,\s*\1(pid=,pgid=,stat=|pid=,ppid=,pgid=,stat=,command=)\1\s*\]'
)
PS_COMMAND = re.compile(r'["` ]?/bin/ps["`],\s*$')


def patch_sqlite_identity(data):
    edited, count = KEY.subn(replacement, data.decode())
    return (edited + HELPERS).encode(), count


def patch_doctor_admission(data):
    stat_part, stat_key = HELPERS[1:].split("function freebsdSqliteStatKey", 1)
    inline_key = ("function freebsdSqliteStatKey" + stat_key).strip().replace("{", "{" + stat_part, 1)

    def format_comparison(match):
        comparison, original, metadata = match.groups()
        return f'{comparison}(process.platform==="freebsd"?({inline_key})({metadata}):{original})'

    edited, count = ADMISSION_COMPARISON.subn(format_comparison, data.decode())
    return edited.encode(), count


def patch_process_census(data):
    original = data.decode()
    sites = []

    def format_census(match):
        if not PS_COMMAND.search(original[max(0, match.start() - 15):match.start()]):
            raise ValueError("Unexpected process census command")
        fields = match[2].split(",")
        sites.append("R" if "command=" in fields else "C")
        args = ["-A"]
        for field in fields:
            args.extend(["-o", field])
        return '(process.platform==="freebsd"?' + json.dumps(args, separators=(",", ":")) + ":" + match[0] + ")"

    edited = PROCESS_CENSUS.sub(format_census, original)
    return edited.encode(), "".join(sites)


def patch_codex_transport(data):
    return data.replace(CODEX_OLD.encode(), CODEX_NEW.encode(), 1), data.count(CODEX_OLD.encode())


def patch_plan(codex_plugin):
    groups = (
        [(patch_codex_transport, [CODEX_PATCH])]
        if codex_plugin
        else [
            (patch_sqlite_identity, SQLITE_IDENTITY_PATCHES),
            (patch_doctor_admission, DOCTOR_ADMISSION_PATCHES),
            (patch_process_census, PROCESS_CENSUS_PATCHES),
        ]
    )
    plan = {}
    for transform, entries in groups:
        for name, pristine, patched, expected in entries:
            steps = plan.setdefault(name, [])
            if steps and steps[-1][1] != pristine:
                raise ValueError(f"Inconsistent patch chain: {name}")
            steps.append((pristine, patched, expected, transform))
    return plan


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Verify without writing (default)")
    mode.add_argument("--apply", action="store_true", help="Apply verified edits")
    parser.add_argument("--codex-plugin", action="store_true")
    args = parser.parse_args()
    package = args.package.resolve(strict=True)
    metadata = json.loads((package / "package.json").read_bytes())
    package_name = "@openclaw/codex" if args.codex_plugin else "openclaw"
    if (metadata.get("name"), metadata.get("version")) != (package_name, "2026.12.16"):
        raise ValueError(f"Expected {package_name} 2026.12.16")
    edits = []
    for name, steps in patch_plan(args.codex_plugin).items():
        path = package / name
        info = path.lstat()
        if path.resolve() != path or not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise ValueError(f"Expected a regular package file: {name}")
        data = path.read_bytes()
        output = data
        for pristine, patched, expected, transform in steps:
            if digest(output) != pristine:
                continue
            output, count = transform(output)
            if count != expected or digest(output) != patched:
                raise ValueError(f"Unexpected patch result: {name}")
        if digest(output) != steps[-1][1]:
            raise ValueError(f"Unexpected package SHA-256: {name}")
        if output != data:
            edits.append((path, info, output))

    if args.apply:
        for path, info, output in edits:
            with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as staged:
                try:
                    staged.write(output)
                    staged.flush()
                    os.fchown(staged.fileno(), info.st_uid, info.st_gid)
                    os.fchmod(staged.fileno(), stat.S_IMODE(info.st_mode))
                    os.replace(staged.name, path)
                finally:
                    Path(staged.name).unlink(missing_ok=True)
    print(f"changes={len(edits)}")


if __name__ == "__main__":
    main()
