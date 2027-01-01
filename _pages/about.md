---
permalink: /
title: ""
excerpt: ""
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

{% if site.google_scholar_stats_use_cdn %}
{% assign gsDataBaseUrl = "https://cdn.jsdelivr.net/gh/" | append: site.repository | append: "@" %}
{% else %}
{% assign gsDataBaseUrl = "https://raw.githubusercontent.com/" | append: site.repository | append: "/" %}
{% endif %}
{% assign url = gsDataBaseUrl | append: "google-scholar-stats/gs_data_shieldsio.json" %}

<span class='anchor' id='about-me'></span>


<!-- I am currently an undergraduate student in the Turing Class at the School of Information, Renmin University of China, advised by Prof. [Chongxuan Li](https://zhenxuan00.github.io/).  -->
I am currently a second-year Ph.D. student at the [Gaoling School of Artificial Intelligence](http://ai.ruc.edu.cn/), [Renmin University of China](https://www.ruc.edu.cn/), advised by Prof. [Chongxuan Li](https://zhenxuan00.github.io/). I was also fortunate to collaborate with Prof. [Stefano Ermon](https://cs.stanford.edu/~ermon/) and Prof. [Yi Wu](https://jxwuyi.weebly.com/).

My research focuses on developing principled, scalable, and efficient algorithms for deep generative models and reinforcement learning, with applications to language and video models.


  


<span class='anchor' id='-xl'></span>

# Education
- *2025.09 - Present*, <a href="https://www.ruc.edu.cn//"><img class="png" src="/images/RUC.png" width="23pt"></a>  Gaoling School of Artificial Intelligence, Renmin University of China, Beijing, China, Ph.D. Student
- *2021.09 - 2025.6*, <a href="https://www.ruc.edu.cn//"><img class="png" src="/images/RUC.png" width="23pt"></a>  School of Information, Renmin University of China, Beijing, China, Undergraduate

 
<span class='anchor' id='-lwzl'></span>

# Selected Publications  <a href='https://scholar.google.com/citations?user=6-wCRsoAAAAJ'>  <img src="https://img.shields.io/endpoint?logo=Google%20Scholar&url={{ url | url_encode }}&labelColor=f6f6f6&color=9cf&style=flat&label=citations"></a>

<div class='paper-box'><div class='paper-box-image paper-box-image-sm'><div><img src='images/csf.png' alt="Causal Self Forcing overview" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

Causal Self Forcing: Causal Teachers Beat Bidirectional Teachers in Interactive Video Model Distillation.  \\
***Jingyang Ou***, *Ziheng Chen, Hongzhou Zhu, Liangyu Yuan, Yicheng Ji, Wenbo Su, Bo Zheng, Chongxuan Li* \\
[[Paper]](https://arxiv.org/abs/2611.38678) [[Code]](https://github.com/ML-GSAI/Causal-Self-Forcing) [[Demo]](https://jingyangou.github.io/Causal-Self-Forcing-Demo/)
</div>
</div>



<div class='paper-box'><div class='paper-box-image paper-box-image-sm'><div><img src='images/espo_method.png' alt="ESPO method overview" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

Principled RL for Diffusion LLMs Emerges from a Sequence-Level Perspective.  \\
***Jingyang Ou***, *Jiaqi Han, Minkai Xu, Shaoxuan Xu, Jianwen Xie, Stefano Ermon, Yi Wu, Chongxuan Li* \\
International Conference on Learning Representations (**ICLR**), 2026 \\
[[Paper]](https://arxiv.org/abs/2512.03759) [[Code]](https://github.com/ML-GSAI/ESPO) [[Demo]](https://jingyangou.github.io/ESPO-Demo/)
</div>
</div>

<div class='paper-box'><div class='paper-box-image paper-box-image-sm'><div><img src='images/radd_formula.png' alt="RADD concrete score decomposition" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

Your Absorbing Discrete Diffusion Secretly Models the Conditional Distributions of Clean Data. \\
***Jingyang Ou***, *Shen Nie, Kaiwen Xue, Fengqi Zhu, Jiacheng Sun, Zhenguo Li, Chongxuan Li* \\
International Conference on Learning Representations (**ICLR**), 2025 \\
<span style="color: red;">Proves that masked diffusion models admit a simplified training objective and a time-independent network parameterization.</span>
<span style="color: #1d4ed8;">Adopted by <strong style="color: #1d4ed8;">Google DeepMind</strong> (<a href="https://arxiv.org/html/2608.00146v1">DiffusionGemma</a>),
<strong style="color: #1d4ed8;">NVIDIA</strong> (<a href="https://arxiv.org/html/2607.05722v1">Nemotron-Labs-Diffusion</a>), and
<strong style="color: #1d4ed8;">ByteDance</strong> (<a href="https://arxiv.org/html/2508.02193v1">Seed Diffusion</a>).</span><br>
[[Paper]](https://arxiv.org/abs/2406.03736) [[Code]](https://github.com/ML-GSAI/RADD) [[Poster]](https://iclr.cc/media/PosterPDFs/ICLR%202025/28131.png?t=1744086454.3173294)
</div>
</div>

<div class='paper-box'><div class='paper-box-image paper-box-image-sm'><div><img src='images/llada.png' alt="LLaDA zero/few-shot benchmarks" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

Large Language Diffusion Models.  \\
*Shen Nie, Fengqi Zhu, Zebin You, Xiaolu Zhang, **Jingyang Ou**, Jun Hu, Jun Zhou, Yankai Lin, Ji-Rong Wen, Chongxuan Li* \\
<span style="color: red;">Oral</span>, Advances in Neural Information Processing Systems (NeurIPS), 2025. \\
<span style="color: red;">Long Paper Best Paper Award, DeLTa@ICLR 2025</span> \\
[[Paper]](https://arxiv.org/abs/2502.09992) [[Code]](https://github.com/ML-GSAI/LLaDA) [[Demo]](https://ml-gsai.github.io/LLaDA-demo/)

</div>
</div>

<span class='anchor' id='-ryjx'></span>

# Awards
- **Outstanding Undergraduate Thesis** (1 recipient per department), 2025
- **Finalist**, Mathematical Contest in Modeling (*top 2%*), 2023
- **National First Prize**, National College Student Mathematical Modeling Competition (*top 0.60%*), 2022



<span class='anchor' id='-gzsx'></span>

# Internships
<div class='intern-box'>
  <img src='images/alibaba.png' alt="Alibaba">
  <div>
    <p><strong><a href="https://www.alibabagroup.com/">Alibaba Token Hub, Alibaba Group</a></strong></p>
    <p>Research Intern</p>
    <p class='intern-meta'>2026.01 - Present</p>
    <p class='intern-meta'>Beijing, China</p>
  </div>
</div>

<div class='intern-box'>
  <img src='images/antresearch.png' alt="Ant Research">
  <div>
    <p><strong><a href="https://www.antresearch.com/">Ant Research</a></strong></p>
    <p>Research Intern</p>
    <p class='intern-meta'>2025.03 - 2025.12</p>
    <p class='intern-meta'>Beijing, China</p>
  </div>
</div>

