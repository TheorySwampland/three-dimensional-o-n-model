# 给整个中层加噪声后的同时预测

取[真实层逐窗预测](screen.md)中的三层 $U,X,Y$，每点有固定次数和系数界的反对称多项式 $D_i(U_i,X_i,Y_i)$。先看加独立噪声的观测
$$
             H_i=X_i+\tau G_i,\qquad \tau>0 ,
$$
各 $G_i$ 是与三层独立的标准高斯向量。则
$$
 \boxed{\quad
    \sum_i\mathbb E\left|
        \mathbb E[D_i(U_i,X_i,Y_i)\mid H]\right|^2
       \le C S_{T^2}(p,r)
       \le C(\Delta_j+\Delta_{j+1}).
 \quad}                                                             \tag{1}
$$
这里每项都给定**整张观测面**，包括当前点的有噪声读数。常数依赖 $N,\beta,\tau$ 和多项式界，不依赖截面大小。可取 $D_i$ 为 $U_i-Y_i$ 的任一坐标、$X_i\cdot(U_i-Y_i)$，或将 $\Pi_{X_i}(U_i-Y_i)$ 逐个坐标代入，最后一例同时控制[半柱对数比的梯度](triangular.md)给定整个观测面后的条件均值平方和。

## 一　可用的局部测试

对任意没有内部边的点集 $I$，先完整给出 $X_{\Lambda\setminus I}$。记
$$
   B_i(I)=\sup_{\|f\|_{C^s}\le1}
       \left|\mathbb E[D_i(U_i,X_i,Y_i) f(X_i)\mid X_{\Lambda\setminus I}]
       \right|,\qquad i\in I .
$$
有一个只依赖 $N$ 和多项式次数界的有限整数 $s$，使
$$
                    \sum_{i\in I}\mathbb E B_i(I)^2\le C S_{T^2}(p,r).
                                                                        \tag{2}
$$
事实上，[球谐反演](screen.md#二一个窗口内的积分恒等式)中让中间一槽多乘 $f$ 后，移位的球谐次数差仍由端点多项式决定。该处的投影衰减只须压住一个固定多项式和次数计数。因此分部积分固定次数即可保证所构造的 $b$ 一致有界，取 $s$ 至少为此次数的两倍。随后[反向微扰](screen.md#三两个端点的反向微扰)的证明不变。选取 $f$ 只用已给出的补集记录。对逐点预测再只给定此补集，用条件 Jensen 便得 (2)。上确界可用 $C^s$ 单位球的一列稠密函数取极限，先对有限个候选函数按记录逐点选最大者即可。

## 二　把其余观测分为两种

设观测通道的密度为 $k(h,x)$，给定 $X$ 后各点独立使用该通道。只须存在正函数 $l(h)\le\inf_x k(h,x)$ 使
$$
   0<\delta=\int l(h)dh<1,\qquad
   B=\int\frac{\|k(h,\cdot)\|_{C^s}^2}{l(h)}\,dh<\infty .
                                                                        \tag{3}
$$
对高斯例子，取
$$
    l(h)=\tfrac12(2\pi\tau^2)^{-N/2}\exp(-(|h|+1)^2/(2\tau^2)).
$$
$k$ 的各阶球面导数至多为固定多项式乘
$C_\tau e^{-(|h|-1)^2/(2\tau^2)}$，所以 (3) 成立。

先固定没有内部边的一种颜色 $C_0$。独立于自旋，以概率 $\delta$ 逐点选入 $I\subset C_0$。对给定 $i\in C_0$，暂时条件于 $i\in I$，使用如下观测规则。

* 在 $i$ 使用完整通道 $k$。
* 在 $I\setminus\{i\}$ 使用与自旋无关的 $l/\delta$。
* 在 $C_0\setminus I$ 使用 $(k-l)/(1-\delta)$。
* 在该颜色以外仍用 $k$。

对随机 $I$ 平均后，完整三层与 $H$ 的联合分布恰好是原观测模型。对每个 $i$ 分别用这个构造即可，无需同时对所有 $i$ 改同一份观测。给定 $I,X_{\Lambda\setminus I}$ 后，除 $H_i$ 以外的观测均不提供新的自旋信息。于是多给出这两个条件，用条件 Jensen 得
$$
 \begin{aligned}
 \mathbb E|\mathbb E[D_i\mid H]|^2
 &\le \mathbb E_{I\mid i\in I}\mathbb E
     \int\frac{|\mathbb E[D_i\, k(h,X_i)\mid X_{\Lambda\setminus I}]|^2}
                   {\mathbb E[k(h,X_i)\mid X_{\Lambda\setminus I}]}\,dh\\
 &\le B\,\mathbb E_{I\mid i\in I}\mathbb E B_i(I)^2 .
 \end{aligned}
$$
对颜色内所有点相加，右端为 $(B/\delta)\mathbb E_I\sum_{i\in I}\mathbb E B_i(I)^2$。用 (2) 并对水平格的两种颜色相加，证明 (1)。

## 三　适用范围

若把中心格点换成固定大小窗口，并要求每点被窗口覆盖的次数及窗口直径一致有界，可用有限种颜色将所有窗口分成互不相邻的组。组内按窗口作上述证明，窗口观测核取各点的乘积，其余点观测照旧。(3) 在固定窗口上仍然成立。故 (1) 也控制这些窗口上的任意固定次数反对称多项式。

这里加噪声的是**同一中层**。若把观测换成上一层和下一层的信号，第二节中给定补集后独立于其余自旋的步骤一般不成立。另因 (3) 在 $\tau\downarrow0$ 时不一致，目前也不能删掉噪声对每项都给出精确整层。
