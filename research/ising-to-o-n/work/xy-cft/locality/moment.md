# 全格有号磁窗的可变阶矩

**条件推导，待复核。** 在[全格平面窗](frequency.md)的假设下，对所有 $p\ge2$，支在直径 $O(L)$ 面片的实线性读数 $U=\sum_x a_x\cdot Z_x$，有
$$
            \|U\|_p\le C p^C \log(2L)\|U\|_2 .                     \tag{1}
$$
$Z$ 可以是单层或相邻两层同向非负固定权的和。这里追踪[单层有号高矩](../screen/khintchine.md)的阶数常数，使用真实无限整层的平稳正转移，并把消矩滤波器的代价压到阶数多项式。特别地，所有 $\|U\|_2\le1$ 的这类窗有
$$
                \Pr\{|U|\ge\log^{C_0}(2L)\}\le C_D L^{-D}
                                                                     \tag{2}
$$
对任意 $D>0$ 成立，取 $p=\log(2L)$ 并增大固定 $C_0$ 即可。由两色正交及[平面谱权 (2)](frequency.md#面内权重)，只需做单层第一色。

## 消矩滤波器

取整数 $n=\lceil 2p\rceil$。在 $\mathbb Z$ 上令 $K_l$ 为 $\{1,\dots,l\}$ 均匀分布与其反射的卷积。记
$$
      J_l=I-(I-K_l)^{*n},\qquad P_l=J_l\otimes J_l,\qquad l\ge1 .
$$
核 $J_l$ 支在 $[-nl,nl]$，总和为一，使 $1$ 到 $2n-1$ 阶矩消失，且
$$
  0\le\widehat J_l(t)\le\min(1,n\widehat K_l(t))
                       \le \min(1,C n/(l|t|)^2),\qquad |t|\le\pi.
$$
这里用了 $0\le\widehat K_l\le1$ 和 $\widehat K_l(0)=1$、$\widehat K_l'(0)=0$。

用二幂 $l$，$d$ 为首次达到 $L$ 的二幂，分解
$$
     a=P_d a+\sum_{1\le l< d}
       \big[(J_l-J_{2l})\otimes J_l+
                   J_{2l}\otimes(J_l-J_{2l})\big]a .
$$
上式中卷积核均作卷积算子。记 $D_l$ 为方括号内两种算子之一，或末端的 $P_d$。记 $\psi_j$ 为尺度 $l$ 正方格上的光滑单位分割，$j\in\mathbb Z^2$。由乘子上界、
[谱权 (1)–(2)](frequency.md#面内权重)及[局部化界](frequency.md#平滑局部化)，有
$$
             B_l\sum_j\|D_l(\psi_j a)\|_2^2
                  \le C n^2\sum_j V(\psi_j a)
                  \le C n^2 V(a).                                  \tag{3}
$$
确实 $B_l/W(t)\le C(1+l|t|)^\alpha$，只需用模较大的一维坐标的衰减，其余乘子有界。此处及下文 $V(a)=\|U\|_2^2$，系数的 $\|\cdot\|_2$ 为计数测度的范数。

## 长条磁量与过去的距离

先看含第一坐标消矩的 $D_l$，以该坐标作时间。把 $j$ 的第二坐标求和记
$$
      a_i=\sum_{j:\,j_1=i} D_l(\psi_j a),\qquad
              U_i=\sum_{x,y}a_i(x,y)s^1_{(x,y,0)} .
$$
支在 $|x-il|\le C_1nl$，每个 $y$ 上关于 $x$ 的前 $2n$ 个矩（从零阶起）消失。由每一点至多 $Cn$ 次重叠，$B_l\sum_i\|a_i\|_2^2\le C n^3 V(a)$。长条上同色二点行和至多 $C B_{C_1nl}\le C n^\alpha B_l$。事实上距该点 $O(nl)$ 内直接用面行和，外部用[严格尺度上界 (1)](../smoothing/scale.md#普通磁化率的任意两尺度严格上界)，沿长轴求和可积，再乘条宽。取绝对系数用同色 Wick，得
$$
                    \|U_i\|_{2p}\le C\sqrt{pn B_l}\,\|a_i\|_2 .
                                                                     \tag{4}
$$

写 $\mathcal F_t$ 为时刻 $t$ 为止的全部过去。对 $s\ge 8C_1nl$ 有
$$
  \|E[U_i\mid\mathcal F_{il-s}]\|_2
         \le C\left(\frac{4C_1nl}{s}\right)^{2n}
                        \sqrt{n B_l}\,\|a_i\|_2 .                    \tag{5}
$$
由[整层分隔](../../ising-ii/plane.md)和正转移 $P$，该条件期望是
$\sum_x P^{s+x-il}v_x$，其中 $v_x$ 在同一张时间层上以 $a_i(x,\cdot)$ 为系数读一行自旋。对谱点 $P=e^{-h}$ 将 $e^{-(s+u)h}$ 在 $u=0$ 展开至 $2n-1$ 次，$|u|\le C_1nl$ 的余项绝对值至多
$$
               (4C_1nl/s)^{2n} e^{-sh/2}.
$$
只需 $v^{2n}/(2n)!\le e^v$ 用于 $v=sh/4$。在零转移谱令全部项为零。多项式部分由逐行矩消失。余项只需乘上 $\sum_x\|P^{s/2}v_x\|_2$。由两条相距 $s$ 的平行直线的二点行和至多 $C X_s/s^2\le C B_s/s$，此和至多
$$
                C\sqrt{nl B_s/s}\,\|a_i\|_2
                      \le C\sqrt{n B_l}\,\|a_i\|_2 .
$$
这里的行和同样用严格尺度比，先对距离 $O(s)$ 的部分用[点值上界](../../infrared/scale.md)，其余用严格的尾部幂。这给出 (5)。

## 求和

令 $D_j^*=E[\cdot\mid\mathcal F_{jl}]-E[\cdot\mid\mathcal F_{(j-1)l}]$。由 (4)、(5) 在 $2$ 与 $2p$ 之间插值，前者指 $2p$ 阶估计，后者指 $2$ 阶估计，$2$ 阶估计的权为 $1/(p-1)$，所以
$$
      \|D_{i-k}^* U_i\|_p
          \le C\sqrt{p n B_l}\,
                (1+|k|/n)^{-2}\,\|a_i\|_2 .
$$
这里 $|k|\le 8 C_1 n+2$ 只用 (4)，$k$ 很负时该项为零，过去极远端的余项由 (5) 及插值趋零。对固定 $k$，这些项随 $i$ 为鞅差，故其和的 $p$ 阶范数至多 $\sqrt{p-1}$ 乘各项 $p$ 阶范数的平方和开根，见[按时间顺序求和](../screen/khintchine.md#按时间顺序求和)。再对 $k$ 求和，由 (3) 得 $\|\sum_i U_i\|_p\le C p^C\sqrt{V(a)}$。

含第二坐标消矩的项交换坐标即可。最粗的 $P_d a$ 支在直径 $O(nd)$ 的片内，用行和及 Wick 如 (4)，再用乘子界 $B_d\|P_d a\|_2^2\le C n^2 V(a)$。对尺度用三角不等式给 (1)。
