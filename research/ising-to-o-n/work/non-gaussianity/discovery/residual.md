# 先删去随历史选出的点对方向，再按每列限速

**研究推导，待复核。** 把[逐列减速](column.md)和[从点到远对的算子](incident.md)合用。可以在时间的每一刻选一份点对空间里的低维子空间，**只**按各列在其正交补中的大小减速。即使如此，仍须有几乎全部格点在这个正交补上给出大的响应。这里不对单个点对坐标的大小预加限制。

## 先给出选择规则

取[零场短报告](mode.md)的 $n,w,r,b=b_R,D,T$。固定 $\epsilon>0$，用 $E=\{(i,j)\in I^2:|i-j|\ge\epsilon R\}$。取当前后验的
$$
 \begin{aligned}
   v_k&=(Cw)_k+w/r+c_k^{(H^\circ)^3},\qquad
     \gamma_k=w/v_k,\\
   M_{ij,k}&=\frac{w\sqrt{\gamma_k}}{\sqrt{C_{ij}+b^2}}\,\kappa_{ijk},
                            \qquad (i,j)\in E.
 \end{aligned}
$$
允许一份可预测的正交投影 $\Pi$ 作用于行空间，$\operatorname{rank}\Pi\le l,\ lT\to0$。定义
$$
      Z_k=n\|(1-\Pi)M_{\cdot,k}\|_2^2,\qquad
      K=D/T^2,\qquad \theta_k=(1+Z_k/K)^{-1},\qquad
                    \lambda_k=\theta_k\gamma_k .                    \tag{1}
$$
试验在所选规则有解时使用。例如可在任意预定时间网格的左端根据当时全部历史选出 $\Pi$，各小区间内保持该投影。也可把 $\Pi$ 换成局部 Lipschitz 的自伴压缩 $0\le\Pi\le1$，只须 $\operatorname{tr}\Pi^2\le l$。这样允许连续跟随奇异方向，无需在相同奇异值处作不连续的选择。

## 必要下界

在这份试验自己的后验律下，有
$$
 \boxed{\begin{aligned}
    \mathbb E V_0(\sigma)
      &\le C\left(\sqrt{lT+D/T+T}+(\epsilon+1/R)^{3-2\rho}\right),\\
    \mathbb E\frac{|\{k:Z_k(\sigma)\le a/T\}|}{n}
      &\le C\left(\sqrt{\mathbb E V_0(\sigma)}
                         +\sqrt{a+D/T}\right)+o(1).
 \end{aligned}}                                                       \tag{2}
$$
于是固定任意小的例外比例和失败概率，可先取小 $\epsilon,a>0$，使除了许可的例外，$n\|(1-\Pi) M_{\cdot,k}\|_2^2\ge a/T$。三分量在 $1<\rho<7/6$ 上以及四分量在全部可积纪录上，起点的 $\sup_k Z_k\lesssim_\epsilon1$，由 $\gamma_k\lesssim1/(n b^2)$ 和[初值](origin.md)直接得到。

证明用[逐份后验的算子界 (1)](incident.md#单次后验的算子上界)。以 $\theta$ 表对角矩阵，有
$$
 \begin{aligned}
      \|M\sqrt\theta\|_{\rm HS}^2
        &\le 2\|\Pi M\|_{\rm HS}^2+
                     \tfrac2n\sum_k\theta_k Z_k\\
        &\le 8l/3+2K .
 \end{aligned}
$$
在[时间积分](incident.md#时间积分)的 $A(\sigma)$ 上使用 Itô 估计，得到
$\mathbb E A(\sigma)\le3T+4T(8l/3+2K)$。再用该页的 $V_\epsilon^2$ 不等式和 Cauchy，括号内的量期望有界。加回近对即得首行。次行照[每列估计的证明](column.md#证明)原样使用，因为只要 $\mathbb E\sum w v_k\le C$ 和 $\theta_k$ 的定义即可。

特别地，若 $l\ge1$，取 $A_*=M M^{\mathsf T}$，令
$$
        \Pi=A_*(A_*+\xi I)^{-1},\qquad
                    \xi=\frac{\operatorname{tr} A_*}{l}+\xi_0,
                         \qquad \xi_0>0 .
$$
则 $\operatorname{tr}\Pi^2\le\operatorname{tr}\Pi\le l$，且这份连续规则将每个特征值 $\mu$ 的方向乘以 $\xi/(\mu+\xi)$ 后才测残差。另一种用法是每个小段开始时直接投影到当时最大的 $l$ 个左奇异方向。这两种选择都仍须在几乎全部列上达到 (2) 的尺度。
