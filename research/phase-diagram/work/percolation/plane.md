# 用一条边两端的余长控制条件圆周的比热

研究推导，待复核。有限简单图，最大度至多 $D$，每条普通边强度 $J_e\in[b_0,b_1]\subset(0,\infty)$。固定 $N\ge5$ 和二维平面，写 $s_i=(X_i,Y_i)$，$X_i$ 为平面投影，$\ell_i=1-|X_i|^2$。原球面律记为 $\pi$。允许施加有界外场，平面投影要求同向且非负，余轴方向任意。记
$$
         B_{ij}=X_i\cdot X_j,\qquad
         K_{ef}=\pi[\operatorname{Cov}(B_e,B_f\mid\ell)] .
$$
给定 $\ell$，平面角与余下方向条件独立，角图是铁磁圆周，保留原有的角场。

有只依赖参数范围、$D,N$ 的常数 $C$ 使
$$
                \boxed{\qquad K_{ef}\ge0,\qquad
                          0\preceq K\preceq C I .\qquad}           \tag{1}
$$
这消去[条件次数的方向估计](../fieldpower/direction.md)中普通角能量二阶矩对支撑大小的损失。与[符号的全部阶](noise.md)不同，这里不需比较给定任意重标记后的局部权重，只得到二阶界。

对每点用球面切向量场 $V_i=(\ell_i X_i,-(1-\ell_i)Y_i)$，即 $|X_i|^2/2$ 的球面梯度。其散度为 $2-N|X_i|^2$。设 $H_i$ 为给定的实外场，置
$$
          A_i=2-N|X_i|^2+
               V_i\cdot\left(H_i+\sum_{j\sim i}J_{ij}s_j\right).
$$
对任意确定实边表 $a$ 及 $\epsilon>0$，取
$$
           v_i=\sum_{j\sim i}
                   \frac{|a_{ij}|}{J_{ij}(\epsilon+\ell_i+\ell_j)},
   \qquad
           T_i=v_i A_i+V_i\cdot\nabla_i v_i .
$$
给定 $i$ 外所有自旋，$T_i$ 均值为零。且
$|V_i\cdot\nabla_i\ell_i|=2\ell_i(1-\ell_i)\le2\ell_i$，故
$$
       |T_i|\le C\sum_{j\sim i}\frac{|a_{ij}|}{\epsilon+\ell_i+\ell_j}.
$$
在独立球面上，$\ell_i$ 服从 $\operatorname{Beta}((N-2)/2,1)$，因此 $\mathbb E(\ell_i+\ell_j)^{-2}<\infty$。真实两点边缘的密度相对先验有统一上界。相异且不相邻的两个 $T_i$ 正交，邻点用 Cauchy，于是
$$
                  \pi\Big(\sum_i T_i\Big)^2\le C\sum_e a_e^2.     \tag{2}
$$

给定 $\ell$，总和的随机部分分成两份独立量。只保留平面角的条件方差。它对应普通边的系数 $J_{ij}(\ell_i v_i+\ell_j v_j)$，另有同向非负场的贡献。按[圆周的和差角展开](../resample/drop.md#单角回归)，各边能量及场轴投影的协方差逐项非负。每个边系数不小于 $|a_{ij}|(\ell_i+\ell_j)/(\epsilon+\ell_i+\ell_j)$。所以在 (2) 左端先给定半径并取条件方差，再用以上逐项下界，送 $\epsilon\downarrow0$，得到 $|a|^\mathsf T K|a|\le C\|a\|_2^2$，即 (1)。

只用一个端点会要求 $N\ge7$。两个端点的负矩条件在 $N=4$ 仍为对数发散，在 $N=3$ 发散更快。条件圆周仍用真实原耦合，(1) 未在改变圆周耦合后保持同一记录律。
