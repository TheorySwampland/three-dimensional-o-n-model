# 开半圆外角的中性差与匹配熵

先取任意有限铁磁 XY 图，内部点按 Haar 测度积分，外部点 $b$ 的方向为 $e_b$。以 $+$ 表示把同一批外点全固定到同一方向。写 $m_x^+$ 为对齐时的单点磁化，$G_{xy},g_{xy}$ 分别为对齐、实际外角下的点积期望。

## 用路径终点的投影

设存在单位向量 $e$ 及 $0<q\le1$ 使 $e\cdot e_b\ge q$ 对所有外点成立。对任意两个内点，
$$
    \boxed{\qquad 0\le G_{xy}-g_{xy}
                       \le 2q^{-1/2}m_x^+m_y^+ .\qquad}               \tag{1}
$$
尤其只有两端角 $a,b$ 且角距 $\phi<\pi$ 时可取 $q=\cos(\phi/2)$。这个估计在角距趋于 $\pi$ 时的损失可积。

用[两种外角的径向路径](../../lee/phase/exterior.md#同一条前缀的两种权)，$W_0^x,W_1^x$ 分别为对齐和实际外角下从 $x$ 到首次抵达外点的正路径测度。每一步的径向因子、内部边及停止规则相同，差别只是配分比。若 $b(\gamma)$ 是到达的外点，则
$$
   \int dW_0^x=m_x^+,\qquad
   \int e_{b(\gamma)}\,dW_1^x(\gamma)=\langle s_x\rangle .
$$
第二式就是第一式所用的单点径向分部积分逐分量迭代。具体地，在削弱向量 $p$ 下把 $p_i$ 再乘 $r$ 得 $p^r$，于内点 $i$ 有
$$
 \partial_r[r Z(p^r)\langle s_i\rangle_{p^r}]
  =r Z(p^r)\sum_j p_i p_j J_{ij}\langle s_j\rangle_{p^r}.
$$
到外点时右端的向量取其固定值，无穷步余项按同一阶乘上界消失。于是
$$
 q\int dW_1^x\le e\cdot\langle s_x\rangle\le m_x^+
$$
由[任意外角的一阶比较](../../continuity/order.md#正边界的极端性与四单位电荷)。再把[中性差的平方根权界](../../lee/phase/exterior.md#全对齐的路径律)写作
$$
   G_{xy}-g_{xy}\le
       2m_y^+\int \sqrt{dW_0^x\,dW_1^x}
       \le 2m_y^+\left(\int dW_0^x \int dW_1^x\right)^{1/2}
$$
即得 (1)。允许同一内点接多条外场边。外点均可保留为标签，不需要把多条边的方向作合并。

## 角度不同的端场

在三维 $\beta_\chi$ 的自由态假设有非零全格距极限，使用[局部参考协方差](local.md)中的图、点表 $D$、距离 $4r$、维数 $d$、远端记录 $V$ 及记号。将图中原有的非负纵场换成上述开半圆中的外角，要求 $D$ 到外角支撑仍至少 $4r$。$V$ 在这个外角模型中真实抽取，所给的 $V$ 无角度限制。写
$$
    H=1+\frac{|D|}{r^d}(\Xi(r)+\Lambda_d(r)),\quad
    Y=\sqrt\lambda s_D+N,\quad
    Q_\lambda=\mathcal N(0,I+\lambda A)
$$
其中 $A$ 是用原图的局部自由核构造的两色相同矩阵，与各角无关。则对 $0\le\lambda\le t_0/Z_d(r)$ 有
$$
 \boxed{\quad
    \mathbb E D(\mathcal L(Y\mid V)\Vert Q_\lambda)
          + I_J(Y,V)\le C_{t_0}q^{-1/2}H .
 \quad}                                                              \tag{2}
$$
首项等于 $I(Y:V)+D(\mathcal L(Y)\Vert Q_\lambda)$。

事实上，[局部重叠](local.md#局部重叠)的上界对每张角表仍成立，因在两副本之间加竖边后直接用[全对齐比较](../../lee/phase/rayleigh.md#任意偏移的比较)。相同地，由 $G_{ij}\ge g_{ij}$，$M=\mathbb E s_Ds_D^{\mathsf T}$ 的三次加权迹 $\operatorname{Tr}A^3 M$ 仍有原来的上界。唯一需改的是 $M$ 的一次加权迹下界。各 $m_i^+$ 至多为 $C a_r\sqrt{\Xi(r)}$，$A=G_*\otimes I_2$ 且 $G_*$ 非负，行和至多 $C Z_d(r)$。用 (1) 及[对齐情形的下界](local.md#参考的构造)，
$$
 \begin{aligned}
 \operatorname{Tr}(A^2-A M)
 &\le 2q^{-1/2}\sum_{i,j\in D}G_*(i,j)m_i^+m_j^+\\
 &\le C q^{-1/2}Z_d(r)^2\frac{|D|}{r^d}\Xi(r).
 \end{aligned}
$$
这里先还原 $V$ 的真实律，才对未给定记录的外角模型应用 (1)。把此式乘以 $\lambda^2$，代入[后验双抽样 (2)](posterior.md#一般报告)即得匹配熵估计。再在三倍精度用[旋转估计](../pressure/rotation.md)且 $\lambda\|A\|\le C_{t_0}$，得到 (2)。

特别地，标准柱的两端角 $a,b$ 独立取均匀角后再依照它们抽取柱内自旋，则
$$
       I((a,b,V):Y)+I_J(Y,a,b,V)\le C_{t_0} H .
$$
此处仅用 $\int_0^\pi\cos(\phi/2)^{-1/2}\,d\phi<\infty$。若先验还要按柱内配分函数归一，角距分布相对均匀角只会向零倾斜，因为[两端角配分](../../lee/phase/angle.md#相对转角的零点)随角距不增。此种先验也有同一结论。
