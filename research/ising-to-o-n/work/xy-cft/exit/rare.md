# 局部罕见事件与带独立噪声的外部任意测试

**条件推导，待复核。** 目标是估计两份邻近共形场的 Hellinger 距离时，允许用依赖全部粗读数的最优检验。它通常上确界为一，但在两份真律下均方根很小。本页给局部异常事件同时付出其概率及这个均方根的估计。局部事件可以与粗测试使用同一真磁场，乃至共用一部分观测噪声。

## 一致径向准备

取一族三维共形磁场 $P$，$\Delta_P\in(1/2,1)$ 在紧区间内。用[磁矩界](../../os/field.md)、共同有界的二点系数以及[径向准备](../isolation/band.md)。给定有限的 $b'>b>0$，要求固定有限个支于单位球内的普通光滑磁多项式在每份场的 $[0,b']$ 径向投影上张成此谱带，取原像的算子范数在族上一致有界，有限个系数用欧氏范数。仅有一个场且有界谱带有限维时自动成立。

此要求可在一片共形场中局部取得。假设每个固定有界谱带的维数在片上一致有界，按[谱测度连续性](../isolation/fixed.md#一片上保持同一个谱点)，在原片取 $[0,b'+1)$ 维数最大的场。在该场取有限个普通磁多项式及一个连续谱截断函数，函数在 $[0,b']$ 为一，在 $[b'+1,\infty)$ 为零，在 $[0,b'+1)$ 严格为正。使截断后的 Gram 矩阵正定且阶数为该最大值。这在一片邻域中仍有共同正下界，故截断后的向量张成 $[0,b'+1)$。投影到 $[0,b']$ 即得所需的一致右逆。

令 $V$ 是任意单位球内普通读数，$\Pi_b$ 为 $[0,b]$ 的径向投影，$0<h<1$，$1<p<2$。则
$$
       \|\Pi_b[V]\|_{\rm rad}
             \le C_p h^{-b}\|V\|_p + C h^{b'-b}\|V\|_2 .             \tag{1}
$$
事实上任取该带内单位向量 $v$，用上述多项式 $P_v$ 在 $[0,b']$ 上准备 $h^{-D_{\rm rad}}v$，系数范数至多 $C h^{-b}$。将其支撑按 $h$ 收缩，径向上给 $v$ 加范数至多 $C h^{b'-b}$ 的高能尾。普通概率空间上 $p/(p-1)$ 阶矩范数至多 $C_p h^{-b}$，反演亦然。因此以反射配对及 Hölder 立即得到 (1)。允许 $V$ 先由球内的独立随机性取条件平均。

## 粗读数

固定 $\epsilon\downarrow0$，$K,N,\theta>0$，其中 $N$ 可任意大，$\theta$ 可任意小。粗信号向量 $S$ 取各整数格平移的同一双分量光滑紧支单位窗积分，格索引只用任意有限子集。令
$$
        Z\sim N(0,I),\qquad |f|\le1,\qquad
        \|f(S+Z)\|_2\le\omega,\qquad \epsilon^K\le\omega\le1 .
$$
$Z$ 独立于场。设 $\mathcal B$ 是依赖任一半径 $\epsilon^{1/2}$ 球内磁场及额外独立随机性的事件，球心 $x$ 任意。只需上节的一组有限 $b',b$，由 $K,N,\theta$ 选取。令
$$
               g(s)=\left(\mathbb E_Z |f(s+Z)|^2\right)^{1/2}.
$$
则一致有
$$
    \boxed{\qquad
       \mathbb E[\mathbf1_{\mathcal B} g(S)]
            \le C \epsilon^{-\theta}\omega\Pr(\mathcal B)
                                      +C\epsilon^N .
      \qquad}                                                       \tag{2}
$$
常数不依赖粗表长。允许粗格旋转平移，只需每个半径一球相碰的窗数一致有界。这里不要求 $\mathcal B$ 与粗信号隔开。

## 空环

$f$ 几乎处处为零时直接成立。否则 $g>0$ 光滑。对每个固定 $j$、$\delta>0$，任意 $j$ 个单位方向的导数有
$$
                       |\partial^j g(s)|\le C_{j,\delta}g(s)^{1-\delta}.
                                                                    \tag{3}
$$
先对 $g^2$ 微分，定向高斯 Hermite 多项式在任意固定阶范数一致有界。对 $|f|^2$ 用 $1+\delta'$ 阶 Hölder，得到 $C_{j,\delta'}g^{2/(1+\delta')}$。开根微分时至多出现 $j$ 个因子，取足够小的 $\delta'$ 即得 (3)。此外 $|s'-s|\le1$ 时，高斯平移公式和同样的 Hölder 给 $g(s')\le C_\delta g(s)^{1-\delta}$。

令 $r_0=\epsilon^{1/4}$，$S_0$ 删去 $B_{r_0}(x)$ 内的信号。差只在有界个分量非零，每个固定阶范数至多 $C_q r_0^{3-\Delta_P}$。由 (3) 及平移界，任取固定小 $\delta>0$，
$$
                  \|\partial^j g(S_0)\|_2
                         \le C_{j,\delta}\omega^{1-\delta}.
$$
在 $|S-S_0|>1$ 用任意高矩及 $\omega\ge\epsilon^K$ 即可。导数本身一致有界，故乘上固定有限个有任意固定矩界的环上信号后，仍有同式，只需预先把 $\delta$ 取小。

在 $S_0$ 处对 $g(S)$ 作 Taylor 展开到次数 $J-1$，余量的期望至多 $C_J r_0^{(3-\Delta_P)J}$。取 $J>2N+2$。置
$$
       r_j=\epsilon^{1/4+j/(4J)},\qquad 0\le j\le J .
$$
把 $S-S_0$ 按 $J$ 个环 $r_{j+1}<|y-x|\le r_j$ 及最内球拆开。每个次数不超过 $J-1$ 的单项式至少空出一个环。内侧因子 $V$ 包含事件指示和该环内沿以内的信号积，外侧 $U$ 包含导数及外沿以外的信号积。先对额外随机性取平均。对任意小 $\delta>0$，有
$$
       \|V\|_2\le C,\qquad
       \|V\|_{1+\delta}\le C_\delta\Pr(\mathcal B)^{1-2\delta},
                       \qquad
       \|U\|_2\le C_\delta \omega^{1-\delta}.
$$
这是 Hölder 和上段的估计。支撑恰到球面时可将内、外半径分别乘二、除二，仍有相同的传播幂次。

现传播内侧的径向态跨过空环。能量超过 $b$ 的部分给 $C\epsilon^{b/(4J)}$，低带由 (1) 控制。取 $b>4J(N+1)$，$h=\epsilon^{\theta/(4b)}$，$b'$ 足够大使 $h^{b'-b}\le\epsilon^{N+1}$。于是
$$
       |\langle VU\rangle|
          \le C_\delta\epsilon^{-\theta/4}
                     \Pr(\mathcal B)^{1-2\delta}\omega^{1-\delta}
                            +C_\delta\epsilon^{N+1}.
$$
若 $\Pr(\mathcal B)<\epsilon^{2N+2}$，原式 (2) 由 $g\le1$ 已知。否则用 $\omega\ge\epsilon^K$，取 $\delta>0$ 充分小即得 (2)。拆出的项数仅依赖 $J$ 及单位窗。没有对罕见事件的条件分布施加符号或矩条件。

## 与细格共用噪声

若 $\widehat S$ 是用细格的真信号构成的近似，$Z'$ 是细格全部标准噪声，$A$ 为确定矩阵，令
$$
       F^{\rm obs}=
          \mathbb E_{\xi} f(\widehat S+A Z'+\xi),\qquad
                   \xi\sim N(0,I-AA^*) .
$$
其中 $\xi$ 独立，$AA^*\le I/2$，$\operatorname{tr}(AA^*)\le C$。假设 $\Pr(|\widehat S-S+A Z'|>1)\le C\epsilon^N$。当 $\mathcal B$ 可读球内磁场及任意 $Z'$ 时，
$$
       \mathbb E[\mathbf1_{\mathcal B}|F^{\rm obs}|]
            \le C\epsilon^{-\theta}\omega\Pr(\mathcal B)
                                           + C\epsilon^N .           \tag{4}
$$
确实在移位长度至多一时，$N(\widehat S-S+A Z',I-AA^*)$ 对标准高斯的密度在标准高斯下二阶范数一致有界。先用行列式因子 $\det(I-AA^*)^{-1/2}\le e^{\operatorname{tr}(AA^*)}$ 控制相对同均值标准高斯的密度，再按普通高斯移位即得。因此 $|F^{\rm obs}|\le Cg(S)$，用 (2) 即可。补集只付所给的概率。特别地 (4) 允许 $\mathcal B$ 看见实际解码中与 $f$ 共用的全部细格噪声。
