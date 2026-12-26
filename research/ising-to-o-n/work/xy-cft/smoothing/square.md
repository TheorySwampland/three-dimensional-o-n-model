# 给定整面后，条件协方差的平方和

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。以下不设标度极限存在或柱曲率有界。$X_0$ 是第一坐标等于零的全部真角，$\vartheta$ 为关于此面的反射。把每枚正侧自旋写作二维实列向量，定义
$$
 \begin{aligned}
 m_i&=E[s_i\mid X_0],\
 C_{ij}&=\operatorname{Cov}(s_i,s_j\mid X_0),\
 G_{ij}&=E[s_i\cdot s_j],\
 H_{ij}&=G_{i,\vartheta j}.
 \end{aligned}
$$
设 $\epsilon$ 为[普通二点的严格幂增益](../../large-charge/magneticpower.md)。有
$$
 \boxed{\qquad
   \sum_{j:\, j_1=n} E\|C_{ij}-G_{ij}I_2/2\|_{\rm HS}^2
                       \le C n^{-2\epsilon}\quad(i_1=n\ge1).
       \qquad}                                                       \tag{1}
$$
特别在 $n=1$，即使紧贴给定真面，也有整张平面上的 $\sum_j E\|C_{ij}\|_{\rm HS}^2<\infty$。按[标记路](../../continuity/noisy-path.md)直接取绝对值只给逐点 $O(G_{ij})$。

## 正权估计

对任意有限组正侧点（高度可以不同），定义
$$
 D_{ij}=E\|C_{ij}-(G_{ij}-H_{ij})I_2/2\|_{\rm HS}^2,\quad
 L_{ij}=E[m_i^{\mathsf T} C_{ij}m_j],\quad
 V_{ij}=\operatorname{Cov}(|m_i|^2,|m_j|^2).
$$
对任意 $w_i\ge0$，
$$
 \boxed{\quad
    \sum_{ij}w_iw_j(D_{ij}+2L_{ij}+V_{ij})
      \le \sum_{ij}w_iw_jG_{ij}H_{ij}.
       \quad}                                                        \tag{2}
$$
左边三项可以独立保留。$D$ 逐项非负，$L,V$ 为半正定矩阵。未用到 $L,V$ 的非对角元同号。

事实上由[整层分隔](../../ising-ii/plane.md)，给定 $X_0$ 后镜侧是独立同分布副本。以 $U_i=s_i\cdot s_{\vartheta i}$ 记一对相乘，便有
$$
 \begin{aligned}
 E[m_i m_j^{\mathsf T}]&= H_{ij}I_2/2,\
 E C_{ij}&=(G_{ij}-H_{ij}) I_2/2,\
 \operatorname{Cov}(U_i,U_j)
   &= E\|C_{ij}\|_{\rm HS}^2+2L_{ij}+V_{ij}.
 \end{aligned}
$$
最后一式直接展开条件二阶矩块 $C_{ij}+m_i m_j^{\mathsf T}$ 的平方范数。另一方面，把 $U_i$ 写成 $z_i\bar z_{\vartheta i}$ 的实部，用[带标签复 Wick 界](../../loop/overlap.md#极点以内)得
$$
      \operatorname{Cov}(U_i,U_j)\le
                         (G_{ij}^2+H_{ij}^2)/2 .
$$
两种取向各含同点镜配 $H_{ii}H_{jj}$，扣除均值后各剩一种配对。再扣除 $\|E C_{ij}\|_{\rm HS}^2$，恰余 $G_{ij}H_{ij}$。于是 (2) 成立，且右边与左边的差恰为两种取向的 Wick 亏损平均再按 $w_iw_j$ 求和。

## 整张平面

在高度 $n$ 的平面，以 $w$ 为切向大方框指示。保留 $D$，除以面积再让方框增大，由平移不变及 Fatou，
$$
    \sum_{j:\,j_1=n}D_{ij}\le
        \sum_{v\in\mathbb Z^2}G(0,v)G(2n,v)\le C n^{-2\epsilon}.
$$
末步按 $|v|\le n$ 及其外二进壳，用 $G(x)\le C(1+|x|)^{-1-\epsilon}$。把 $D$ 中比较的矩阵换成 $G_{ij} I_2/2$ 只增加 $H_{ij}^2/2$，其和也至多 $C n^{-2\epsilon}$，得 (1)。同理 (2) 在这张层上给出
$$
             \|L\|_{\ell^2\to\ell^2}+\|V\|_{\ell^2\to\ell^2}
                              \le C n^{-2\epsilon}.                 \tag{3}
$$
先对非负权用行和，再将任意实权分成正负部，用半正定性。

另有不同高度 $n,m\ge1$ 的版本，
$$
    \sum_{j:\,j_1=m}D_{ij}\le C (nm)^{-\epsilon}
                              \qquad(i_1=n).
$$
在 (2) 中对高度 $n,m$ 取相同的大方框，分别加权 $n^\epsilon,m^\epsilon$。同行右侧已受控，异行的未加权行和至多 $C(n+m)^{-2\epsilon}$，因 $G(n-m,v)\le C(1+|v|)^{-1-\epsilon}$。舍去 $D$ 的同行项即得。

## 缩小给定资料

若 $Y$ 是 $X_0$ 的任意读数，允许私有随机化，记 $C^Y_{ij}=\operatorname{Cov}(s_i,s_j\mid Y)$。则
$$
  \sum_{ij} w_i w_j E\|C^Y_{ij}-G_{ij}I_2/2\|_{\rm HS}^2
    \le C\left[ \sum_{ij}w_iw_j(G_{ij}H_{ij}+H_{ij}^2)
                             +\left(\sum_i w_i H_{ii}\right)^2\right].
                                                                         \tag{4}
$$
确实 $C^Y=E[C\mid Y]+\operatorname{Cov}(m\mid Y)$。第一项用条件 Jensen 和 (2)，第二项左右乘 $\operatorname{diag}(\sqrt w)\otimes I_2$ 后是半正定矩阵，平方范数至多为迹平方。期望由 $E(\sum_i w_i |m_i|^2)^2$ 控制。利用 (2) 中的 $V$ 即得 (4)。最后一项与给出资料的方式无关，在只保留 $X_0$ 模去一个共同反号时不能直接删去。

## 斜线切口

固定 $n=1$，$i=(1,k,\lfloor\tau k+u\rfloor)$，$j=(1,l,\lfloor\tau l+u\rfloor)$，$\tau$ 在 $[-1,1]$ 均匀，$u$ 任意。则
$$
  E_\tau \sum_{k\le0<l} E\|C_{ij}\|_{\rm HS}^2<\infty .
$$
事实上 $l-k=r>0$ 时有 $r$ 对，最后一个坐标的差落入任意指定整数的概率至多 $1/r$。故总和受 (1) 及 $\sum_{v\in\mathbb Z^2}G(0,v)^2<\infty$ 控制。对不同且不相邻的零层点，零层条件对数密度的角混合二阶导数为 $2\beta^2(s'_{0,i})^{\mathsf T} C_{ij}s'_{0,j}$，见[单侧角微分](slit.md#一步条件波动)，取两侧即得。这里 $s'_{0,i}$ 表示 $i$ 在零层的投影处角导数。因而随机斜线两半之间，这个混合导数块的平方范数也有有限均值。该估计在真实样本上成立，尚未控制将两半独立重抽后所得的密度比。
