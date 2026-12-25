# 三个活动分量与旁色重数后的终时比较

**有限图推导，待复核。** 针对[确定剂量的终时条件 (2)](../slow/leaner.md#只用一次末端比较)。固定有限整数 $N\ge5$。给定部分资料后可以严格证明一份后验协方差非负。下文给出所余的**一个**旁色预测乘积，含两种不同的旁色资料，并保留全部常数。尚未证明所需的预测抵消。

## 两个活动块

取任意有限零场单位球面铁磁图，实坐标不乘 $\sqrt2$。固定两块 $U,W$，各有 $d,e\in\{1,2\}$ 个分量，其余 $m=N-d-e\ge2$ 个为旁色。对每个 $N\ge5$ 都能取 $d=1,e=2$。记
$$
          a_i=|U_i|^2,\qquad b_i=|W_i|^2,\qquad r_i=1-a_i-b_i .
$$
在 $U,W$ 中各取一根实轴 $X,Y$，$f\ge0$ 为同一磁窗。用
$$
     A=\cosh(u X_f),\qquad B=\cosh(vY_f),\qquad
     d\nu(P=p,Q=q,s)=\frac{A^p B^{1-q}}{Z}\,d\mu(s)
$$
的[两个开关](../cascade/switch.md#两个相反方向的开关)，$u,v\ge0$，$p,q\in\{0,1\}$，$Z=\mu((1+A)(1+B))$。报告 $V$ 的似然为任意非负单点乘积 $\prod_i l_i(a_i)$，给定自旋不读开关。特别包括给定激活集合上的
$$
       V_i=\sqrt{\tau/Y_*}\,(a_i-d/N)+\xi_i ,
           \qquad \xi_i\sim\mathcal N(0,1)
$$
各自独立，$Y_*$ 为确定标度，可用 $u=\sqrt{d/N}$ 和 $v=\sqrt{1-d/N}$。这里第二个磁开关只用了 $W$ 的一根轴，强度允许按整个补块规定。因开关与报告的联合只读 $a,X,Y$，这与把 $Y$ 放在整个补块所得的未给定旁色试验完全相同。

把给定振幅以后 $l$ 分量的零场角配分写为 $Z_l(s)$，$s$ 是逐点平方振幅。按实色正边重数展开
$$
              Z_m(r)=\sum_{j\in\mathbb N^{\mathcal V}} c_j\prod_i r_i^{j_i},
                          \qquad c_j\ge0 ,
$$
$j_i$ 是旁色边重数在该点的半度。每点每色的奇次项消失，余下球面积分非负，故可将 $j$ 作为旁色资料 $H$ 抽样。在 $\nu$ 下分布也是先抽 $(a,b)$ 再按这些权归一抽取，并不先确定实际旁色方向。

给定 $H=j,V$，两个开关的后验协方差满足
$$
                \boxed{\qquad
                    \operatorname{Cov}_\nu(P,Q\mid H,V)\ge0 .
                       \qquad}                                      \tag{1}
$$
确实未开场时 $(a,b)$ 的密度正比于
$$
    Z_d(a)Z_e(b)
       \prod_i a_i^{d/2-1}b_i^{e/2-1}
                 (1-a_i-b_i)_+^{m/2-1+j_i} l_i(a_i).
$$
零次幂在三角形外仍取零。在变量 $(a,-b)$ 上，区域由 $a_i\le1+(-b_i)$ 给出，取交、并封闭。因指数非负，最后这份幂权关于 $a_i,-b_i$ 对数混合偏导非负。两个角配分分别有[格条件](../../os/vector/cluster.md#振幅单调差与正链权)。固定开关时只把两个配分分别变为带非负同轴场的版本。开场除以不开场的比在本块振幅上递增，故加上 $P,Q$ 仍满足格条件，见[开关的验证](../cascade/switch.md#两个相反方向的开关)。这就给出 (1)。

## 也可只读一份连续的格点表

令 $\mathcal J$ 为原图的对称边强矩阵，对角为零。取任意对角阵 $\Lambda$ 使 $C=\Lambda+\mathcal J$ 正定。先用 $m$ 根独立的中心实高斯列 $G$，每一列协方差为 $C$，记第 $i$ 行的平方长度为 $h_i$。令
$$
          F_m(t)=\sum_{k\ge0}\frac{(t/4)^k}{k!(m/2)_k}.
$$
则
$$
            Z_m(r)=e^{-\frac12\sum_i\Lambda_{ii}r_i}
                               \mathbb E\prod_i F_m(h_i r_i).
$$
这是在每个点以球面方向积分 $\exp(G_i\cdot s_i^{\rm 旁})$ 后，再按高斯积分恢复边作用。从而还可用 $H=(h_i)$ 乘这些因子后作为旁色资料，仅给每个点的行平方长度。给定 $H,V$ 时仍有 (1)，因为每处的 $r^{m/2-1}e^{-\Lambda_{ii}r/2}F_m(h_i r)$ 在 $r>0$ 对数凹。这里 $F_m$ 为亏格零的全负实根乘积极限，也可由[单点的 Laguerre 逼近](../../continuity/cone-source.md#单点逼近)直接对每个因子取对数凹性。

## 准确的差额

任一版本均有
$$
 \begin{aligned}
    \mathbb E_\nu\operatorname{Cov}_\nu(P,Q\mid V)
      &=\mathbb E_\nu\operatorname{Cov}_\nu(P,Q\mid H,V)\\
      &\quad+
          \mathbb E_\nu\operatorname{Cov}_\nu(
                  \mathbb E_\nu[P\mid H,V],
                  \mathbb E_\nu[Q\mid H,V]\mid V).
 \end{aligned}                                                       \tag{2}
$$
第一项由 (1) 非负。因而若在[确定剂量](../slow/leaner.md#只用一次末端比较)下，第二项的负部在取期望后至多为 $o_n(\tau n^{-1/2})+C D$，便得到所需的终时条件。这里不能在 (2) 中直接删去第二项。比如在未报告且强度 $u=v$、$d=e$ 的对称情形，给定 $H$ 后两开关的条件均值之和等于一，故第二项恰是**负的条件预测方差**。
