# 把路径上的探针移到外邻点

**研究推导，待复核。** [横向开路与余图 FK 的接合](../arm/attach.md)要求余图在一条沿线点列上仍有磁响应。下面不用线点在余图内的任何下界。把一枚探针推到路径的外邻点，可以保留**未抽路前**的整份响应下界。代价变为被抽到的大簇上的入口权上尾。该上尾只须在有大窗质量的簇上控制，可用任意严格大于一阶的矩。

## 首次进入的核

取有限铁磁 XY 图，非负纵场 $h$。用 $G,K_h$ 表示零场核和带场横向核，均按单位圆上的单分量归一。按[实颜色开路](../arm/vacuum.md#记号与抽路)的约定用 $p$ 乘小各点的振幅，$G_p,K_{p,h}$ 的读数、边及外场都含相应的振幅。允许 $p$ 在 $S$ 上任取 $[0,1]$ 中的数，在 $S^c$ 上为一。令 $\ell\ge0$ 支于 $S$，定义
$$
       \lambda_{jx}=J_{jx}G(x,\ell)\quad(j\notin S,\ x\in S),\qquad
       \lambda_j=\sum_{x\in S}\lambda_{jx},\quad
                    \lambda|_S=0 .
$$
则对任何 $f\ge0$ 支于 $S^c$，
$$
         \boxed{\qquad K_h(f,\ell)\le K_{p,h}(f,\lambda).\qquad}     \tag{1}
$$
左边使用**原图**。用 $G_\infty$ 代替 $\lambda$ 中的 $G$ 也可以。后者要求原图能增边到全格。

证明时从 $f$ 向 $\ell$ 逐步抽路。在第一次进入 $S$ 的一步 $j\to x$ 剪开，留下的两段各加一枚端标，系数 $J_{jx}$。先取 $f$ 至 $j$ 的段，限制它完全不进 $S$，再抽的 $x$ 至 $\ell$ 的段在其余图上总质量至多 $G(x,\ell)$。首段在振幅 $p$ 的图中质量只会增大。确实，此段的所有显式步因子不变，设它产生进一步削弱 $q$，则
$$
        Z_{pq}(h)/Z_p(h)\ge Z_q(h)/Z_1(h)
$$
由 Ginibre 沿边及非负场比较，见[逐路径改权](../channel/potential.md#用另一路作测试)。放开首段限制，求和即得 (1)。不同的入口可以分别改用自己的 $p$，特别地也可直接在删去 $S$ 的图上读右边。

## 体窗裁剪后允许任意非负入口

以下采用[单路方差损失](../arm/path.md)的三维临界自由态和非零全格距前提，$a_s^2=G_\infty(0,se_1)$。取边长 $s$ 的完整体窗 $Q$，$f_0$ 为其均匀概率。假设
$$
   (G_\infty-G_p)(f_0,f_0)\le\epsilon a_s^2,\quad
   \max_{i\in Q}m_{p,h}(i)\le\epsilon a_s,\qquad f_0(S)\le\epsilon.  \tag{2}
$$
$G_\infty$ 是全格自由态零场单分量核，$m_{p,h}$ 含振幅。原图取其有限自由子图，允许逐边削弱。设
$$
 Q'=\{i\in Q\setminus S:
            (G_\infty-G_p)(i,f_0)\le\sqrt\epsilon\, a_s^2\},
                 \qquad f=f_0|_{Q'}/f_0(Q').
$$
在振幅 $p$、纵场 $h$ 的余图上抽横向 FK 簇，记 $r'_i=p_i|\sin\theta_i|$，每个簇 $C$ 有质量
$$
                 F_C=\sum_{i\in C}f_i r'_i,\qquad
                 W_C=\sum_{i\in C}\lambda_i r'_i .
$$
对**任意**非负 $\lambda$，令 $Z=K_{p,h}(f,\lambda)>0$，定义抽样
$$
           \mathbb E_* H=Z^{-1}\mathbb E\sum_C F_C W_C H(C).
$$
有一致 $c>0$，当 $\epsilon$ 充分小、$s$ 充分大时
$$
                         \Pr_*(F_C\ge c a_s)\ge c .                 \tag{3}
$$
这里没有要求 $Z\gtrsim a_s^2$ 或 $\|\lambda\|_1$ 有界。

事实上 $f_0(Q\setminus Q')\le\epsilon+\sqrt\epsilon$。$f$ 的零场行和与四次迹有[每个小窗上的界](../arm/power.md#每个小窗上的输入)。全格上 $-\kappa_4(X_f)\ge c_0 a_s^4$，因为 $f_0$ 的相同结论在裁去小比例体积时保留。具体地，$|f-f_0|\le3f_0$ 且 $\|f-f_0\|_1\le C\sqrt\epsilon$，有 $G_\infty(|f-f_0|,f_0)\le C\sqrt\epsilon\,a_s^2$。逐腿替换并用零场 Wick 上界，四次矩及四阶亏损的变化至多 $C\sqrt\epsilon\,a_s^4$。又在 $Q'$ 上
$$
  G_\infty(i,f)\ge c_1 a_s^2,\qquad
              (G_\infty-G_p)(i,f)\le2\sqrt\epsilon\,a_s^2 .
$$
因此[余图折扣证明的 (3)](../arm/attach.md#不取窗内最坏点)在这个 $f$ 上给所有 $i\in Q'$ 的统一正下界。该式只用全格同窗四阶亏损、窗内二点下界、零场行和及当前的误差项。现在按 $f_i K_{p,h}(i,\lambda)$ 求和，直接得到该文 (4) 的末项，不需要对 $\lambda$ 作 Hölder。使用[双层折扣](../arm/fold.md#折叠不等式)和[单窗根簇定理](../arm/cluster.md#单窗与任意远端)，即有 (3)。

若 $\ell$ 是[确定线探针](../channel/line.md#图和线)，且 $K_h(f_0,\ell)\ge b a_s^2$，则 $K_h(f,\ell)\ge b a_s^2/2$，只须让 $\epsilon$ 进一步依赖 $b$。确实，$K_h\le G_\infty$，且
$$
 \sum_i f_0(i)G_\infty(i,\ell)^{3/2}\le C a_s^3
$$
由 Jensen 及 $2\Delta<2$。所以被删项总量是 $O(\epsilon^{1/6}a_s^2)$。这时 (1) 给 $Z\ge b a_s^2/2$。

## 接到原路只剩一个截断

现在 $S$ 是一条已经抽出的横向路所访问的顶点集，$p$ 是其余振幅，采用[路径条件下的补开](../arm/attach.md#路径给定后的补开)。取有界度数、每条用作入口的 $J_{jx}$ 在固定正区间内，$h$ 一致有界。以下条件于整条路径和 $p$，$S,p$ 可在取窗、取线及指定入口以前使用。令 $A$ 是包含该路的原横向 FK 簇，$r_i$ 为原绝对值。取 (1) 的入口权，或者任意来自 $j\notin S$ 与 $x\in S$ 邻接对的非负权 $\lambda_{jx}$，$\lambda_j=\sum_x\lambda_{jx}$。取 (2)、(3) 的记号。则有常数 $c_2,c_3>0$，使对每个 $M\ge1$，
$$
 \boxed{\begin{split}
  &\Pr_*\{F_C\ge c a_s,\ W_C>M Z/a_s\}\le c_2\\
  &\hspace{12mm}\Longrightarrow\
   \Pr\left\{\sum_{i\in A} f_0(i)r_i
                          \ge c a_s/2\right\}\ge c_3 M^{-2}.
 \end{split}}                                                        \tag{4}
$$
特别，只要某个 $q>1$ 有
$$
    \mathbb E\max_{C:F_C\ge c a_s} W_C^q
                 \le C_q (Z/a_s)^q ,                                \tag{5}
$$
就可取固定的 $M$，空集的最大值为零。

证明时令 $C_j$ 为余图中含 $j$ 的簇。先说明
$$
 \mathbb E\sum_{j,x}\lambda_{jx}r'_j F_{C_j}
          \mathbf1_{\{F_{C_j}\ge c a_s,\ j\in A\}}
                         \ge c_4 Z .                                \tag{6}
$$
去掉 $j\in A$ 条件后由 (3) 至少为 $c Z$。对单个 $j,x$，$r'_j F_{C_j}\mathbf1_{\{F_{C_j}\ge c a_s\}}$ 在余图横振幅及开边下递增。若 $p_x\ge1/2$，余图 $jx$ 开边的概率有统一正下界。确实两点的第一色场与相邻作用有界，先限制两点绝对正弦大于 $1/2$ 再用单边开率下界即可。由[横振幅与开边的正关联](../arm/cluster.md#单窗与任意远端)，追加这条开边限制只损失常数。此时 $j\in A$。

若 $p_x<1/2$，则 $r_x^2=1-p_x^2+(r'_x)^2$，故 $r_x-r'_x$ 有统一正下界。余图的补开概率是 $1-\exp(-J_{jx}r'_j r'_x)$，原图还有一枚概率 $1-\exp[-J_{jx}r'_j(r_x-r'_x)]$ 的独立机会。这里 $r'_j=r_j$，可将同一指数等待分成这两次，已有正电流的边始终保留。用正关联再限制 $r'_j\ge1/2$，只付固定常数，额外接上概率也有正下界。两种情形都给 (6)。

对 (6) 左边删去 $W_{C_j}>MZ/a_s$ 的项，至多损失 $c_2Z$。取 $c_2=c_4/2$。剩下的和至多是
$$
      \frac{MZ}{a_s}\sum_{C:F_C\ge c a_s}F_C
                \le \frac{MZ}{c a_s^2}V,\qquad V=\sum_C F_C^2 ,
$$
且要求 (4) 中的事件发生，因为余图开边在原图仍保留，$f_0(Q')\ge1/2$。由簇号展开及逐路上界 $\mathbb E V^2\le C a_s^4$。用 Cauchy 得 (4)。同理 $V/a_s^2$ 具有任意固定阶矩。若 (5) 成立，对 $L=(a_s/Z)\max_{F_C\ge c a_s}W_C$ 有
$$
 \Pr_*\{F_C\ge c a_s,\ W_C>M Z/a_s\}
    \le c^{-1}\mathbb E[(V/a_s^2)L\mathbf1_{L>M}],
$$
右端用任一 $1<q'<q$ 及 Hölder 一致趋零。

在 $f_0(S)>\epsilon$ 时，原簇已含 $Q$ 中固定比例的点。给定路径和 $p$ 后，每处 $r_i$ 的期望有统一正下界，因 $p_i<1/2$ 时用 $r_i^2\ge1-p_i^2$，否则用余图有限能量。因此原簇以固定正概率有固定正量的 $f_0$ 质量。这一分支不需要入口权。

(1) 允许入口权总质量很大。(4) 要求它在带大窗质量的簇上不比自身的磁响应单位大得太多。仅用未削弱图的六阶矩，需要另行控制入口权在各尺度的堆积。实际贯穿中的 (4) 前提尚未证明。
