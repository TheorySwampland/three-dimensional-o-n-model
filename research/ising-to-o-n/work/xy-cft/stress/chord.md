# 四磁点逐边变长的定号与对边积的统一比较

**原格及条件推导，待复核。** 取三维最近邻自由 XY，零场，$\beta_\chi$。先只用一次平面折叠。下文送格距及讨论不同形状时假设[非零全格距弱极限](../normalization.md) W。不取反演律。用复磁场 $Z=(X+\mathrm iY)/\sqrt2$，令 $G_{ij}=\langle Z_i\bar Z_j\rangle=\ell_{ij}^{-q}$，$\ell_{ij}=|x_i-x_j|$。原格则用 $z=e^{\mathrm i\theta}$、$X=\sqrt2\cos\theta,Y=\sqrt2\sin\theta$ 和实际二点。

对三种配对 $I=ij|kl$ 及另外两种 $J,K$，记
$$
 \begin{aligned}
    A_I &= \langle X_i X_j Y_k Y_l\rangle,\qquad
    S=\langle X_1X_2X_3X_4\rangle=\sum_I A_I,\\
    F_I &= \langle Z_i Z_j\bar Z_k\bar Z_l\rangle=A_J+A_K,\qquad
    W_I=G_{ij}G_{kl}.
 \end{aligned}
$$
两个等式由内部 $O(2)$ 旋转和反射给出。由[正交分量比较和同色正关联](../../os/cluster.md#分量不等式)，
$$
       0\le A_I\le W_I\le S\le W_I+F_I .
                                                               \tag{1}
$$
这也包括格点重合。

## 一条边的比较

在非退化四面体上用六个长度作坐标。保持另外五条边不动，增加 $ij$ 的长度。则
$$
 \boxed{\qquad
       A_I,\ S,\ F_J,\ F_K\ \text{不增},\qquad
       A_J,\ A_K,\ F_I\ \text{不减} .
       \qquad}                                                    \tag{2}
$$
例如在 $F_I$ 中，拉长任意一条同号边而保持其它边长不动时读数增加或相等，拉长异号边时减少或相等。对多个长度同时改变，只要每条单独的比较对所取读数同向，结论仍成立，也可用在平面及直线构形。

证明先在原格实施。设 $x_k,x_l$ 在格点镜面上，$x_i,x_j$ 在同一开侧。把 $x_j$ 换成镜像，写 $\delta$ 表原值减去新值。按[四坐标折叠](../mirror/fixed.md#折叠与三种符号)写正侧自旋为 $U+JV$，$J(a,b)=(-b,a)$，镜侧为 $U-JV$，面上 $V=0$。这里 $U,V$ 仍按长度一的真自旋定义。于是对 $J'=ik|jl$ 有
$$
 \begin{aligned}
     \delta A_I &= 8\,E[V_i^2 V_j^2 U_k^2 U_l^2]\ge0,\\
     \delta S &= 8\,E[V_i^2 V_j^2 U_k^1 U_l^1]\ge0,\\
     \delta A_{J'} &= -8\,E[V_i^2 V_j^1 U_k^1 U_l^2]\le0 .
 \end{aligned}                                                     \tag{3}
$$
上标是坐标。镜面反射使奇数枚 $V$ 的项为零。其余每个单项的期望非负，由有限对称自由盒逐坐标幂展开再耗尽即得。交换 $k,l$ 后得最后一项的另一版本。代入 $F_J=S-A_J$ 等式就得到全部符号。

给定六边的两种实现，将其余三点 $i,k,l$ 固定。$x_j$ 的两个位置到 $k,l$ 的距离不变，故可在同一圆上选取，以这两位置的中垂面反射。$i$ 和离它较近的那个位置在同一侧。将此面转为坐标面后取格点近似，面上两点留在面上并使用实际格反射，(3) 由[分离格值收敛](../../ward/flux/chart.md)传给极限。两张表之间按**边长平方**线性插值时，Gram 矩阵亦线性插值，非退化域内路径始终可用。故逐边导数的定号给同时改变的结论。半正定边界可在两表各边长平方同时加 $\epsilon$，相当于向 Gram 矩阵加同一份正定矩阵，再取极限。

写 $D_e=\ell_e\partial_{\ell_e}$。由 (2)，$S$ 的六个负对数导数非负，且和为 $2q$。因此任意两张互异点表都有
$$
   \Big(\max_e\frac{\ell'_e}{\ell_e}\Big)^{-2q}
     \le \frac{S(\ell')}{S(\ell)}
     \le \Big(\min_e\frac{\ell'_e}{\ell_e}\Big)^{-2q}.
$$
对 $A_I$，若 $\min_{e\in I}\ell'_e/\ell_e\ge\max_{e\notin I}\ell'_e/\ell_e$，则
$$
          A_I(\ell')\le
              \left(\min_{e\in I}\frac{\ell'_e}{\ell_e}\right)^{-2q}
                      A_I(\ell).
$$
把原表先整体放大括号内倍率，再用 (2) 即得。这些比较在保持三组对边积时通常不能直接使用。

## 原格整张表的误差

以下一项**不要求 W**。固定 $0<p<2$。取 $a_s^2=s^{-3}\sum_{|v|_\infty\le s}\langle s^1_0s^1_v\rangle$，$B_N=\max_{1\le s\le N}(s/N)^{p/2}a_s$。任一张实位置表 $\mathbf x$ 按最近格点 $[N\mathbf x]$ 读取，仍用真自旋。设两张表都在固定有界区，所有点距至少 $N^{-\epsilon}$。若按 (2) 的各边方向某个读数 $T$ 从第一表至第二表应不减，则
$$
              T([N\mathbf x'])-T([N\mathbf x])
                             \ge -C N^{-\xi} B_N^4
$$
对某些 $\epsilon,\xi>0$ 成立，允许两表共面甚至共线。这里可同时改变六条边，并且实际格点朝向任意。已有 W 时取 $q<p<2$，由正规变化 $B_N\asymp a_N$。

确实由[原格四点恢复旋转](../coboundary/rotation.md#结论)，可取 $\epsilon_0,\xi_0>0$，使得在点距至少 $N^{-\epsilon_0}$ 时，换全等实现的代价在 $B_N^4$ 单位下至多 $C N^{-\xi_0}$。平移取整带来的误差如下吸收。点距至少 $c N^{-\epsilon}$ 时，[一步差分](../../ward/flux/chart.md#结论)给每步 $C N^{-1+7\epsilon}$，因半径 $d\asymp N^{1-\epsilon}$ 的 $a_d^2$ 至多为 $C(N/d)^3 a_N^2$。先选 $0<\kappa<\min(1,\xi_0)/2$，再选 $\epsilon<\min(\epsilon_0/2,\kappa/32)$。

* 只改变一边时，将两表作上节共镜实现，分别移到同一坐标镜。其余点取相同格点，镜上两点只取镜上格点。将 $j$ 取最近格点并对另一表用其格反射。即便最近格点碰镜，(3) 仍可用等号。故代价至多 $C(N^{-\xi_0}+N^{-1+7\epsilon})$。
* 两表的每条平方边长都加 $\delta=N^{-\kappa}$。以第四点为原点的 Gram 矩阵因此至少为 $(\delta/2)I$。可将各点位移限制在 $C\sqrt\delta$ 内。取 Gram 的正平方根即可，在新旧矩阵各自的正交特征基之间看差矩阵，每个系数是两特征值平方根的差乘两基向量的内积，绝对值平方不超过原差的算子范数。故两端代价至多 $C N^{7\epsilon}(\sqrt\delta+1/N)$ 加全等换位的费用。
* 在新表间沿平方边长的线段走 $O(1/\delta)$ 步，每步六个分量的改变量都小于 $c\delta$，在一步内逐边更换。由于到 Gram 矩阵的变换线性，取 $c$ 足够小确保每个中间矩阵仍正定。每条长度也始终不小于两端的最小值。对每步至多用六次第一项。

合计仍有严格正幂，证得原格比较。

## 对任意反演都有相同的上下常数

写
$$
        u_I=\ell_{ij}\ell_{kl},\qquad m=\min_I u_I,\quad M=\max_I u_I,
        \qquad \alpha=D_2-q>0
$$
其中 $1<q<D_2<3/2$ 见[二荷指数](../pole/exponent.md)及[严格上端](../endpoint/coincidence.md)。在全部互异四点上有
$$
  \boxed{\qquad
       F_I\asymp m^{-q}(u_I/M)^{D_2},\qquad
       1\le m^q S\le 1+C(m/M)^{D_2}.
       \qquad}                                                      \tag{4}
$$
更精确地，$m/M<1/4$，$u_I=m$ 时，
$$
        |A_I-m^{-q}|+|F_J-m^{-q}|+|F_K-m^{-q}|
                    \le 3F_I\lesssim m^{-q}(m/M)^{D_2}.             \tag{5}
$$
所以单位反演 $P$ 在任意极点外有
$$
          c F_I(\mathbf x)\le
             \Big(\prod_i |x_i|^{-q}\Big) F_I(P\mathbf x)
                         \le C F_I(\mathbf x)
$$
（极点取零）。$S$ 也有该式。对 (5) 的三项及 $S$，反演前后之比在去权后为 $1+O((m/M)^{D_2})$。未断言 $F_I$ 最小的那个通道有相同的相对小量，见[其全部边界值](apex.md)。

## 短边和长边可处在四个不同尺度

取最短边为 $12$，顺序记
$$
       r=\ell_{12},\quad s=\ell_{34},\qquad
       l=\ell_{13}\le R=\ell_{14}.
$$
三角不等式给 $\ell_{23}\asymp l,\ \ell_{24}\asymp R$，比例在 $[1/2,2]$。又 $s\le 2R$，故 $M\asymp lR$，$m/M<1/4$ 时最小积必为 $rs$。设 $I=12|34$。先证
$$
             F_I\asymp (lR)^{-q}\left(\frac r l\frac s R\right)^\alpha .
                                                                    \tag{6}
$$

若 $R/l$ 至多为一个固定的大数，则四条异号边均与 $R$ 同阶。上界由[单端及两端裂腿](../pole/history.md#结论)在各个固定几何先送原格极限得到，使用[真二荷正规变化](../pole/harmonic.md#结论)，不小的宽距比用常数。为得逐点下界，保持同号分组，改取
$$
         0,\quad \epsilon r e_2,\quad
           3R e_1,\quad 3R e_1+\epsilon s e_3 .
$$
两条同号边变短，全部异号边加长，故 (2) 使新读数至多为原值。由[两端强点裂](../pole/strong.md#结论)，取一个充分小的**固定** $\epsilon$，新读数至少为 $c R^{-2D_2}(rs)^\alpha$，常数与两条内边之比无关。这一步也覆盖原构形共线、两条内边都在宏观尺度的情形。

若 $R/l$ 足够大，则 $s\asymp R$。上界改用单端裂腿，$r/l$ 不小时用复 Wick。下界改取
$$
                0,\quad \epsilon r e_2,\quad
                    8l e_1,\quad (R+2l)e_1 .
$$
因为 $s\ge R-l$，这次仍是同号边变短、异号边加长。新表由[近对、中间腿与远腿 (1)](../pole/lattice.md#结论)给下界。具体地，在格距趋零前，三处相继长度比都小于该文门槛，除以共同磁单位并用正规变化即可。故新表至少为 $c r^\alpha l^{-D_2}R^{-q}$。可先选 $R/l$ 的分界，再选 $\epsilon$。

若 $m/M<1/4$，其余两组积至少为 $M-m$，这是欧氏 Ptolemy 不等式，也可反演第一点后对其余三点用三角不等式。由 (1)、(6) 即得 (5)，而 $F_J\ge W_I-A_K\ge m^{-q}-(M-m)^{-q}$，$F_K$ 同理。若 $m/M\ge1/4$，对任何一张 $F_I$ 将其两条正腿与两条负腿配为两个偶极 $a,b$，由[双副本乘积下界](../../infrared/charged.md#证明)
$$
             C(a+b) C(a-b)\ge C(a)^2 C(b)^2 .
$$
其中 $C(a+b)=F_I$，$C(a-b)$ 至多 $2m^{-q}$，右边至少 $M^{-2q}$。故此区三项全都与 $m^{-q}$ 可比。结合 (1)、(6) 证明 (4)。

## 留下的一个方向

设 $e,\bar e$ 为对边。对每张 $F_I$，在拉长 $e$、同时把 $\bar e$ 按倒倍率压短的操作中，(2) 给了一增一减。共形还需证明这两项精确抵消，即 $D_e F_I=D_{\bar e}F_I$。从 (4) 获得的是全部构形上统一的乘法常数，未得到该导数等号。
