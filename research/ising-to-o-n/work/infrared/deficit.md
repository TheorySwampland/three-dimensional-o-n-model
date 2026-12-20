# 单个条件圆周的协方差差

把两端沿同一方向偏转，不必比较两种不同的条件投影。三维柱上若有精确中心异常，则一个条件圆周模型的**横向方差减纵向方差**在指定的有符号向量上的平均值，至少有端间传输量的阶。这个向量是剩余自旋坐标的离散差分。以下判据在原球面模型中平均，不要求每个条件圆周图都满足相同的估计。

## 一条带上的精确公式

有限图上取单位自旋，$T,Y,Z$ 为三条正交轴。$Y,Z$ 无场，$T$ 方向场为 $h=b(L+R)$，其中 $b>0$，$L,R$ 非负且不交。其余坐标场任意。令
$$
 F=L\cdot Y,\quad H=R\cdot Y,\quad
 K_{ij}=\mathbb E Y_iY_j,\quad \gamma=\mathbb E F H,\quad
 m_i=\mathbb E T_i.
$$
取实数 $f_i$，在左源 $L$ 上为零，在右源 $R$ 上为一。记
$$
 c_i=\sum_j J_{ij}(f_i-f_j)Y_j,\quad
 D_{ij}=\mathbb E T_iT_j-K_{ij},\qquad
 d(f)=\sum_{i<j}J_{ij}(f_i-f_j)^2 D_{ij}.
$$
则
$$
 \mathbb E(c\cdot T)^2-\mathbb E(c\cdot Z)^2
                         =d(f)-b^2\gamma .                          \tag{1}
$$
事实上按 $f$ 转动 $T,Y$，取导数 $D_fY_i=f_iT_i$，指数的一阶导数为 $c\cdot T-bH$。因此
$$
 \mathbb E(c\cdot T)^2
  =\sum_{i<j}J_{ij}(f_i-f_j)^2(\mathbb E T_iT_j+K_{ij})
                      +b\,\mathbb E[H(c\cdot T)].
$$
再对 $H$ 分部积分，得
$\mathbb E[H(c\cdot T)]=b\mathbb E H^2-R\cdot m=-b\gamma$，
最后一步由整体转动 $m=Kh$。换 $T$ 为 $Z$ 时没有端场项，即证 (1)。

给定所有点除 $T,Z$ 以外的坐标，写 $\mathcal R$ 表示这份记录。令 $\rho_i=\sqrt{T_i^2+Z_i^2}$。余下是边强 $J_{ij}\rho_i\rho_j$、场 $\rho_i h_i$ 的圆周模型，以下仍按带长度的真实坐标取矩。置
$$
 M_i=\mathbb E[T_i\mid\mathcal R],\qquad
 A_{ij}=\mathbb E[Z_i Z_j\mid\mathcal R]
                 -\operatorname{Cov}(T_i,T_j\mid\mathcal R).
$$
由[圆周矩阵比较](../embedding/magnetic.md#结论)，$A$ 半正定且逐项非负。用 $T+\mathrm i Z$ 的正电荷展开还得
$$
        0\le A_{ij}\le M_i M_j,\qquad
        D_{ij}=\mathbb E(M_i M_j-A_{ij})\ge0 .
$$
原图的[余维二协方差支配](../ising-ii/lorentz.md#任意分量数的协方差支配)给 $D_{ij}\le m_i m_j$。因为 $c$ 已被记录，(1) 等价于
$$
 \boxed{\qquad
       \mathbb E[c^{\mathsf T} A c]
         =b^2\gamma-d(f)+\mathbb E(c\cdot M)^2 .
 \qquad}                                                              \tag{2}
$$
这保留了一个非负余量。半正定只保证左侧非负，尚未给出它的上界。

## 中段的输入

取[中段球面输运](hodge.md#两个不同平面的整体旋转)的图和端场选择，改用
$$
              (L+R)(aX+bT)+WX,\qquad a,b>0,\quad a^2+b^2=1 .
$$
与该页 (6) 相同的论证仍得
$$
       c_0D/\log(2n)\le\gamma\le C_0 D,\qquad
       \sum_{i\in B} m_i\le C n^2\gamma/b_n,\qquad b_n\to\infty ,
                                                                         \tag{3}
$$
这里 $D$ 单独出现时为横截面积除以 $n$。事实上用于端场交比的混合导数仍由 $K$ 控制，$X,Y$ 转动的容量以及固定端面方向后的约去都不变，$m=bK(L+R)$。因而取 $f$ 在中段一条宽度与 $n$ 同阶的带上线性变化，带外为常数，由 (2) 得
$$
 \boxed{\qquad
       \mathbb E[c^{\mathsf T} A c]\ge (b^2-o(1))\gamma,\qquad
       \frac{n^2\mathbb E[c^{\mathsf T} A c]}
                      {\sum_{i\in B}m_i}\ge c_1 b_n.
 \qquad}                                                              \tag{4}
$$
在过渡带内部，$c_i$ 是 $Y$ 在纵向的中心差分乘斜率和耦合。带端只用单侧差分。以上没有用任意有符号方向的纵向方差在外场中逐项下降。

令 $B_f$ 为矩阵 $(J_{ij}(f_i-f_j))_{ij}$，$G$ 为给定全部绝对坐标并给定 $Y$ 无关的其余方向后 $Y$ 的条件二点。为使 $A$ 与 $G$ 的乘积有明确含义，可取先给 $\mathcal R$ 中的全部坐标，但把 $Y$ 换成 $|Y|$。此时 $A$ 仍已知，$G$ 来自 $Y$ 符号上的无场 Ising。于是
$$
       \mathbb E[c^{\mathsf T} A c]
           =\mathbb E\operatorname{Tr}(A B_f G B_f^{\mathsf T}) .
                                                                         \tag{5}
$$
作为对照，
$$
 \mathbb E\operatorname{Tr}\big(\mathbb E[ZZ^{\mathsf T}\mid\mathcal R]
                           B_f G B_f^{\mathsf T}\big)
       =2\sum_{i<j} J_{ij}(f_i-f_j)^2K_{ij}\le C D .
$$
这是 (1) 证明中未受场的转动。用它直接压住 (5) 尚不能排除 (4)。

## 任意固定邻域都不足

设 $W$ 为 (3) 的同一中段场。对 $1\le l=o(b_n^{1/3})$，在 (5) 的逐项和中可删去 $\operatorname{dist}(i,j)\le l$ 的 $A_{ij}$ 项而保持 (4) 的第一式。因为 $A_{ij}\le M_iM_j\le M_i$ 且 $|c_i|\le C/n$，这部分即使逐项取绝对值也至多
$$
            C l^3 n^{-2}\sum_{i\in B}m_i=o(\gamma).
$$
不要求对角附近的条件场有正的下界。余下项仍按带符号的差分来算。
