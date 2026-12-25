# 任意有限分量的二点势极大值估计

**研究推导，待复核。** 取任意有限零场铁磁单位球面图，$N\ge3$，$J_{ij}\ge0$ 有限。令 $G_{ij}=\mathbb E(s_i\cdot s_j)$。以下常数可取与 $N$ 无关。对任意非负列 $a,c,h$，写
$$
 u=Ga,\qquad v=Gc,\qquad H=\operatorname{diag}(h),\qquad y=a^\top Gc .
$$
则
$$
 \boxed{\quad
       (u^\top H v)^2\le C y\, u^\top H G H v .
       \quad}                                                        \tag{1}
$$
从而对 $s,b\ge0$ 有
$$
 \boxed{\quad Gb\le Gs \text{ 在 }\operatorname{supp} b
      \quad\Longrightarrow\quad Gb\le C Gs \text{ 在全图} .\quad}     \tag{2}
$$
确实分连通分量处理，$s=0$ 的分量上 $b=0$。其余分量取 $a$ 为要测的单点、$c=s$、$h_i=b_i/v_i$，则 $GHv=Gb\le v$ 于 $h$ 的支撑，故 (1) 给 (2)。对零场有限图的局部极限，有限支撑的 (1) 直接取限，(2) 可以在极限核上按 $v_i=0$ 时必有 $b_i=0$ 处理。

这是[Ising 和 XY 的极大值估计](../../../embedding/transfer.md#二点势的极大值估计)及[比值分组](../../../large-charge/ratiochain.md)所用的二次界。原来由两端之间总质量为 $y$ 的访问集合、质量为 $u_i v_i$ 的单访和受 $G_{ij}(u_i v_j+u_j v_i)$ 控制的双访推出 (1)。下文在球面上用连续观测及停止替代上述集合。只得到积分不等式，没把观测集认作有连通性的流。

## 锥稳定给出的三阶导数

置
$$
 X_i=\sqrt N\,s_i^1,\quad Y_i=\sqrt N\,s_i^2,\quad
 Z_i=\sqrt N\,(s_i^2+\mathrm i s_i^3)/\sqrt2 .
$$
允许在原图上附加权
$\exp(\sum_i b_i X_i-\sum_i r_i X_i^2/2)$，其中 $b$ 实、$r\ge0$。本节尖括号均指归一后的这张图。写
$$
 L_{ai}=\operatorname{Cov}(X_a,X_i),\qquad
 K_{ai}=\langle Y_aY_i\rangle=\langle Z_a\bar Z_i\rangle .
$$
下标 $a$ 也表示用非负列加权，下同。由[余维二支配](../../../ising-ii/lorentz.md#任意分量数的协方差支配)有 $|L_{ai}|\le K_{ai}$。另有
$$
 \boxed{\displaystyle
 |\partial_{b_j} K_{ai}|^2
 \le 2 K_{ij}\left(K_{ai}K_{aj}
                    -\tfrac12\langle Z_i Z_j\bar Z_a^2\rangle\right)
 \le 2 K_{ij} K_{ai} K_{aj} .}                                      \tag{3}
$$
$i,j$ 可重合，$i$ 也可以是非负列。最后的四腿非负，由给定横平面以外的坐标后逐角展开立即得到。

点列情形的首式也直接见[已有的混合三阶矩估计](../../replica/tilt.md#左右两端分别转动)，该页还给出了更强的带符号版本。此处给出便于[增加荷数](charges.md)的锥证明。取 $p,q$ 为 $Z,\bar Z$ 的系数，令 $\mathcal Z(p,q,b)$ 表示增加这两类源的未归一配分。用[锥稳定多项式逼近](../../../continuity/cone-source.md#两个独立荷源及定向作用)。在两类次数平衡下可将 $p,q$ 换成 $-\mathrm i p,\mathrm i q$，因此实变量形式的逼近在
$$
  \Im p_l>0,\quad -\Im q_l>0,\qquad
       2\Im p_l(-\Im q_l)>|\Im b_l|^2
$$
无零。系数二来自 $Z$ 比 $X$ 多除 $\sqrt2$。给任意 $d>0$ 作二元代换
$$
 p=s\,i+t\,j,\qquad q=a-dt\,j,\qquad
             b\longmapsto b\pm\sqrt{2d}\,t\,j ,
$$
这里 $i,j$ 在列式中是点列或上述权，$\mathrm i$ 才是虚数单位。这使两变量的虚部同时正时落在闭锥上。可先给两个方向都加趋零的内锥方向，再用 Hurwitz。所得二元式为实稳定多项式的局部一致极限，原点值非零。实系数由荷平衡及实的纵向权给出，逼近对复化纵场同样紧一致，见所引证明的逐项界。故
$\partial_s\partial_t\log\mathcal Z\le0$ 于原点。具体地，把 $s$ 取实而 $t$ 在上半平面，关于 $s$ 的对数导数虚部非正，再令 $t$ 沿虚轴趋零即得。展开两次导数，
$$
 0\ge \tfrac12\langle Z_iZ_j\bar Z_a^2\rangle-K_{ai}K_{aj}
               -d K_{ij}\ \pm\sqrt{2d}\,\partial_{b_j}K_{ai}.
$$
对两号和 $d$ 优化即给 (3)。

## 随着读数停止各点的观测

由原来的零场律抽自旋。对每个点用独立标准布朗噪声连续观测 $X_i$，
$$
          dO_j=\sqrt{\lambda_j}\,X_j\,dt+dW_j .
$$
速率开始是 $h_j$，到了下面指定的停止时刻即永久关掉。给定观测的后验恰为上节的带权律，参数为 $b_j=\int\sqrt{\lambda_j}\,dO_j$，$r_j=\int\lambda_j\,dt$。下面所有 $K,L$ 都取当前后验，记 $m_a=\langle X_a\rangle$。对固定有界自旋函数 $F$，
$$
 d\langle F\rangle=\sum_j\sqrt{\lambda_j}
        \operatorname{Cov}(F,X_j)\,dI_j,\qquad
 dI_j=dO_j-\sqrt{\lambda_j}\,m_j\,dt .                             \tag{4}
$$
这里不需要预知停止集。以没有信号的布朗轨道作参考，给定自旋的似然为 $\exp\sum_j(b_jX_j-r_j X_j^2/2)$，在每个有界时间区间上系数有界。也可先读到第一个关停事件，逐段用常速率的似然公式，有限点图只有有限次更改。条件平均后的创新 $I$ 为连续鞅，二次变差矩阵为 $I_{\rm id}\,dt$，对带 $F$ 和不带 $F$ 的积分取商用 Itô 公式得到 (4)。所有后验矩有连续版本。

特别地 $K_{ai}$ 是初值 $u_i$ 的非负鞅，因为未观测轴条件均值为零。$K_{ij}$ 的均值始终为 $G_{ij}$。令
$$
 D_{ai}=K_{ai}-L_{ai}\ge0 .
$$
初值为零，有限变差部分恰是
$$
         \sum_j\lambda_j L_{aj}L_{ij}\,dt ,                          \tag{5}
$$
因为 $D_{ai}$ 是两份条件矩之差再加 $m_a m_i$。同样定义 $D_{ci}$。在点 $i$ 先假定 $h_i u_i v_i>0$，其余点从开始关闭，这只会缩小 (1) 的右端。以下 $h$ 指保留后的列。令 $\tau_i$ 为下面四项中任一项首次成立的时间，
$$
 |K_{ai}-u_i|\ge u_i/4,\quad D_{ai}\ge u_i/4,\qquad
 |K_{ci}-v_i|\ge v_i/4,\quad D_{ci}\ge v_i/4 .
$$
取 $\lambda_i=h_i\mathbf1_{t<\tau_i}$。关停前必有 $L_{ai}\ge u_i/2$、$L_{ci}\ge v_i/2$。正是为了同时控制这两个量，才允许单独关停各个点。

由 (3) 和 (4)，在停下之前估计 $K_{ai}$ 的二次变差。当第 $j$ 个噪声还在使用时也有 $K_{aj}\le 5u_j/4$，故
$$
 \mathbb E|K_{ai}(t\wedge\tau_i)-u_i|^2
 \le \tfrac{25}8 u_i\sum_j h_j u_j\int_0^t\mathbb E K_{ij}(s)\,ds
 =\tfrac{25}8 t u_i(GHu)_i.
$$
(5) 同理给出
$$
 0\le\mathbb E D_{ai}(t\wedge\tau_i)
       \le\tfrac54 t(GHu)_i .
$$
此处未假定 (5) 的各项非负，只用了 $|L|\le K$。对 $c$ 同作估计。在 $\tau_i\le t$ 上有一项达到门槛，所以
$$
 \Pr(\tau_i\le t)
       \le 55 t\left(\frac{(GHu)_i}{u_i}+\frac{(GHv)_i}{v_i}\right).  \tag{6}
$$
由 (5) 取两端 $a,c$，再用 $0\le D_{ac}\le2K_{ac}$，
$$
 \begin{aligned}
  2y&\ge\mathbb E D_{ac}(t)
   \ge\tfrac14\sum_i h_i u_i v_i\int_0^t\Pr(\tau_i>s)\,ds\\
   &\ge\tfrac14\big(t u^\top H v-55t^2 u^\top H G H v\big).
 \end{aligned}                                                      \tag{7}
$$
优化 $t$ 给 (1)，可取 $C=1760$。当分母为零时由对角项可见分子为零。整个证明没有对不同观测集的后验协方差作单调性假设。

## 更局部的形式

用 (6) 在每个点各自的半存活时间前积分，再让 (7) 第一行中的 $t$ 增至无穷，得
$$
 \boxed{\quad
   \sum_{i:h_i u_i v_i>0}
       \frac{h_i u_i v_i}{(GHu)_i/u_i+(GHv)_i/v_i}
      \le 1760\, y .\quad}                                          \tag{8}
$$
放回先前舍弃的 $h$ 只会使分母增加。对 (8) 用 Cauchy 也可得 (1) 的常数倍。按 $u_i/v_i$ 二进分组再用 (1)，可恢复[根号对数](bubble.md#二点势估计)，而不需观察所有点时的全局小精度假设。另一方面该文 (3) 有对线性预测余项的三次精度界，(1) 没有提供这一项。

若从 $G$ 变到支撑面上受限的 $G_{SS}$，(1) 仍然可用，因为 $h$ 的支撑任意。但要[证明超线性增长](../ising/growth.md)，需从被迫跨面推出线性预测量的**下界**。(7) 控制了前期的预测增长，允许在关停以后出现尚未计入的跨面信息。该区别也在[多点反例](obstruction.md)中表现为逐步费用与总费用的区别。
