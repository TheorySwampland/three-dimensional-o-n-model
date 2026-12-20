# 只向前读簇的截面

沿用[双轴场](hodge.md#两个不同平面的整体旋转)。下面给出另一种截面，同时记录所有自旋的绝对坐标和一组符号的开边。它使单截面角流的二阶矩降低到该截面的磁化总和。这里的开边可取完整的 Edwards–Sokal 图，读图比只读条件平均得到的资料更多。这一单截面估计可直接用于预测差的和式。

## 单截面方差

在任意有限图上取正交轴 $T,Y$。设 $T$ 方向的场为 $h_i\ge0$，$Y$ 无场，其余场任意。写 $T_i=\sigma_i r_i$，$r_i\ge0$。给定 $r,Y$ 和其它坐标，$\sigma$ 是铁磁 Ising，耦合为 $J_{ij}r_i r_j$，场为 $h_i r_i$。加固定正号的鬼点 $o$。给定这些符号，把等号两端的边按概率
$$
 1-e^{-2J_{ij}r_ir_j}
$$
独立打开，不等号的边一定关闭。接 $o$ 时把 $J_{io}r_o$ 换成 $h_i$。由单边展开，给定开边集 $\omega$ 和绝对坐标后，每个不接鬼点的簇独立取均匀符号。令
$$
 M_i=r_i\mathbf1_{\{i\leftrightarrow o\}},\qquad
 \widetilde M_i=\mathbb E[M_i\mid\text{全部自旋}].
$$
给定全图除 $\sigma$ 外的坐标和开边集的记录记为 $\mathcal H$，故 $M_i=\mathbb E[T_i\mid\mathcal H]$。

任取零一函数 $f$，要求在 $h$ 的支撑上为零。相邻点对在下面计两个方向。设
$$
 J_f=\sum_{ij} J_{ij}(f_i-f_j)T_i Y_j,\qquad
 j_f=\mathbb E[J_f\mid\mathcal H]
       =\sum_{ij} J_{ij}(f_i-f_j)M_i Y_j.
$$
则
$$
 \boxed{\qquad
 \mathbb E j_f^2
      \le\sum_{ij} J_{ij}(f_i-f_j)^2\,\mathbb E M_i M_j
      \le\sum_{ij} J_{ij}(f_i-f_j)^2\min(\mathbb E T_i,\mathbb E T_j).
 \qquad}                                                               \tag{1}
$$

证明关键是逐点
$$
    \sigma_k\partial_{r_k}\widetilde M_i\ge0 .
$$
固定符号时只用正号点的开边来判定接鬼点，概率随所有相关 $r_k$ 不减，负号点不参与。转动经过 $T_k=0$ 时 $\widetilde M_i$ 连续，因涉及该点的开边概率此时均为零。因此有限图上分片光滑的函数可逐点分部积分。写
$$
 B_{ij}=\mathbb E M_iM_j,\qquad
 C_{ij;k}=\mathbb E[Y_kY_j\sigma_k\partial_{r_k}\widetilde M_i],
 \qquad P_{ij}=\mathbb E[(h\cdot Y)M_iY_j].
$$
这些数都非负，因为给定其余资料，$Y$ 的符号是无场铁磁 Ising。对 $\widetilde M_i Y_j$ 用[整体和局部转动](sharpness/angle.md#折叠和交量)，注意 $\mathbb E[T_j\widetilde M_i]=\mathbb E M_j M_i$，得到
$$
 \sum_k C_{ij;k}+P_{ij}=B_{ij},\qquad
 \mathbb E[J_f M_iY_j]=\sum_k f_k C_{ij;k}-f_jB_{ij}.
$$
第一式使第二式在 $f_j=0$ 时落在 $[0,B_{ij}]$，在 $f_j=1$ 时落在 $[-B_{ij},0]$。乘 $J_{ij}(f_i-f_j)$ 后求和即为 (1)。这同时适用于对 $\mathcal H$ 中任意部分资料的投影。

## 向前的记录

回到柱上的[双轴场](hodge.md#两个不同平面的整体旋转)，取 $h=bL$，$F=L\cdot Y,\ H=R\cdot Y$。在两端面之间按层号递增。另给 $U$ 符号按同样规则生成一套开边，给定自旋后使用独立随机数，其鬼点只在右端。

第 $k$ 层的记录 $\mathcal F_k$ 读取

* 从 $k$ 起全部自旋除 $T,U$ 符号之外的坐标，包括 $|T|,|U|$。
* $T$ 开边中两端都在这些层内的边。
* 全图的 $U$ 开边。

从右端往左对称定义 $\mathcal G_k$，只读到 $k$ 为止的坐标和这些层内的 $U$ 开边，再加全图 $T$ 开边。设
$$
 \Phi_k=\mathbb E[F\mid\mathcal F_k],\qquad x_k=\mathbb E\Phi_k^2 .
$$
令 $J_k$ 表示 $f=\mathbf1_{\{\text{层号}>k\}}$ 的角流，$j_k$ 其全图开边投影。则
$$
 \begin{gathered}
 \mathbb E(\Phi_k-\Phi_{k+1})^2=x_k-x_{k+1},\qquad
 \mathbb E[\Phi_k H]=\gamma,\\
 \boxed{\qquad
 \mathbb E[J_{k-1}\mid\mathcal F_k]=-b\Phi_k .
 \qquad}                                                              \tag{2}
 \end{gathered}
$$
第一行是嵌套性。若先给定从 $k$ 起的真实自旋和全图 $U$ 开边，则对左侧作整体转动得到第二行中相应的等式。这里 $T,Y$ 转动不改变任何 $U$ 开边的条件概率。所加的 $T$ 开边记录在给定右侧自旋后与左边独立，故再取条件平均即得。式 (1) 也适用于进一步加入全图 $U$ 开边的记录，因为在给定除 $T$ 符号以外的自旋后，这些开边与 $T$ 符号和 $T$ 开边独立。

由 (1)、(2) 得
$$
 \boxed{\quad
   |\mathbb E[J_k\Phi_k]+b x_{k+1}|^2
      \le C_\beta
       \sum_{i\in k}\mathbb E T_i\,(x_k-x_{k+1}).
 \quad}                                                              \tag{3}
$$
事实上左侧为 $|\mathbb E[j_k(\Phi_k-\Phi_{k+1})]|^2$。这里 $\Phi_k$ 对 $J_k$ 的相关并不自动为零，后方的连通划分用到了穿过该截面的边。

## 后方开边的影响

设两原端面相距 $n$，取中段中一个长度与 $n$ 同阶的区间 $I$，在 $I$ 及其右邻一层上 $x_k\ge c\gamma$。在[显著传输样本](hodge.md#两个不同平面的整体旋转)上有
$$
 \frac1{|I|}\sum_{k\in I}
   \left|\frac{\mathbb E[J_k\Phi_k]}{x_k}+b\right|
       \le \frac{C}{\sqrt{b_n}}+\frac{C}{n}\log\frac{C n^8}{c\gamma}.
                                                                         \tag{4}
$$
事实上 $(x_k-x_{k+1})/x_k^2\le1/x_{k+1}-1/x_k$，用 (3)、Cauchy 和中段总响应界即给第一项。第二项来自
$\sum (x_k-x_{k+1})/x_k\le\log(\max x_k/\min x_k)$
和端场范围所给的 $\|F\|_\infty^2\le C n^8$。


## 两个单侧划分给出的共同截面

置 $\Psi_k=\mathbb E[H\mid\mathcal G_k]$，$y_k=\mathbb E\Psi_k^2$。有
$$
                              x_k y_k\ge\gamma^2 .                    \tag{5}
$$
证明时只读两组资料都包含的下列记录 $\mathcal C_k$。

* 第 $k$ 层除 $T,U$ 符号之外的坐标及 $|T|,|U|$。
* 此层上由**右侧**的 $T$ 开边诱导的连通划分。
* 此层上由**左侧**的 $U$ 开边诱导的连通划分。

第 $k$ 层内的边可固定归到任一边，这里将该层 $T$ 边归右、$U$ 边归左。诱导划分不需标记鬼点，因为这两侧分别没有相应的场。

给定 $\mathcal C_k$，两边除 $T,U$ 符号以外的自旋及各自的开边严格条件独立。事实上两条轴分别把符号求和，所有边权和顶点权已可分开，只需看未接鬼点的连通分量贡献。对 $T$，先把右边不接第 $k$ 层的分量逐一计入右侧。剩余部分的分量数等于左侧图按已知的右侧划分把第 $k$ 层收缩后的分量数，包括鬼点的分量不计权。它只用到左侧变量和已知划分。对 $U$ 则交换左右。两个划分条件也各自只约束一侧，得到所说的分解。因此
$$
 \gamma=\mathbb E[
    \mathbb E(F\mid\mathcal C_k)\mathbb E(H\mid\mathcal C_k)] .
$$
由 Cauchy 和投影的单调性即得 (5)。

在中段中点取 $k$，至少有 $x_k,y_k$ 之一不小于 $\gamma$。若为前者，(4) 在中段左半的固定比例区间无条件成立，若为后者则在右半得到其镜像。于是异常列必有一侧在整个这样的区间内，后方开边对电流的作用在平均意义下满足 (4) 的非零主项。
