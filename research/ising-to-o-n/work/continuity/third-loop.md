# 三分量的剩余刚度与单色配对圈

取三维最近邻三分量单位球面模型，$0<\beta<\infty$，$m_\beta=0$。记 $\rho_*$ 为[零动量刚度](pressure-reverse.md)。以下把剩余的一维方向交给一份带边权的零场 Ising 图。[四阶分散](loop-spread.md#三单圈与分色)进一步表明，正刚度会迫使连接任意两只宏观球的圈数依概率趋于无穷。尚未由此解决三分量的零刚度。以下为研究推导，待复核。

## 一　每个圈都定向

在有限环面逐边作指数幂展开，给边副本编号，每点偶度的半边全部配对。度 $2k$ 的点每个配对权为 $1/(3\cdot5\cdots(2k+1))$，每个闭圈乘三。保留常规的边系数 $\beta^{m_e}/m_e!$ 并用零场配分归一。记圈族为 $\mathcal L$。对实边表 $a$，记 $w_\ell$ 为沿圈 $\ell$ 按任意取向对 $a$ 作代数和。对 $0<p\le1$ 写
$$
     F_p(\mu a)=
       \log\mathbb E\prod_{\ell\in\mathcal L}
                  [1-p+p\cosh(\mu w_\ell)] .
$$
$p=2/3$ 正是一个平面加纯虚角的对数增压，由转动沿圈相乘的迹公式得到。$p=1$ 时每个圈都可独立定向并让方向承载偏移。

取空间横向边长 $L$ 为 $2l$ 的倍数、时间偶周期 $n$。在横向边长 $l$ 的每个正方块上各取一个符号，在该块全部时间边取相同的 $a=\pm1$，其余边为零。记 $V=n L^2$。对每个固定 $p>0,\mu\in\mathbb R$，有
$$
   \left|F_p(\mu a)-F_{2/3}(\mu a)\right|
                \le C_{\beta,p,\mu}\,V(1/l+1/n) .                   \tag{1}
$$
事实上每个 $w_\ell\ne0$ 的圈都经过横向块间的边，或经过指定的一张时间接缝。两个 $p$ 在该圈上给出的因子之比介于两固定正常数之间。设这些边的集合为 $D$。上界可将物理偏移配分内 $D$ 上的耦合乘固定常数 $b=\max(1,3p/2)$，下界用 $\min(1,3p/2)$。因为有贡献的圈数不超过 $D$ 上的边副本数，且 $[1+p(x-1)]/[1+(2/3)(x-1)]$ 在 $x\ge1$ 位于 $1$ 与 $3p/2$ 之间。

只需考虑放大的上界。设 $U_D$ 为副本数，取物理偏移下的圈律。对 $b<1$，用 Jensen 下界 $\log\mathbb E b^{U_D}\ge(\log b)\mathbb E U_D$，而 $\mathbb E U_D\le\log\mathbb E e^{U_D}$。故只须控制固定 $b>1$。

先改每层的横向边。无论是否加了这些偏移，转移核仍正自伴，见[横截面分块](pressure-reverse.md#二横截面分块给出反向比较)。增加横边改动两端乘子，乘子上界为 $\exp(C L^2/l)$，故对数范数最多增大 $C L^2/l$。再将一张时间接缝改成放大耦合的转移 $T'$。写 $T$ 为已改横边但未改时间缝的转移，$T_0$ 为物理偏移下原耦合的转移。用
$$
 \operatorname{Tr}(T^{n-1}T')\le \|T\|^{n-1}\operatorname{Tr}T',
       \qquad \operatorname{Tr} T_0^n\ge\|T_0\|^n .
$$
$\log\operatorname{Tr} T'\le C L^2$ 由对角核积分，$\log\|T_0\|\ge0$ 可用常数函数取矩阵元，角积分和第三轴幂展开保留常数项即可。得到 (1)。常数在 $|\mu|\le1$ 上可取一致，没有逐条估计非恒定偏移图的边导数。

由同一横向删边和翻面论证，对每个固定 $\mu$ 有
$$
     \lim_{l\to\infty}\limsup_{L\to\infty}\limsup_{n\to\infty}
         \sup_a\,|V^{-1} F_p(\mu a)-g_0(\mu)|=0,                   \tag{2}
$$
这里上确界只取上述块符号。$g_0$ 是单平面体增压。各取极限保持指定的整除条件。特别地，在固定非零 $\mu$ 下可以免费让每个圈都承载偏移。

## 二　单色 Ising 项

按原零场抽 $r_i=|s_i^3|$。给定 $r$，前两轴来自边权 $\beta\sqrt{1-r_i^2}\sqrt{1-r_j^2}$ 的圆周图，第三轴来自边权 $\beta r_i r_j$ 的 Ising，两者独立。记 $P_r(\mu a)$ 为这张条件圆周图的对数增压。对 Ising 图，按普通零场整数流展开取边重数，各顶点偶度。给定重数后，每个顶点各自均匀抽全部配对之一，得到圈族 $\mathcal C$。置
$$
       B_r(\mu a)=\log\mathbb E_r\prod_{\ell\in\mathcal C}
                         \cosh(\mu w_\ell),\qquad
       U_r(a)=\mathbb E_r\sum_{\ell\in\mathcal C} w_\ell^2.
$$
有精确公式
$$
 \begin{aligned}
   F_1(\mu a)&=\log\mathbb E_r^{\,0}
                           e^{P_r(\mu a)+B_r(\mu a)},\\
   \mathbb E_r^{\,0} U_r(a)&=\tfrac12 F_{2/3}''(0;a),\qquad
   \mathbb E_r^{\,0}P_r(\mu a)\ge\tfrac12\mu^2 F_{2/3}''(0;a).
 \end{aligned}                                                       \tag{3}
$$
$\mathbb E_r^{\,0}$ 是对真实振幅的零场平均，双撇表示沿 $\mu a$ 在零偏移的二阶导。

确实，在未加偏移的三分量圈图中，给每个圈以 $2/3,1/3$ 的概率独立指定平面和第三轴。也可先按这两类展开每条边，再积分 $r$。在有 $2u,2v$ 条平面和第三轴腿的一点，振幅因子均值为
$$
         \frac{(1)_u(1/2)_v}{(3/2)_{u+v}} .
$$
分别乘圆周配对权 $1/(2^u u!)$ 和 Ising 均匀配对权 $1/(2^v(1/2)_v)$，正好是原球面配对权。不同颜色的边标号分配消去阶乘。故两种抽法同律。全圈都偏移时，在两类中都以 $\cosh$ 加权，得到第一式。对仅平面偏移的二阶导数和第三轴二阶导数分别计圈，比例为二比一。最后一项由每个条件圆周图上的[二次下界](cumulant.md#共同无向图)得到。

## 三　两个极限的次序

用 $\mathbb E_a$ 表示块符号独立公平平均。由 (2)、(3) 及 Jensen，有
$$
 \boxed{\begin{aligned}
  &\lim_{\mu\downarrow0}\limsup_{l\to\infty}\limsup_{L\to\infty}
     \limsup_{n\to\infty}
           \frac{\mathbb E_a\mathbb E_r^{\,0}B_r(\mu a)}{V\mu^2}=0,\\
  &\liminf_{l\to\infty}\liminf_{L\to\infty}\liminf_{n\to\infty}
           \frac{\mathbb E_a\mathbb E_r^{\,0}U_r(a)}V
                           \ge \rho_*/2 .
 \end{aligned}}                                                      \tag{4}
$$
实际上[横向分块 (4)–(5)](pressure-reverse.md#二横截面分块给出反向比较)给 $V^{-1}\mathbb E_a F_{2/3}''(0;a)$ 的逐次下极限至少是 $\rho_*$。故第一行的三个内层上极限至多为 $g_0(\mu)/\mu^2-\rho_*/2$，由[二次系数公式](pressure-reverse.md#定理)趋零。

因此若能在上述条件 Ising 图证明 $\mathbb E_a\mathbb E_r^{\,0} B_r(\mu a)\ge c\mu^2\mathbb E_a\mathbb E_r^{\,0}U_r(a)$，其中 $c>0$ 固定，允许按 (4) 次序的 $o(V\mu^2)$ 误差，就有 $\rho_*=0$。不需最优系数。反之若 $\rho_*>0$，则决定方差的圈必须在以下意义下逃走。对每个固定 $D<\infty$，
$$
 \limsup_{l\to\infty}\limsup_{L\to\infty}\limsup_{n\to\infty}
 \frac1V\mathbb E_a\mathbb E_r^{\,0}\mathbb E_r
             \sum_{\ell\in\mathcal C:\,|w_\ell|\le D} w_\ell^2=0 .
$$
这条消失本身不需要 $\rho_*>0$。用 Jensen 将 $B_r$ 从下界为各圈 $\log\cosh(\mu w_\ell)$ 的均值，固定 $D$ 后用 $|\mu|D\le1$ 即可。它未控制总的二阶尾。这里在同一图上有一个真实角模型和一个均匀配对的单色模型，不能把真实角模型的双副本独立定向直接用于后者。


## 四　随块长增长的截断

上面的固定 $D$ 可以换成任意固定倍的 $\sqrt l$。即任取 $0<D<\infty$，
$$
  \boxed{\quad
  \limsup_l\limsup_L\limsup_n
   \frac1V\mathbb E_a\mathbb E_r^{\,0}\mathbb E_r
         \sum_{\ell\in\mathcal C:\,|w_\ell|\le D\sqrt l} w_\ell^2=0 .
  \quad}                                                             \tag{5}
$$
按独立圈色，这也适用于整个三分量圈族，左边的有限量只须乘三。

事实上，对每个固定 $l$ 和 $0<\mu\le1$，(1) 以及删去和补回块间边的范数比较给
$$
   \limsup_L\limsup_n \frac1V\mathbb E_a F_1(\mu a)
                        \le g_0(\mu)+C_\beta/l .
$$
固定 $l$ 时，先送 $n$ 再送 $L$，单平面常偏移的单位体积压强增量正好趋于 $g_0(\mu)$。取 $\mu=B/\sqrt l$，其中 $B>1$ 固定。再按 (3) 扣掉圆周项，得到
$$
 \limsup_l\limsup_L\limsup_n
    \frac{\mathbb E_a\mathbb E_r^{\,0}B_r(\mu a)}{V\mu^2}
                   \le C_\beta/B^2 .
$$
用 $\log\cosh u\ge c u^2/(1+|u|)$，(5) 的左端至多为 $C'_\beta(1+BD)/B^2$。固定 $D$ 再送 $B\to\infty$ 即得 (5)。

这里控制的是在块符号下的**代数和**，没有断言这些圈的时间直径或长度同阶。即使每个固定的圈都有限，也还需要对随尺度移动的二阶权作估计。
