# 磁极点只剩一个带场标量时的径向系数

**研究推导，待复核。** 给出任意固定有限 $N\ge3$ 的共同必要条件。只要 W 且有可积二荷纪录，就能在铁磁强度完全相同的两根空轴和一根带场实轴上，同时实现以下高斯与二次关系。可积纪录、临界点与极限次序完全沿用[正秩一增边](polemode.md)。本页还没有排除这种有限图序列。

## 只在一个方向上留有单点项

取 $1\le k<N$，$\lambda=k/N$。存在一列有限图，点上有 $X_i\in\mathbb R^k$，某些点 $i\in D$ 另有 $u_i\in\mathbb R$，其它点取 $u_i=0$。先验为各点固定半径 $r_i\le1$ 的均匀球面，$D$ 上用 $k+1$ 分量，其余用 $k$ 分量。作用为
$$
   \sum_{i<j}J_{ij}(X_i\cdot X_j+u_i u_j)
                   +\sum_{i\in D}(\alpha_i u_i-\xi_i u_i^2/2).
$$
$J$ 正是周期最近邻强度加[一份正秩一增边](polemode.md#固定增边参数)，$\xi_i\ge0$，$\alpha_i$ 为实数。可取非负权 $F_i,H_i$，$\sum_i (F_i^2+H_i^2)\to0$，令
$$
  Z=\sum_i F_iX_i,\quad
  R=\sum_i H_i X_i X_i^{\mathsf T},\qquad S=\sum_i H_i u_i^2.
$$
以 $[U]=U-\mathbb E U$ 表中心化，则
$$
 \boxed{\begin{gathered}
    Z\Longrightarrow \mathcal N(0,I_k),\qquad
       \operatorname{Cov}(|Z|^2,u_i)\ge0\quad(i\in D),\\
    [R]=[ZZ^{\mathsf T}]-\tfrac1N[|Z|^2] I_k+o(1),\qquad
    [S]=-(1-\lambda)[|Z|^2]+o(1).
 \end{gathered}}                                                    \tag{1}
$$
误差在所有固定有限阶平均范数下趋零，磁窗也有相应矩收敛。可令 $H$ 与 $F$ 支撑相距趋于无穷，或同时保留任意指定的有限组张量窗 $H$。

特别取 $k=2$。令 $m=Z_1+\mathrm i Z_2$，则
$$
     \sum_i H_i(X_i^1+\mathrm i X_i^2)^2=m^2+o(1),\qquad
     \Big[\sum_i H_i|X_i|^2\Big]=(1-2/N)[|m|^2]+o(1).              \tag{2}
$$
**同一张表** $H$ 上两个系数严格不同。只要求第一式或者允许两式同系数都会漏掉约束。$k=1$ 时图上只有圆周及固定横坐标后的符号，(1) 给出一份径向恒等式。

## 选择后验

先在[磁极点的有限图列 (1)](polemode.md)上工作，令每个 $s_i$ 分成前 $k$ 轴 $X_i$ 和后 $N-k$ 轴 $Y_i$。用 $M=(Z,B)=\sum_i F_i s_i$。有 $\mathbb E Z_1^2\to1$，第四亏损趋零，且 $Z,B$ 有所有固定阶矩界。所引页的权使
$$
            \sum_i F_i^2\lesssim\delta/(R_0^3g_{R_0}),\qquad
            \sum_i H_i^2\lesssim\delta^2/(R_0^3 b_{R_0}^2)
$$
其中 $R_0$ 是空间尺度。可积二荷纪录的内向幂指数小于 $3/2$，故两项趋零。

下面只对 $Y$ 给出报告。先作[弱信号报告 (5)](../../continuity/last-axis.md#同时记录所有正交坐标)，只保留对 $Y$ 的通道。具体把 $F$ 除以初态 $Z_1$ 的标准差后用该页的速率。尽管读的轴数减少，给定报告后仍可将 $X^1$ 作为空轴，舍去的通道只减少二次变差率的上界。由该页两式，可让时间充分缓慢地趋于无穷，使对第一份后验 $\nu$ 有
$$
       \operatorname{Var}(\nu Z_1^2)=o(1),\qquad
                               \mathbb E |B-\nu B|^2=o(1).
$$
当 $N-k>1$，用[直线报告](../cascade/tangentline.md#软投影和极限)，在每点只对 $Y_i$ 投影，保持 $\nu Z_1^2$，将它压至 $y_i+x_i e_i$，$y_i\perp e_i$，或完全读出。这个论证只用 $Y$ 的维数决定投影的秩。终局密度的实参数参考因子是 $(r_i^2-x_i^2)^{k/2-1}$，在 $x_i/r_i\in(-1,1)$ 上可积，$k=1$ 的情况见[终局圆周](../cascade/oneaxis.md#终局圆周)。$N-k=1$ 时直接用原有的标量作 $x_i$。

所得未知实参数之间的边强为 $J_{ij}e_i\cdot e_j$，单点只有实场和非正二次。故可以对 $\chi=Z_1^2$ 作[保留均值的边上报告 (2)–(3)](saturate.md#结论)。取最终后验 $\pi$。它满足所列作用，并且 $Z$ 的条件分布仍有 $O(k)$ 对称性，因而
$$
        \operatorname{Cov}_\pi(|Z|^2,u_i)
                     = k\operatorname{Cov}_\pi(Z_1^2,u_i)\ge0 .
$$
方差和亏损满足
$$
       \pi Z_1^2=\nu Z_1^2,\qquad
       \mathbb E\big[(\pi Z_1^2)^2-\pi Z_1^4/3\big]
           =(\mathbb E Z_1^2)^2-\mathbb E Z_1^4/3
                                      +\operatorname{Var}(\nu Z_1^2)=o(1).
$$
后验亏损逐份非负，由[空轴的同阶比较](../cascade/oneaxis.md#同阶累积量的比较)。于是 $\pi Z_1^2\to1$ 和亏损趋零都依概率成立。在任何二者都收敛的后验列上，$Z_1$ 的极限为标准高斯，直接用该页的实根分解，四阶亏损控制所有根参数的平方和。由旋转不变性即得 $Z$ 的全部矩及分布极限。

## 中心化的径向项

由于 $s_i$ 原长为一，原图的无迹关系在左上 $k$ 行列给出
$$
     R-\frac1N\Big(\sum_i H_i\Big)I_k
         =ZZ^{\mathsf T}-\frac1N(|Z|^2+|B|^2)I_k+o(1).
$$
一切误差按原联合律在各固定阶可忽略。进一步给出信息只会降低 $B$ 的均方预测误差，原图有全部固定高矩，所以 $|B|^2-\pi |B|^2$ 在同样的平均意义下可略。将上式同时减去给定报告以后的均值，得到 (1) 对 $R$ 的叙述。$S+\operatorname{tr}R$ 给定报告后为常数，取迹给出 $S$ 的叙述。全部这些误差在相应条件矩中依概率趋零。逐次增加需要的固定阶数，选定一列确定的报告和相应后验，得到 (1) 的有限图列。

此外 $Y$ 的原始坐标还保留一项约束。对 $i\in D$ 取 $Y_i=y_i+u_i e'_i$，$e'_i$ 是换号后的实单位方向。在其余点用报告给出的确定值。原图关系的右下块逐项给出
$$
    \left[\sum_i H_i Y_iY_i^{\mathsf T}\right]
           =-\tfrac1N[|Z|^2] I_{N-k}+o(1).
$$
这与[每条旧路上的横色份额](../cascade/share.md)的记号不同，此处只在磁极点上给出后验的自身涨落。对 $k\ge2$，(1) 同时保留一份非标量的 $ZZ^{\mathsf T}$，从而确定两个系数之比。
