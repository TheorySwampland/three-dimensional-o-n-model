# 任意长方体上四点亏损的算子范数与跨盒三次预测

**研究稿，待复核。** 使用[长方体 Wick 误差](rectangle.md)的三维临界自由 XY、W、边半径 $1\le R,T\le S$ 的长方体 $D$、$V=|D|$ 与 $B=\sum_{x\in D}G(x)$。下文只要求 $B\to\infty$。允许任意长宽比，未要求向内纪录。平移长方体时，行和单位仍用以原点为中心的盒子计算。

## 从一个标签到三个标签

以 $G_{xy}=G(x-y)$ 记二点矩阵。置
$$
   D_y(i;j,k)=G_{yj}G_{ik}+G_{yk}G_{ij}
                            -\langle z_y z_i\bar z_j\bar z_k\rangle,
     \qquad (\mathcal A u)_{ijk}=\sum_{y\in D}u_y D_y(i;j,k) .
$$
则
$$
 \boxed{\qquad
          \|\mathcal A\|_{\ell^2(D)\to\ell^2(D^3)}=o(B^2) .
          \qquad}                                                   \tag{1}
$$
这里三元组有序、允许重复，$u$ 不必非负或逐点有界。相比整张四阶张量的平方和，(1) 不会随横向 $S/R$ 发散而损失一个体积因子。

由[指定边不等式 (3)](../mirror/pair.md#任意指定一条边)分别指定 $ij,ik$，
$$
     0\le D_y(i;j,k)
               \le 2\min(G_{yj}G_{ik},G_{yk}G_{ij}).                 \tag{2}
$$
把 $\mathcal A^*\mathcal A$ 用非负行和估计。固定 $y$，所需控制的量是
$$
            \sum_{i,j,k\in D} D_y(i;j,k) \sum_{y'\in D}D_{y'}(i;j,k).
$$

按 $r=\max(1,|i-j|_\infty,|i-k|_\infty)$ 分二进档 $s\le r<2s$。令 $D_s$ 为 $D$ 的三个半径与 $s$ 分别取较小者所得的居中盒，$V_s=|D_s|$、$B_s=\sum_{x\in D_s}G(x)$，$g(s)=G(se_1)$，用 $g_*(1)=1,\ g_*(s)=g(s)$（$s>1$）。由 (2) 与逐坐标位置比较，
$$
          \sum_{y'\in D} D_{y'}(i;j,k)\le C B\,g_*(s) .               \tag{3}
$$
而且
$$
          \sum_{s\le 2S,\ s\ {\rm 二进}} V_s\,g_*(s)\le C B .        \tag{4}
$$
事实上在第二坐标介于 $s/8$ 与 $s/4$，第一、三坐标绝对值分别至多 $\min(R,s)/8,\min(T,s)/8$ 的盒中，有 $\gtrsim V_s$ 个点，每个点的一范数至多 $s$。由[位置比较](../../infrared/scale.md)在这些点 $G\ge g(s)$，各盒重叠度有界。小档由 $G(0)=1$ 单独处理。

### 每个距离档的一个外端

对固定 $s$，把 $D$ 用边长约为 $D_s$ 各相应边长的长方体分块，短于 $s$ 的方向不分。每个小块取一个中心 $a$，以 $E=a+4D_s$ 记各半径放大四倍的长方体。这样 $i$ 在小块时，该档的 $j,k$ 必在 $E$，各 $E$ 的重叠度一致有界。必要时取中心间距在相应半径的一半与两倍之间，向外多覆盖边角。写 $v_E=\sum_{i,j\in E}G_{ij}\asymp V_s B_s$，$M_E=v_E^{-1/2}\sum_{i\in E}z_i$。由[长方体四点亏损](rectangle.md)知
$$
         d_E=1-\tfrac12\mathbb E |M_E|^4\le\delta_s^2,
                  \qquad \delta_s\to0 ,
$$
一致于 $S\ge s/2$ 和另外两个边长。取 $\delta_s\le1$，小档不要求其小。

由[任意单外腿相对界 (1)](../../large-charge/uniformtilt.md)，对每个 $y$，
$$
 \begin{aligned}
   \sum_{i,j,k\in E} D_y(i;j,k)
       &= v_E^{3/2}\big(2\mathbb E[z_y\bar M_E]
                             -\mathbb E[z_y M_E\bar M_E^2]\big)\\
       &\le C\delta_s V_s B_s\sum_{j\in E}G_{yj}.
 \end{aligned}
$$
这里没有放大 $y$ 的取值区域来平均。对这些块求和，$E$ 的并留在固定倍数的大盒中，故该档 $\sum_{i,j,k}D_y(i;j,k)\le C\delta_s V_s B_s B$。乘 (3) 再求和，
$$
     \|\mathcal A\|^2\le C B^2\sum_s \delta_s V_s g_*(s) B_s=o(B^4).
$$
最后用 (4)、$B_s\le B$，以及固定 $s$ 时 $B_s/B\to0$。这就证明 (1)。

## 跨越所有小盒的三次多项式

取任意 $I\subset D$，在各点观测
$$
       Y_x=W_x+\sqrt{\lambda/B}\,z_x,\qquad x\in I ,
$$
$W$ 为独立标准圆复高斯，$\lambda\ge0$。令 $\mathcal L$ 为向全部 $Y_x,\bar Y_x$ 的复线性张成空间的正交投影，$\mathcal P_3$ 为向它们的总次数至多三的全部复多项式的正交投影。投影使用真实分布。对
$$
      U=\sum_{y\in D}u_y z_y,\qquad \|u\|_2\le B^{-1/2},
$$
有
$$
  \boxed{\qquad
      \|(\mathcal P_3-\mathcal L) U\|_2
         \le C\lambda^{3/2}(1+\sqrt\lambda)\,
                      \frac{\|\mathcal A\|}{B^2} .
         \qquad}                                                    \tag{5}
$$
因此每个固定有界的 $\lambda$ 区间上，额外增益一致为 $o(1)$。也允许充分慢地发散的 $\lambda$。在[宽的有限时间预测窗](slab.md)上，取 $D$ 同时包住正时间源及负时间报告，$R,T,S$ 按该文作固定倍数放大及坐标置换即可。此时 $B\asymp X_R$，源满足上述二范数条件的常数倍。故即使任意耦合三处报告，仍不能补足该文 (2) 在固定时间厚度下的误差。对比[许多小盒](anchor.md#有许多横向小盒时)，这里不限制三处落在同一局部盒中。

为证 (5)，写 $\mathcal L U=\sum_{x\in I}c_x Y_x$，因共同旋转无共轭项，且 $\|c\|_2\le\|\mathcal L U\|_2\le C$，用到报告协方差不小于单位阵与 $G_D$ 的行和界。令 $F=U-\mathcal L U$。对任一范数一的测试多项式，由共同旋转只需保留荷一的部分，不增二范数。其三次部分写成
$$
        \sum_{i,j,k\in I} b_{ijk}\bar Y_i Y_j Y_k,\qquad b_{ijk}=b_{ikj}.
$$
有 $2\sum|b_{ijk}|^2\le1$。给定自旋，对噪声作正交 Hermite 展开，最高次的系数恰为 $b$，下界由保留这一项得到，含重复标签的规范见[正交展开](../mirror/noise.md#正交展开)。

由于 $F$ 与全部线性报告正交，$\mathbb E[F Y_i\bar Y_j\bar Y_k]$ 恰为四阶联合累积量。独立高斯噪声的四阶累积量为零，所以这个三阶张量正是
$$
     -(\lambda/B)^{3/2}\mathcal A
                   \big(u-\sqrt{\lambda/B}\,c\big)\big|_{I^3} ,
$$
$c$ 在 $I$ 外补零。用 Cauchy–Schwarz 与系数界即得 (5)。没有给出当 $\lambda$ 达到 $B/R$ 时的误差上界趋零，也没有由三次测试推出任意可测测试的结论。
