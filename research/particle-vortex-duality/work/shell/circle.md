# 整数绕数与真周期上的四流

**研究推导，待复核。** 先在任意有限铁磁余弦 XY 图，包括部分角钉零的图上，取实边表 $A$，在相应零偏移的 Fourier 流 $I$ 上要求 $W=A\cdot I$ 为整数值。写 $v=E W^2$。则
$$
                \boxed{\qquad
                   \kappa_4(W)\ge 2v^2 e^{-2\pi^2 v}.
                \qquad}                                            \tag{1}
$$
这个下界只看方差。下文用它给周期立方体的分离四流见证，未把该周期律当作全格极限。

## 证明

取两份独立流的绕数 $W,W'$，$S=W+W',D=W-W'$。在[共同无向图的和差定向 (1)–(2)](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)中，给定全部无向边副本 $M$ 后，$S,D$ 独立同律且 $\operatorname{Var}(E[S^2\mid M])=2\kappa_4(W)$。故
$$
             |\operatorname{Cov}(S^2,e^{\mathrm itD})|
                               \le\sqrt{2\kappa_4(W)} .
$$
令 $\phi(t)=E e^{\mathrm itW}>0$，$d(t)=-\log\phi(t)$。正性来自实相位配分。左边恰是
$$
       2|-\phi''\phi+(\phi')^2-v\phi^2|
                           =2\phi(t)^2|d''(t)-v| .
$$
按[实相位的二次上界 (3)](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)，$|t|\le\pi$ 时 $\phi(t)^2\ge e^{-\pi^2v}$。$d'$ 在两端相同，故 $d''$ 在该区间的均值为零。对 $|d''-v|$ 取均值即得 (1)。

## 只用一个较小的标准柱

在 $\beta_\chi$，给定任一二进 $r$ 使 $\mathcal T_r\le K$。取 $R=2^h r$，固定 $h\ge8$，读边长 $R$ 的周期立方体任一方向的真空绕数 $W_R$。则
$$
                0<c_{K,h}\le\operatorname{Var}W_R\le C_{K,h},
           \qquad \kappa_4(W_R)\ge c'_{K,h}>0 .                   \tag{2}
$$
上界按[贴片与压强 (2)](../current/density.md#相同的尾部下密度)，同时 $\operatorname{Tr}P^R\le C_{K,h}$，$P$ 为时间层转移除以首值。由[柱曲率的下跌 (3)–(4)](../../../ising-to-o-n/work/continuity/charge-frequency.md#曲率的下跌)及其后小曲率段的同一荷一结论，在 $s=8r$ 的自由横截面 $[-4s,4s]^2$ 有 $s E_1\le C(1+K)$。用横截面增边或两磁腿的指数率识别，$R$ 周期截面上的最低一荷能量至多为此 $E_1$。其首态对方差的贡献至少为 $e^{-R E_1}/\operatorname{Tr}P^R$。这证第一式，再用 (1)。

在四个互异时间层上各对全部横截面求和，整数净流在每层均恰为 $W_R$。层间无同键接触，因此四枚时间正向实角流的连通期望求和即为 (2) 最后的四阶量。每个一阶插入相差的公共因子为 $\pm\mathrm i$，四次相乘为一。若取[周期分离极限](cyclic.md#定理)中的好柱纪录，还可直接令 $R$ 为该纪录本身，在[先前窗口](cyclic.md#向后找一个尺度)中取与 $R$ 成足够小固定比例的好柱。此时 $h$ 的可能值有限，共用同一下界。四个时间位置任取固定互异值，按 $R^2$ 归一后对四份横坐标的 Riemann 和收敛，给周期分离四点的连通核非恒零。此结论在周期盒不要求普通磁场见证或实时间实现。
