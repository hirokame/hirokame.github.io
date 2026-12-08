"""Builds the English pages (root) and Japanese pages (ja/) from the data below.
Edit this file, then run:  python3 tools/build.py
"""
import os, html

# Japanese pages are kept in the data below but not published for now.
# Set to True to build ja/ and show the language switch again.
BUILD_JA = False

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ME = "Hirokane, K."

LINKS = {
    "github": "https://github.com/hirokame",
    "linkedin": "https://www.linkedin.com/in/kojiro-hirokane-956445199/?locale=en_US",
    "scholar": "https://scholar.google.com/citations?user=3xGW-ZgAAAAJ&hl=ja",
}

T = {
    "en": {
        "lang": "en", "name": "Kojiro Hirokane",
        "subtitle": 'Postdoctoral Researcher <span class="highlight">@ MIT</span>',
        "nav": ["Home", "Projects", "Publications", "Others"],
        "switch": ("日本語", "ja/"),
        "titles": ["Kojiro Hirokane | Postdoctoral Researcher",
                   "Projects | Kojiro Hirokane", "Publications | Kojiro Hirokane",
                   "Other Projects | Kojiro Hirokane"],
        "desc": "Personal webpage of Kojiro Hirokane, systems neuroscientist and postdoctoral researcher at MIT.",
        "bio": (
            "I am a systems neuroscientist and a postdoctoral researcher in Ann Graybiel's lab at the "
            "McGovern Institute for Brain Research, MIT, supported by a JSPS Overseas Research Fellowship. "
            "I trained in physics at Kyoto University and received my Ph.D. from Osaka University. "
            "My goal is a theory of how the basal ganglia loop computes. I work toward it from three sides: "
            "Neuropixels and dopamine recordings in behaving mice, circuit models of reinforcement learning, "
            "and biologically plausible learning rules, and I test candidate models against what experiments "
            "already rule out. Outside the lab, I build EEG brain-computer interfaces, research software, "
            "and AI agents that run analyses around the clock."
        ),
        "projects_h": "Projects",
        "projects_lead": "My main research, in three themes: experiments, circuit models, and learning rules and methods.",
        "status": {"pub": "Published", "ongoing": "Ongoing"},
        "pubs_h": "Publications",
        "pub_sections": ["Peer-reviewed journal articles", "Preprints", "Conference proceedings",
                         "Conference presentations", "Honors &amp; awards"],
        "others_h": "Other Projects",
        "others_lead": ("Side quests outside my main research: EEG brain-computer interfaces, AI agents and "
                        "research tools, web apps, and early modeling experiments."),
        "private": "private repo",
        "code": "code", "pdf": "pdf", "inprep": "in prep",
    },
    "ja": {
        "lang": "ja", "name": "広兼 浩二朗",
        "subtitle": '博士研究員 <span class="highlight">@ MIT</span>',
        "nav": ["ホーム", "研究", "業績", "その他"],
        "switch": ("English", "../"),
        "titles": ["広兼 浩二朗 | 博士研究員", "研究 | 広兼 浩二朗", "業績 | 広兼 浩二朗",
                   "その他のプロジェクト | 広兼 浩二朗"],
        "desc": "システム神経科学者・MIT博士研究員、広兼浩二朗のウェブサイト。",
        "bio": (
            "システム神経科学者。MITマクガバン脳研究所のAnn Graybiel研究室で博士研究員として、"
            "日本学術振興会の海外特別研究員の支援を受けて研究しています。京都大学で物理学を学び、"
            "大阪大学で博士号を取得しました。目標は、大脳基底核のループがどのように計算しているかの理論を"
            "つくることです。行動中のマウスでのNeuropixelsとドーパミンの記録、強化学習の回路モデル、"
            "生物学的にもっともらしい学習則の3つの方向から取り組み、候補となるモデルを既知の実験事実で"
            "ふるいにかけています。研究の外では、脳波のブレイン・コンピュータ・インターフェース、"
            "研究用ソフトウェア、解析を24時間回し続けるAIエージェントを作っています。"
        ),
        "projects_h": "研究",
        "projects_lead": "本業の研究を、実験、回路モデル、学習則と解析手法の3つのテーマに分けて紹介します。",
        "status": {"pub": "論文発表済み", "ongoing": "進行中"},
        "pubs_h": "業績",
        "pub_sections": ["査読付き論文", "プレプリント", "会議録（プロシーディングス）", "学会発表", "受賞・助成"],
        "others_h": "その他のプロジェクト",
        "others_lead": "本業の研究以外のサイドクエスト：脳波のBCI、AIエージェントと研究ツール、Webアプリ、初期のモデルの試作など。",
        "private": "非公開リポジトリ",
        "code": "code", "pdf": "pdf", "inprep": "準備中",
    },
}

GH = "https://github.com/hirokame/"

# ---------------- Projects (main research) ----------------
PROJECTS = [
    {
        "img": "images/step_wheel.jpg", "alt": "Step-wheel task",
        "title": {"en": "How the basal ganglia organize complex motor sequences",
                  "ja": "大脳基底核は複雑な運動系列をどう組み立てるか"},
        "body": {
            "en": ["I developed the step-wheel task, in which mice run on a wheel with irregularly placed pegs "
                   "and must coordinate continuous, complex stepping. Mice spontaneously grouped their steps into "
                   "rhythmic chunks, and neurons in the striatum represented the rhythm parameters of these chunks."],
            "ja": ["不規則に足場が並んだホイールの上をマウスが走り続ける「ステップホイール課題」を開発しました。"
                   "マウスは連続した複雑なステップを自発的にリズミックなまとまり（チャンク）に分けて実行し、"
                   "線条体のニューロンがそのリズムのパラメータを表現していることを明らかにしました。"],
        },
        "cites": [
            ("Emergence of rhythmic chunking in complex stepping of mice", "K Hirokane et al.", "iScience", "2023",
             [("pdf", "Paper/Hirokane_iScience_2023.pdf"), ("code", GH + "Step_Wheel")]),
            ("Representation of rhythmic chunking in striatum of mice executing complex continuous movement sequences",
             "K Hirokane et al.", "Cell Reports", "2024",
             [("pdf", "Paper/Hirokane_CellRep_2024.pdf"), ("code", GH + "Chunk_Neuron")]),
        ],
    },
    {
        "img": "images/dual_reservoir.png", "alt": "Dual reservoir model",
        "title": {"en": "A dual-reservoir model of continuous dynamics",
                  "ja": "連続的なダイナミクスを生み出すデュアル・リザバーモデル"},
        "body": {
            "en": ["Two recurrent networks (reservoirs), inspired by the matrix and striosome compartments of the "
                   "striatum, predict each other's activity. Coupled this way, they generate complex continuous "
                   "patterns with dynamics similar to those observed in the brain, including the chunk-related "
                   "activity we recorded in the striatum of mice on the step-wheel.",
                   "Ongoing: a robotics spin-off uses the dual reservoir as a controller for rhythmic locomotion of "
                   "a simulated body on the step-wheel in MuJoCo, compared with deep reinforcement learning controllers "
                   "(PPO, SAC, recurrent PPO) under the same training budget."],
            "ja": ["線条体のマトリックスとストリオソームに着想を得た2つのリカレントネットワーク（リザバー）が、"
                   "互いの活動を予測し合うモデルです。この結合によって、脳で観察されるものに近い複雑で連続的な"
                   "パターンが生まれ、ステップホイール上のマウスの線条体で記録したチャンクに関わる活動も再現します。",
                   "進行中：ロボティクスへの展開として、このデュアル・リザバーを制御器に使い、MuJoCo上でステップホイールを"
                   "走る身体のリズミックな歩行を制御しています。同じ学習量で深層強化学習の制御器（PPO、SAC、リカレントPPO）"
                   "と比較しています。"],
        },
        "cites": [
            ("A dual reservoir computing framework modeling complex continuous dynamic patterns through two "
             "interconnected artificial neural network clusters", "K Hirokane et al.", None, "inprep", []),
        ],
    },
    {
        "img": "images/striosomal.jpg", "alt": "Striosomal D1 and D2 pathways",
        "title": {"en": "Striosomal pathways and the control of dopamine",
                  "ja": "ストリオソーム経路によるドーパミン制御"},
        "body": {
            "en": ["We identified parallel striosomal direct (D1) and indirect (D2) pathways that target dopamine "
                   "neurons, extending the classic direct-indirect model of the basal ganglia. Related work shows "
                   "that striatal astrocytes shape dopamine dynamics and behavioral state transitions."],
            "ja": ["ストリオソームからドーパミンニューロンへ向かう、直接路（D1）と間接路（D2）の並列な経路を同定しました。"
                   "大脳基底核の古典的な直接路・間接路モデルを拡張する結果です。関連研究では、線条体のアストロサイトが"
                   "ドーパミンのダイナミクスと行動状態の切り替えに関わることを示しました。"],
        },
        "cites": [
            ("Striosomes control dopamine via dual pathways paralleling canonical basal ganglia circuits",
             "I Lazaridis, K Hirokane et al.", "Current Biology", "2024",
             [("pdf", "Paper/Lazaridis_Hirokane_CurrBiol_2024.pdf"), ("code", GH + "TwoPathway")]),
            ("Striatal astrocytes influence dopamine dynamics and behavioral state transitions",
             "I Lazaridis, K Hirokane et al.", "bioRxiv", "2024",
             [("pdf", "Paper/Lazaridis_Hirokane_bioRxiv_2025.pdf"), ("code", GH + "Astrocyte")]),
        ],
    },
    {
        "img": "images/tilenet.jpg", "alt": "TileNet",
        "title": {"en": "TileNet: reinforcement learning by tiled cortico-basal ganglia modules",
                  "ja": "TileNet：皮質-大脳基底核モジュールを敷き詰めた強化学習"},
        "body": {
            "en": ["A neural network built from horizontally tiled cortico-basal ganglia modules. Architectural "
                   "differences between the pathways compute the temporal-difference error, and the network learns "
                   "maze and control tasks such as CartPole. In an extended version, minimizing the deviation of "
                   "SNr activity lets one circuit learn multiple contexts.",
                   "Ongoing: a biophysical NEURON model of SNr neurons tests when this learning rule still works, "
                   "for example when chloride extrusion by KCC2 is reduced, and what it predicts for massed versus "
                   "spaced training."],
            "ja": ["皮質-大脳基底核のモジュールを横に敷き詰めたニューラルネットワークです。経路間の構造の違いが"
                   "TD誤差を計算し、迷路課題やCartPoleなどの制御課題を学習します。拡張版では、黒質網様部（SNr）の"
                   "活動のずれを最小化することで、1つの回路が複数の文脈を学習できることを示しました。",
                   "進行中：黒質網様部ニューロンのNEURON生物物理モデルで、この学習則がどんな条件で働き続けるか"
                   "（たとえばKCC2による塩化物の汲み出しが低下したとき）と、集中学習と分散学習で何が予測されるかを調べています。"],
        },
        "cites": [
            ("Horizontally tiled network of cortico-basal ganglia-like modules performs reinforcement learning",
             "K Hirokane et al.", "Scientific Reports", "2026",
             [("pdf", "Paper/Hirokane_SciRep_2026.pdf")]),
            ("SNr activity deviation minimization enables multi-context reinforcement learning in a cortico-basal "
             "ganglia circuit", "K Hirokane et al.", "Neuroscience 2026 (SfN)", "2026", []),
        ],
    },
    {
        "img": "images/loop_alignment.png", "alt": "Loop Alignment",
        "title": {"en": "Loop Alignment: learning without weight transport in predictive coding",
                  "ja": "Loop Alignment：予測符号化における重み転送問題の解消"},
        "body": {
            "en": ["Backpropagation needs feedback weights that exactly mirror the feedforward weights, which the "
                   "brain is unlikely to have. We showed that predictive coding does not need this: even with a fixed "
                   "random feedback pathway, the inference loop turns the feedforward weights toward its transpose, and "
                   "the network learns as well as one with exact symmetry. The same mechanism lets two networks share "
                   "circuits and learn at the same time.",
                   "Ongoing: what can be learned with local learning rules alone, on hardware that cannot read "
                   "its own forward weights."],
            "ja": ["誤差逆伝播法は、フィードバックの重みがフィードフォワードの重みの正確な転置であることを必要としますが、"
                   "脳がそれを満たすとは考えにくいです。予測符号化ではこれが不要であることを示しました。"
                   "フィードバック経路が固定のランダム行列でも、推論のループがフィードフォワードの重みをその転置へと揃え、"
                   "完全に対称なネットワークと同等に学習します。同じ仕組みで、2つのネットワークが回路を共有しながら"
                   "同時に学習できます。",
                   "進行中：順方向の重みを読み出せないハードウェアの上で、局所的な学習則だけで何が学習できるかを"
                   "調べています。"],
        },
        "cites": [
            ("Loop Alignment: Self-organized weight transpose in predictive coding through independent Hebbian plasticity",
             "K Hirokane, R Ueno, T Kitsukawa", "NeurIPS", "2026",
             [("pdf", "Paper/Hirokane_LoopAlignment_2026.pdf")]),
        ],
    },
]


for _p, _k, _st in zip(PROJECTS, ["stepwheel", "reservoir", "striosome", "tilenet", "loopalign"],
                       ["pub", "ongoing", "pub", "pub", "pub"]):
    _p["key"], _p["status"] = _k, _st

PROJECTS += [
    {
        "key": "recordings", "status": "ongoing", "img": None,
        "title": {"en": "Striatal populations and dopamine during free behavior",
                  "ja": "自由行動中の線条体の神経集団とドーパミン"},
        "body": {
            "en": ["Simultaneous Neuropixels 2.0 and dopamine-sensor (GRAB-DA) recordings in the striatum of "
                   "freely moving mice, with pose tracking and behavioral syllables (keypoint-MoSeq) on the same "
                   "clock. Two paradigms: a four-corner task in which mice collect water clockwise or "
                   "counterclockwise and the rewarded direction switches without warning, and open-field "
                   "behavior. I analyze them with latent dynamical models to ask how striatal populations and "
                   "dopamine track action sequences, strategy and context."],
            "ja": ["自由に動くマウスの線条体から、Neuropixels 2.0とドーパミンセンサー（GRAB-DA）を同時に記録し、"
                   "姿勢推定と行動シラブル（keypoint-MoSeq）と同じ時間軸で揃えています。課題は2つです。"
                   "四隅の給水口を時計回りか反時計回りに回って水を得る課題（報酬の方向は予告なく切り替わる）と、"
                   "オープンフィールドでの自由行動です。潜在力学モデルを使い、線条体の神経集団とドーパミンが"
                   "行動の系列、戦略、文脈をどう追っているかを調べています。"],
        },
        "cites": [("Neuropixels + photometry preprocessing pipeline", None, None, None,
                   [("code", GH + "Neuropixels_pipeline")])],
    },
    {
        "key": "elimination", "status": "ongoing", "img": None,
        "title": {"en": "Toward a theory of the basal ganglia loop, by model elimination",
                  "ja": "モデル排除による大脳基底核ループの理論づくり"},
        "body": {
            "en": ["Above the individual projects sits one question: what does the basal ganglia loop compute? "
                   "I collect candidate models, confront each with experimental facts it must explain, discard "
                   "the ones the facts rule out, and design experiments that would separate the survivors. The "
                   "work runs in a shared workspace where I and several AI agents read and edit the same "
                   "documents. Biophysical NEURON models feed into it, for example one comparing how bursts in "
                   "striosomal and matrix neurons reach dopamine neurons."],
            "ja": ["個々のプロジェクトの上に、大脳基底核のループは何を計算しているのか、という1つの問いがあります。"
                   "候補となるモデルを集め、説明できなければならない実験事実と突き合わせ、事実と矛盾するものを"
                   "退け、残ったモデルを見分ける実験を設計します。私と複数のAIエージェントが同じ文書を読み書きする"
                   "共有の作業場で進めています。NEURONの生物物理モデルもここにつながっています。たとえば、"
                   "ストリオソームとマトリックスのニューロンのバーストがドーパミンニューロンにどう届くかを"
                   "比べるモデルです。"],
        },
        "cites": [],
    },
    {
        "key": "oscseq", "status": "ongoing", "img": None,
        "title": {"en": "oscseq: finding spike sequences multiplexed by oscillation phase",
                  "ja": "oscseq：振動の位相で多重化されたスパイク系列を見つける"},
        "body": {
            "en": ["A method for unsupervised discovery of spike sequences that are organized by the phase of an "
                   "ongoing oscillation. Standard seqNMF cannot tell the same sequence at the peak of an LFP "
                   "oscillation from the trough. oscseq gives each spike a non-negative encoding of its phase, "
                   "like the positional encoding of a transformer, so that ordinary seqNMF can separate cell "
                   "assemblies made of exactly the same neurons. Planned as an open-source Python package."],
            "ja": ["進行中の脳の振動の位相によって組み立てられたスパイクの系列を、教師なしで見つける手法です。"
                   "標準的なseqNMFは、同じ系列が局所電場電位（LFP）の振動の山で起きたのか谷で起きたのかを"
                   "区別できません。oscseqは、トランスフォーマーの位置エンコーディングのように、各スパイクに"
                   "位相の非負の符号を与えることで、まったく同じニューロンからなる細胞集成体を通常のseqNMFで"
                   "分けられるようにします。オープンソースのPythonパッケージとして公開する予定です。"],
        },
        "cites": [],
    },
    {
        "key": "nic", "status": "ongoing", "img": None,
        "title": {"en": "Neuron Identity Conditioning for a brain-wide neural foundation model",
                  "ja": "脳全体の神経基盤モデルのための「ニューロン同一性条件づけ」"},
        "body": {
            "en": ["A submission to the IBL BrainWideBench, a public benchmark for pretraining on Neuropixels "
                   "recordings from hundreds of mice and transferring to new animals. Current models cannot "
                   "represent neurons from an unseen animal without per-session calibration, and models that "
                   "decode behavior well fail at telling brain regions apart. NIC conditions the model on each "
                   "neuron's identity to address both."],
            "ja": ["数百匹のマウスのNeuropixels記録で事前学習し、未知の個体へ転移させる公開ベンチマーク"
                   "「IBL BrainWideBench」への提出モデルです。既存のモデルは、未知の個体のニューロンをセッション"
                   "ごとの較正なしには表現できず、行動の解読が得意なモデルは脳領域の識別に失敗します。NICは"
                   "ニューロンの同一性でモデルを条件づけることで、この両方に取り組みます。"],
        },
        "cites": [],
    },
]

THEMES = [
    {"title": {"en": "Experiments: the basal ganglia in behaving mice",
               "ja": "実験：行動中のマウスの大脳基底核"},
     "keys": ["stepwheel", "striosome", "recordings"]},
    {"title": {"en": "Models: from circuits to a theory of the basal ganglia loop",
               "ja": "モデル：回路から大脳基底核ループの理論へ"},
     "keys": ["tilenet", "reservoir", "elimination"]},
    {"title": {"en": "Learning rules and methods",
               "ja": "学習則と解析手法"},
     "keys": ["loopalign", "oscseq", "nic"]},
]

# ---------------- Publications ----------------
JOURNALS = [
    ("Hirokane, K., Takehara, R., Kita, T., Onoi, S., Matsushita, S., & Kitsukawa, T. (2026).",
     "Horizontally tiled network of cortico-basal ganglia-like modules performs reinforcement learning.",
     "Scientific Reports, 16(1), 17913.", "Paper/Hirokane_SciRep_2026.pdf"),
    ("Hirokane, K., Nakamura, T., Terashita, T., Kubota, Y., Hu, D., Yagi, T., Graybiel, A. M., & Kitsukawa, T. (2024).",
     "Representation of rhythmic chunking in striatum of mice executing complex continuous movement sequences.",
     "Cell Reports, 43(6).", "Paper/Hirokane_CellRep_2024.pdf"),
    ("Lazaridis, I., Crittenden, J. R., Ahn, G., Hirokane, K., Wickersham, I. R., Yoshida, T., ... & Graybiel, A. M. (2024).",
     "Striosomes control dopamine via dual pathways paralleling canonical basal ganglia circuits.",
     "Current Biology, 34(22), 5263–5283.e8.", "Paper/Lazaridis_Hirokane_CurrBiol_2024.pdf"),
    ("Hirokane, K., Nakamura, T., Kubota, Y., Hu, D., Yagi, T., Graybiel, A. M., & Kitsukawa, T. (2023).",
     "Emergence of rhythmic chunking in complex stepping of mice.",
     "iScience, 26(5).", "Paper/Hirokane_iScience_2023.pdf"),
    ("Kitsukawa, T., & Hirokane, K. (2022).", "Generation of gait rhythm in mice.",
     "Brain and Nerve, 74(9), 1081–1085.", None),
]
PREPRINTS = [
    ("Lazaridis, I., Ahn, G., Hirokane, K., Choi, W., & Graybiel, A. M. (2024).",
     "Striatal astrocytes influence dopamine dynamics and behavioral state transitions.", "bioRxiv.",
     "Paper/Lazaridis_Hirokane_bioRxiv_2025.pdf"),
]
PROCEEDINGS = [
    ("Hirokane, K., Ueno, R., & Kitsukawa, T. (2026).",
     "Loop Alignment: Self-organized weight transpose in predictive coding through independent Hebbian plasticity.",
     "Advances in Neural Information Processing Systems (NeurIPS 2026).", "Paper/Hirokane_LoopAlignment_2026.pdf"),
    ("Kita, T., Onoi, S., Takehara, R., Hirokane, K., & Kitsukawa, T. (2023).",
     "Novel reinforcement learning model by tiled neural network based on the cortico-basal ganglia circuit.",
     "Proceedings of the 37th Annual Conference of the Japanese Society for Artificial Intelligence (JSAI).", None),
    ("Takehara, R., Kita, T., Onoi, S., Hirokane, K., & Kitsukawa, T. (2023).",
     "Reinforcement learning model by horizontal connection of cortico-basal ganglia column networks.",
     "Proceedings of the 33rd Annual Conference of the Japan Neural Network Society (JNNS).", None),
]
TALKS = [
    ("Hirokane, K., Kubo, K., Yoshida, T., Takehara, R., & Kitsukawa, T.",
     "SNr activity deviation minimization enables multi-context reinforcement learning in a cortico-basal ganglia circuit.",
     "Neuroscience 2026 (SfN), Washington, D.C. Nov 2026.", None),
    ("Hirokane, K., Kubota, Y., Hu, D., Yagi, T., Graybiel, A. M., & Kitsukawa, T.",
     "Representation of rhythmic chunking in striatum of mice executing complex continuous movement sequences.",
     "Neuroscience 2024 (SfN), Chicago, IL (poster). Oct 2024.", None),
    ("Hirokane, K., et al.", "Striatal neurons encode rhythm parameters of mice running in complex stepping.",
     "Neuroscience 2022 (SfN), San Diego, CA (poster). Nov 2022.", None),
    ("Hirokane, K., et al.", "Striatal neurons encode the rhythm of stepping in the step-wheel task.",
     "Neuroscience 2021 (SfN), online. Nov 2021.", None),
    ("Hirokane, K., et al.", "Emergence of rhythmic chunk in complex stepping of mice.",
     "The 43rd Annual Meeting of the Japan Neuroscience Society, online. Jul 2020.", None),
    ("Hirokane, K., et al.", "Rhythmic timing control of mice running in complex stepping patterns.",
     "The 42nd Annual Meeting of the Japan Neuroscience Society, Niigata, Japan. Jul 2019.", None),
]
AWARDS = {
    "en": ["JSPS Overseas Research Fellowship, Japan Society for the Promotion of Science (2025–2027)",
           "Grant for Overseas Study, The Nakatomi Foundation (2023)",
           "JST SPRING Predoctoral Fellowship, Japan Science and Technology Agency (2021–2023)",
           "Data-Related Human Resource Development Program award, MEXT (2022)",
           "Exemption of scholarship repayment for excellent grades, JASSO (2020–2023)"],
    "ja": ["日本学術振興会 海外特別研究員（2025–2027）",
           "中冨健康科学振興財団 留学助成（2023）",
           "科学技術振興機構（JST）次世代研究者挑戦的研究プログラム（SPRING）（2021–2023）",
           "文部科学省 データ関連人材育成プログラム 表彰（2022）",
           "日本学生支援機構 特に優れた業績による返還免除（2020–2023）"],
}

# ---------------- Others (side quests) ----------------
OTHERS = [
    {"cat": {"en": "EEG and brain-computer interfaces", "ja": "脳波とブレイン・コンピュータ・インターフェース"}, "items": [
        {"name": "Brain Gym", "url": None, "tags": ["OpenBCI", "EEG", "neurofeedback"],
         "en": "A personal EEG app on a 4-channel OpenBCI board: calibration, assessment, a brain-type profile, "
               "neurofeedback training and progress tracking. Experiments built on it include a brain warm-up for "
               "gamers with a sham control, an AI chat scored by error-related potentials, and a mindfulness bell "
               "that rings when attention drifts.",
         "ja": "4チャネルのOpenBCIで動かす個人用の脳波アプリです。較正、評価、脳タイプのプロファイル、"
               "ニューロフィードバック訓練、進捗の記録までを備えています。その上で、ゲーマー向けの脳のウォームアップ"
               "（シャム対照つき）、エラー関連電位で採点するAIチャット、注意がそれたら鳴るマインドフルネスの鐘"
               "といった実験を作りました。"},
        {"name": "Language fluency meter", "url": None, "tags": ["EEG", "N400", "language learning"],
         "en": "A prototype that reads from EEG whether the brain automatically retrieves the meaning of a spoken "
               "English word, using the N400 response in a translation-priming task. The aim is to show newly "
               "learned words moving from unknown to known over days of study.",
         "ja": "音声で聞いた英単語の意味を脳が自動的に取り出せているかを、翻訳プライミング課題でのN400という"
               "脳波の反応から読み取るプロトタイプです。新しく覚えた単語が、数日の学習で「知らない」から"
               "「分かる」に変わっていく様子を見せることを目指しています。"},
        {"name": "Visual prosthesis, in silico", "url": None, "tags": ["BCI", "NEURON", "FEM"],
         "en": "An end-to-end simulation of a cortical visual prosthesis: electric fields from microelectrodes, "
               "multicompartment neuron models, population recruitment, phosphene rendering, image-encoding "
               "strategies and simulated letter acuity. It turns biophysics into engineering requirements such as "
               "charge per phase, channel count and eye-tracker latency.",
         "ja": "大脳皮質への視覚プロテーゼを端から端までシミュレーションするパイプラインです。微小電極がつくる電場、"
               "多コンパートメントのニューロンモデル、集団の動員、フォスフェンの描画、画像の符号化方式、文字の視力"
               "までをつなぎ、1相あたりの電荷、チャネル数、視線計測の遅延といった設計要件を導きます。"},
    ]},
    {"cat": {"en": "AI agents and research tools", "ja": "AIエージェントと研究ツール"}, "items": [
        {"name": "Autonomous scientist", "url": None, "tags": ["Claude Code", "multi-agent", "GPU cluster"],
         "en": "A team of agents that runs the research loop around the clock on three lab GPU machines: from a "
               "question, it drafts hypotheses, reads papers, analyzes data and reports. Raw data is read-only, "
               "plans are pre-registered, every test is logged to control multiple comparisons, and every claim "
               "links to its run, data and source. The same agents work on the model-elimination theory workspace.",
         "ja": "研究室の3台のGPUマシン上で、研究のループを24時間回すエージェント群です。疑問を投げると、仮説の立案、"
               "文献調査、データ解析、報告までを行います。生データは読み取り専用、検証計画は事前登録、すべての検定を"
               "台帳に記録して多重比較を管理し、すべての主張を実行記録・データ・出典に辿れるようにしています。"
               "同じエージェントが、モデル排除の理論づくりの作業場でも働いています。"},
        {"name": "Self-improving local LLM", "url": None, "tags": ["fine-tuning", "LoRA", "Ollama"],
         "en": "An automated fine-tuning loop for a small local model: train, evaluate on held-out data, promote or "
               "roll back, and ask a larger model to suggest new training examples. Runs nightly.",
         "ja": "小さなローカルLLMを自動で改善するループです。学習、検証データでの評価、採用か巻き戻し、"
               "大きなモデルによる追加データの提案を、毎晩自動で回します。"},
        {"name": "MiceType", "url": None, "tags": ["Python", "statistics"],
         "en": "Audits mouse datasets for \"silent\" variables such as substrain, age, sex, cohort, rig and "
               "experimenter. One command writes an HTML report: whether adjustment changes the conclusions, "
               "whether the design is balanced, where the variance comes from, and an ARRIVE 2.0 covariate table.",
         "ja": "系統・週齢・性別・コホート・装置・実験者といった「見えない変数」をマウスのデータから監査するツールです。"
               "コマンド1つで、補正すると結論が変わるか、実験計画に偏りがないか、分散がどこから来るかをHTMLにまとめ、"
               "論文用のARRIVE 2.0の共変量表まで出力します。"},
        {"name": "Neuropixels + photometry pipeline", "url": GH + "Neuropixels_pipeline", "tags": ["Python", "Neuropixels"],
         "en": "Takes one session from raw SpikeGLX and TDT files to sorted and curated units, events on one clock, "
               "waveform metrics, cell-type labels, LFP and dopamine dF/F.",
         "ja": "1回の記録を、SpikeGLXとTDTの生ファイルから、ソーティング済みのユニット、共通の時間軸の上のイベント、"
               "波形の指標、細胞種のラベル、LFP、ドーパミンのdF/Fまで処理するパイプライン。"},
        {"name": "Behavior task control", "url": GH + "TaskControl", "tags": ["Arduino", "Bonsai"],
         "en": "Arduino and Bonsai code that runs behavioral tasks: reward delivery, lick sensing and camera synchronization.",
         "ja": "行動課題を動かすArduinoとBonsaiのコード。報酬の供給、リック検出、カメラ同期を扱います。"},
        {"name": "Photometry QC", "url": GH + "DA_comparison", "tags": ["Python", "photometry"],
         "en": "Quick quality-control scripts for Doric and TDT dopamine photometry recordings.",
         "ja": "DoricとTDTのドーパミン・フォトメトリ記録の品質確認スクリプト。"},
    ]},
    {"cat": {"en": "Web apps and games", "ja": "Webアプリとゲーム"}, "items": [
        {"name": "Hatsuan（ハツアン）", "url": None, "tags": ["Next.js", "Supabase", "pgvector", "Gemini", "LINE"],
         "en": "A place where people refine ideas with other people instead of only with AI: you post an idea and, "
               "in return, review someone else's. Reviewers are matched by field, and an idea map places ideas on "
               "axes you define, using text embeddings.",
         "ja": "AIとの壁打ちではなく、人同士でアイデアを磨き合う場です。アイデアを出した人は、お返しに他の人のアイデアを"
               "レビューします。分野に応じたレビュアーの割り当てや、埋め込みを使って自分で決めた軸の上にアイデアを"
               "並べる「アイデアの地図」を実装しました。"},
        {"name": "Hatsuan Kids", "url": None, "tags": ["Next.js", "education"],
         "en": "A facilitation screen for children's group discussions held over video calls: anonymous idea cards, "
               "building on, questioning and objecting to others' ideas, and a reflection that shows how the "
               "discussion took shape, with monthly reports to parents.",
         "ja": "ビデオ通話で行う子どものグループの話し合いを進める画面です。名前を出さずにアイデアのカードを書き、"
               "他の人の案にのっかる・質問する・反対することができ、話し合いがどう形になったかをふり返ります。"
               "保護者への月の報告も作れます。"},
        {"name": "Jibun Compass（ジブンコンパス）", "url": None, "tags": ["Next.js", "Claude API"],
         "en": "A career and reskilling guide for Japan that replaces MBTI-style typing with validated models: a Big "
               "Five and RIASEC questionnaire plus an AI interview that checks answers against real episodes, then "
               "suggests jobs, qualifications and a six-month roadmap.",
         "ja": "MBTI型の診断を、検証されたモデル（Big FiveとRIASEC）に置き換えた日本向けのキャリア・リスキリング診断です。"
               "アンケートとAI面談で行動エピソードを確かめ、向いている職業、資格、半年のロードマップを提案します。"},
        {"name": "One Truth, Two AI Lies", "url": None, "tags": ["game", "dataset", "LLM"],
         "en": "A game where players see one human answer and two answers written by AI pretending to be human, and "
               "guess which is real. The votes become a dataset of what makes an answer sound human.",
         "ja": "人間の回答1つと、人間のふりをしたAIの回答2つを見て、どれが本物かを当てるゲームです。"
               "たまった投票が「人間らしさ」のデータセットになります。"},
    ]},
    {"cat": {"en": "Early models and simulations", "ja": "初期のモデルとシミュレーション"}, "items": [
        {"name": "Wheel-runner RL environment", "url": GH + "Gym_Wheelrunner", "tags": ["Gym", "PPO"],
         "en": "A Gym environment of the step-wheel task, where an agent with recurrent PPO learns to time its steps on pegs.",
         "ja": "ステップホイール課題のGym環境。リカレントPPOのエージェントが足場に合わせてステップのタイミングを学習します。"},
        {"name": "Delayed Spiking Attractor Network", "url": None, "tags": ["spiking network", "exploration"],
         "en": "An idea model in which exploration emerges from neural instability: when no attractor wins, the "
               "restless network activity itself drives exploratory movements.",
         "ja": "探索行動が神経活動の不安定さから生まれるというアイデアのモデル。どのアトラクタにも落ち着かないときの"
               "揺らぎそのものが、探索的な動きを駆動します。"},
        {"name": "Spiking basal ganglia network", "url": GH + "SNN", "tags": ["spiking network"],
         "en": "An integrate-and-fire model of the cortex–striatum–GPe–SNr–thalamus loop with D1 and D2 pathways.",
         "ja": "D1・D2経路を含む、皮質-線条体-淡蒼球外節-黒質網様部-視床ループの積分発火モデル。"},
        {"name": "Backprop with basal ganglia", "url": GH + "BPBG", "tags": ["learning rules"],
         "en": "An early experiment combining backpropagation with a basal ganglia learning signal.",
         "ja": "誤差逆伝播と大脳基底核の学習信号を組み合わせた初期の試作。"},
        {"name": "Phase-coupled oscillators", "url": GH + "Phase_coupling", "tags": ["dynamics"],
         "en": "Simulations of coupled phase oscillators.",
         "ja": "位相結合振動子のシミュレーション。"},
    ]},
    {"cat": {"en": "Competitions and teaching", "ja": "コンペ・教育"}, "items": [
        {"name": "Medical AI competition", "url": None, "tags": ["Kaggle"], "nolabel": True,
         "en": "5th place, National Competition of Medical AI (Kaggle), 2021.",
         "ja": "全国医療AIコンテスト（Kaggle）5位（2021年）。"},
        {"name": "Neuromatch Academy", "url": None, "tags": ["teaching"], "nolabel": True,
         "en": "Teaching assistant for the Deep Learning course, 2021.",
         "ja": "深層学習コースのティーチングアシスタント（2021年）。"},
    ]},
]

# ---------------- rendering ----------------
PAGES = ["index.html", "projects.html", "publications.html", "others.html"]

def esc(s): return html.escape(s, quote=False)

def head(L, i, pre):
    t = T[L]
    page = PAGES[i] if i else ''
    alt = (f'    <link rel="alternate" hreflang="en" href="https://hirokame.github.io/{page}">\n'
           f'    <link rel="alternate" hreflang="ja" href="https://hirokame.github.io/ja/{page}">\n') if BUILD_JA else ""
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{esc(t['titles'][i])}</title>
    <meta name="description" content="{esc(t['desc'])}">
{alt}    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Noto+Sans+JP:wght@300;400;500;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="{pre}styles.css">
</head>

<body class="lang-{L}">
"""

def nav(L, i, pre):
    t = T[L]
    items = "".join(
        f'<a href="{PAGES[k] if k else "./"}" class="nav-link{" active" if k == i else ""}">{t["nav"][k]}</a>'
        for k in range(4))
    sw_label, sw_pre = t["switch"]
    sw_href = sw_pre + (PAGES[i] if i else "")
    lang_link = (f'<a href="{sw_href}" class="nav-lang" lang="{"ja" if L == "en" else "en"}">{sw_label}</a>'
                 if BUILD_JA else "")
    return f"""    <nav class="site-nav">
        <div class="nav-inner">
            <a href="./" class="nav-name">{t['name']}</a>
            <div class="nav-links">{items}{lang_link}</div>
        </div>
    </nav>
"""

def foot(pre):
    return f"""        <footer>
            <p>&copy; 2026 Kojiro Hirokane</p>
        </footer>
    </div>

    <script src="{pre}script.js"></script>
</body>

</html>
"""

def social():
    return f"""                <div class="social-links">
                    <a href="{LINKS['github']}" target="_blank" rel="noopener noreferrer" class="btn">GitHub</a>
                    <a href="{LINKS['linkedin']}" target="_blank" rel="noopener noreferrer" class="btn">LinkedIn</a>
                    <a href="{LINKS['scholar']}" target="_blank" rel="noopener noreferrer" class="btn">Google Scholar</a>
                </div>
"""

def page_home(L, pre):
    t = T[L]
    return f"""        <header class="hero">
            <div class="hero-text-content">
                <h1>{t['name']}</h1>
                <h2 class="subtitle">{t['subtitle']}</h2>
                <p class="bio">{esc(t['bio'])}</p>
{social()}            </div>
            <div class="hero-image-content">
                <img src="{pre}profile.jpg" alt="Kojiro Hirokane" class="profile-photo">
            </div>
        </header>
"""

def linkset(links, L, pre):
    out = []
    for kind, url in links:
        href = url if url.startswith("http") else pre + url
        out.append(f'<a href="{href}" target="_blank" rel="noopener noreferrer">&lt;{T[L][kind]}&gt;</a>')
    return " ".join(out)

def project_row(p, L, pre):
    t = T[L]
    paras = "".join(f"<p>{esc(b)}</p>\n" for b in p["body"][L])
    cites = []
    for title, auth, venue, year, links in p["cites"]:
        parts = [esc(title)]
        if auth: parts.append(esc(auth))
        if year == "inprep": parts.append(t["inprep"])
        elif venue: parts.append(f"<em>{esc(venue)}</em>, {year}")
        cites.append(f'<p class="project-citation">{", ".join(parts)} {linkset(links, L, pre)}</p>')
    badge = f'<span class="status status-{p["status"]}">{t["status"][p["status"]]}</span>'
    img = (f'<div class="project-image"><img src="{pre}{p["img"]}" alt="{p["alt"]}"></div>'
           if p.get("img") else "")
    cls = "project-content" if p.get("img") else "project-content no-image"
    return f"""                <div class="project-row fade-in">
                    <h4 class="project-title">{esc(p['title'][L])} {badge}</h4>
                    <div class="{cls}">
                        {img}
                        <div class="project-info">
                            {paras}                            {"".join(cites)}
                        </div>
                    </div>
                </div>
"""

def page_projects(L, pre):
    t = T[L]
    by_key = {p["key"]: p for p in PROJECTS}
    blocks = []
    for th in THEMES:
        rows = "".join(project_row(by_key[k], L, pre) for k in th["keys"])
        blocks.append(f"""            <h3 class="theme-title">{esc(th['title'][L])}</h3>
            <div class="projects-stack">
{rows}            </div>
""")
    return f"""        <section class="page-section">
            <h3 class="section-title">{t['projects_h']}</h3>
            <p class="section-lead">{t['projects_lead']}</p>
{"".join(blocks)}        </section>
"""

def bold_me(a):
    return esc(a).replace(ME, f"<strong>{ME}</strong>").replace("Hirokane, K.,", "<strong>Hirokane, K.</strong>,") \
        .replace("<strong><strong>", "<strong>").replace("</strong></strong>", "</strong>")

def publist(items, L, pre):
    lis = []
    for auth, title, venue, pdf in items:
        link = f' <a href="{pre}{pdf}" target="_blank" rel="noopener noreferrer">&lt;pdf&gt;</a>' if pdf else ""
        lis.append(f'<li class="pub fade-in">{bold_me(auth)} <span class="pub-title">{esc(title)}</span> '
                   f'<em>{esc(venue)}</em>{link}</li>')
    return "<ol class=\"pub-list\">\n" + "\n".join(lis) + "\n</ol>\n"

def page_pubs(L, pre):
    t = T[L]; s = t["pub_sections"]
    awards = "".join(f"<li>{esc(a)}</li>" for a in AWARDS[L])
    return f"""        <section class="page-section">
            <h3 class="section-title">{t['pubs_h']}</h3>
            <h4 class="sub-title">{s[0]}</h4>
{publist(JOURNALS, L, pre)}            <h4 class="sub-title">{s[1]}</h4>
{publist(PREPRINTS, L, pre)}            <h4 class="sub-title">{s[2]}</h4>
{publist(PROCEEDINGS, L, pre)}            <h4 class="sub-title">{s[3]}</h4>
{publist(TALKS, L, pre)}            <h4 class="sub-title">{s[4]}</h4>
<ul class="award-list">{awards}</ul>
            <p class="section-lead small"><a href="{LINKS['scholar']}" target="_blank" rel="noopener noreferrer">Google Scholar</a></p>
        </section>
"""

def page_others(L, pre):
    t = T[L]
    blocks = []
    for g in OTHERS:
        cards = []
        for it in g["items"]:
            name = esc(it["name"])
            link = (f'<a class="other-link" href="{it["url"]}" target="_blank" rel="noopener noreferrer">GitHub &rarr;</a>'
                    if it["url"] else "" if it.get("nolabel") else f'<span class="other-private">{t["private"]}</span>')
            tags = "".join(f'<span class="tag">{esc(x)}</span>' for x in it["tags"])
            cards.append(f"""                    <div class="other-card fade-in">
                        <h5>{name}</h5>
                        <p>{esc(it[L])}</p>
                        <div class="other-foot"><div class="tags">{tags}</div>{link}</div>
                    </div>
""")
        blocks.append(f"""            <h4 class="sub-title">{g['cat'][L]}</h4>
                <div class="others-grid">
{"".join(cards)}                </div>
""")
    return f"""        <section class="page-section">
            <h3 class="section-title">{t['others_h']}</h3>
            <p class="section-lead">{t['others_lead']}</p>
{"".join(blocks)}        </section>
"""

def build():
    langs = (("en", ""), ("ja", "ja")) if BUILD_JA else (("en", ""),)
    for L, sub in langs:
        pre = "../" if sub else ""
        outdir = os.path.join(ROOT, sub)
        os.makedirs(outdir, exist_ok=True)
        bodies = [page_home, page_projects, page_pubs, page_others]
        for i, fn in enumerate(bodies):
            doc = head(L, i, pre) + nav(L, i, pre) + '    <div class="content-wrapper">\n' + fn(L, pre) + foot(pre)
            with open(os.path.join(outdir, PAGES[i]), "w", encoding="utf-8") as f:
                f.write(doc)
    print(f"built {4 * len(langs)} pages")

if __name__ == "__main__":
    build()
