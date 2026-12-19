# 两个有符号强化的有限图障碍

这里区分同号荷扰动的[高斯传播](../lee/phase/mixed.md)和一般反号荷的强化。下列反例分别针对全图逐对比较和完全极化的六阶符号，不排除格点平均或重复源的版本。

## 有符号源的对角控制

用[单侧核](../switch/velocity.md)的记号，
$$
 R_\xi(i,j)=(G\xi)_i(G\xi)_j-
 \tfrac12 E[z_i z_j\overline{z_\xi}^2],
 \qquad z_\xi=\sum_x\xi_x z_x,\quad G_{ij}=E[z_i\bar z_j].
$$
对实 $\xi$，各条目非负，但任意固定常数 $C$ 都不能在全部有限铁磁 XY 树上给出
$$
 R_\xi(i,j)\le C\sqrt{R_\xi(i,i)R_\xi(j,j)} .
$$
取一条强度 $K$ 的边 $u,v$，从 $u,v$ 各接长度 $l$ 的链到 $i,j$，链边强度固定为 $b>0$。设 $\xi=\delta_u-\delta_v$，$a=I_1(b)/I_0(b)$，$r=I_2(b)/I_0(b)$。树上角差独立，故 $E[z_i\mid z_u]=a^l z_u$，$E[z_i^2\mid z_u]=r^l z_u^2$，另一端同理。设 $s=I_1(K)/I_0(K)$，$t=I_2(K)/I_0(K)$，展开得
$$
 R_\xi(i,j)=a^{2l}s(1-s),\qquad
 R_\xi(i,i)=R_\xi(j,j)
 =a^{2l}(1-s)^2-\tfrac12 r^l(1-2s+t).
$$
令 $K\to\infty$，$1-s\sim1/(2K)$，$1-t\sim2/K$，由角差乘 $\sqrt K$ 后的高斯积分直接得到。比值趋于 $(a^2/r)^l$。当 $b\downarrow0$，$a\sim b/2,r\sim b^2/8$，故可固定 $b$ 使 $a^2/r>1$，再选 $l$。这里先固定链长才取强边极限。

## 完全极化的六阶

在[双匹配路径](../lee/path.md)的一般二分图中取四行四列，边权矩阵
$$
 W=\begin{pmatrix} I_3&\mathbf 1\\\mathbf 1^\mathsf T&0\end{pmatrix}.
$$
插入前三行和前三列的六个带标号单体。完美匹配总权为三。删去一个标记行、一个标记列后，归一化配分为 $G_{ii}=2/3$、$G_{ij}=1/3$（$i\ne j$）。删去任意两个不同标记行和两个不同标记列后，归一化配分为 $1/3$，全六点都删去则为零。于是对数配分的六次混合偏导是
$$
 0-\frac13\sum_{i,j=1}^3G_{ij}+2\operatorname{per}(G)
 =-\frac43+\frac{32}{27}<0 .
$$
用连续性可将零边换为小正数。这里的 $G$ 只取三行三列。例子未处理在两条正腿用同一非负窗且两条负腿也用同一非负窗的混合六阶量，也没有将这个二分图认作 XY 克隆极限。
