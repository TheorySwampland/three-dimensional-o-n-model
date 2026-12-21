# 按轨迹上的时间排序，保留一座不加势的增长小盒

**研究推导，待复核。** 三维临界自由 XY，采用[半空间纪录](../shield/record.md)的 W 及无纯接触假设。以下定量不等式只用该页所列的区间比较、[相对矩](power.md)及[严格半空间首达](../passage/peak.md#用首达得到线性总质量)。记 $m_s=s^3 b_s$，$g_s$ 为一荷轴值，$q_s=b_s/g_s$，$X_R=\sum_{Q_R}G$。以内盒
$$
    E=[0,R)^3\cap\mathbb Z^3,\qquad
    W_R=E+\{z:-4R\le z_1\le-2R,\quad |z|_\infty\le2L R\}
$$
为起点集和远端集，$L$ 为充分大的固定常数。所有计算在包含二者充分大固定倍数邻域的自由盒内成立，亦可在固定尺度时穷竭。$W_R$ 作端点权时是指示函数，不除体积。

按第一坐标优先的字典序对全部格点排序，写 $z\succ x$。取 $1\le s\le R/100$ 为二进半径，$R$ 也取二进。对每个 $x\in E$ 独立指定以下时间势，
$$
         v^{[x]}(z)=\frac1{m_s}\,
               \mathbf1_{\{z\succ x,\ |z-x|_\infty>s\}}.            \tag{1}
$$
用[随机根闭迹](../interior/damping.md)从 $p=1$ 按该势读一单位时间，所得半径为 $p$。记对应期望为 $\mathbb E_x$，在这份图上写
$$
        H_x=F^p_{x W_R},\qquad U_x=U^p_x(W_R,W_R).
$$
每根磁腿乘所在点半径，$U_x$ 的二荷腿乘 $p_x^2$。将 (1) 中的系数增至任意更大的数，直至原始步列完全回避这批点，下面的结论仍成立。

## 一个时间秩上界

对任意固定实数 $p_*>1$，
$$
 \boxed{\begin{aligned}
             \sum_{x\in E}\mathbb E_x H_x&\ \gtrsim R^4,\\
             \sum_{x\in E}\mathbb E_x U_x
                &\ \lesssim_{p_*}
             R^3 X_R\,m_s (X_R/X_s)^{1/p_*}.
 \end{aligned}}                                                       \tag{2}
$$
第一式逐点有 $\mathbb E_x H_x\gtrsim R$。由[严格端段 (3)](../passage/peak.md#用首达得到线性总质量)在半径 $2R$ 的路，平移使首点在 $x$，此后第一坐标严格小于 $x_1$，故不付 (1) 的任何势，端点在 $W_R$。在包含这些路的固定倍数盒内，删除未走的外边只使步列权增加。

为证第二式，对一条从 $W_R$ 到 $W_R$ 的完整普通桥，令
$$
          M=\max_{x\in E} T_{x+Q_s},
          \qquad L_x=\sum_{z\in E,\ z\succ x}T_z .
$$
将 $E$ 从大到小扫过，$x$ 的停留量占据秩区间 $[L_x,L_x+T_x]$。在 $x$ 要付势的总时间至少为 $(L_x-M)_+$。因为 $T_x\le1$，对这个区间内任意 $t$ 都有
$$
          \exp[-v^{[x]}\cdot T]
                     \le \exp[-(t-M-1)_+/m_s] .
$$
对全部秩区间积分，得**逐路径**不等式
$$
             \sum_{x\in E} T_x e^{-v^{[x]}\cdot T}
                                  \le M+1+m_s .                     \tag{3}
$$
不要求最大点只有一次访问。若不留小盒，可取 $s=0$，把势强度固定为一，此时 (3) 的右端可改成二。第一坐标相同的其它位置已由字典序处理，不会多付一整层的时长。

记 $\Pi_{W_R W_R}$ 为双远端桥的总测度，质量至多 $C R^3 X_R$。对边长 $O(s)$、与 $E$ 相距 $O(s)$ 的一座格胞 $D$，只需取边长至多 $4s$ 且相距至多 $4s$。用[两外端相对矩 (3)](power.md)于每对远端，两腿均有全格 $C g_R$ 上界，得到
$$
    \int T_D^{p_*}\,d\Pi_{W_R W_R}
        \lesssim_{p_*} R^6 g_R^2\,s^3 m_s^{p_*}/X_s .
$$
以 $O((R/s)^3)$ 个这样的格胞覆盖全部 $x+Q_s$，每一小盒包含在一个用到的胞中。由 $R^3g_R\asymp X_R$ 得
$$
      \int M^{p_*}\,d\Pi_{W_R W_R}
                      \lesssim_{p_*} R^3 X_R\,(X_R/X_s)\,m_s^{p_*}.
$$
用 Hölder 及 $m_s\gtrsim1$ 积分 (3)，再由[带一次切口的衰减 (3)](../interior/damping.md#二点和一访)即得 (2) 第二式。无限势可在固定有限图上取递增极限，半径有逐点极限，有限图二点、三点均连续。

## 按单根远腿取样

设
$$
       P_s=\frac{\sum_{x\in E}\mathbb E_x H_x}{|E|X_R},
       \qquad
       d\mathbb Q_s(x,p)=\frac{H_x\,d\mathbb P_x(p)}{|E|X_R P_s} ,
$$
$\mathbb P_x$ 指 $\mathbb E_x$ 对应的削弱图律。则
$$
 \boxed{\quad
   \mathbb E_{\mathbb Q_s}\frac{\sqrt{U_x}}{H_x}
       \lesssim_{p_*} \frac1{P_s}
             \sqrt{\frac{m_s}{X_R}}\,(X_R/X_s)^{1/(2p_*)}.
 \quad}                                                              \tag{4}
$$
这是 Cauchy 与 (2)。没有把退化图上的 $U_x$ 与两份独立的 $H_x$ 相乘。$H_x=0$ 的样本在 $\mathbb Q_s$ 下无质量。

由 W 下 $X_R=R^{3/2+o(1)}$，$m_s\lesssim X_s$，$P_s\gtrsim R/X_R$。任取固定 $0<\delta<1/3$，$s\asymp R^\delta$，先让 $p_*$ 足够大，则对任何固定 $\epsilon>0$，
$$
         \mathbb Q_s\left\{\frac{U_x}{H_x^2}
                          > R^{-(1-3\delta)/2+\epsilon}\right\}
                                                \longrightarrow0 . \tag{5}
$$
无保护盒时用 (3) 的常数上界，$\delta=0$ 得到同式。此处 $s>0$ 时，势的支撑离所选位置至少 $s$，但所抽取的根闭迹仍可以经过保护盒，不能认定盒中全部半径未动。

## 两根独立远腿的必要重叠

在 $\mathbb Q_s$ 的一份图上归一化 $x\to W_R$ 的普通桥，记各点访问次数的均值为 $a_z$，首尾都计入。由[两迹合并 (2)](../../large-charge/twotrail.md#合并)，使用图 $pJp$ 和端点权 $p_w\mathbf1_{W_R}(w)$，有
$$
      \log \frac{2 H_x^2}{U_x}\le C\sum_z a_z^2 .
$$
这也可直接用所引文 (5) 对两根独立的普通桥作 Jensen，根部因子 $p_x^2$ 抵消。于是 (5) 迫使在典型的加权削弱图上 $\sum_z a_z^2\gtrsim_\delta\log R$。若在这样一组 $s$ 上能对正比例的 $\mathbb Q_s$ 样本建立 $U_x/H_x^2\ge R^{-o(1)}$，即与 W 冲突。目前没有这样的下界。

这一结论与[严格半空间的同侧合并](../passage/peak.md#一项必要的幂次损失)的差别在于，允许在最大点周围保留一座增长小盒，也容许一侧有有限的时间势。两臂的相对权在根闭迹削弱后的同一张无场图上比较。式 (2) 的第二行不要求势在不同 $x$ 的实验之间有任何独立性。
