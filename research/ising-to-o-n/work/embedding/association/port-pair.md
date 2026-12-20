# 两个出口的正源删除与相位和差

取有限零场铁磁 XY 图，点集分成 $D,S$，$z_i=e^{\mathrm i\theta_i}$。边作用为 $J_{ij}\cos(\theta_i-\theta_j)$，边强度非负，每条无向边计一次，先验取独立圆周均匀概率。全图期望为 $\mathbb E$，删除 $S$ 后的自由期望为 $\mathbb E_D$。本页给出[秩一割的正源删除](../../large-charge/obstacleloss.md)向一类总秩二割的推广。以下为研究推导，待独立复核。

## 定理

在 $S$ 固定两个不同顶点 $s,t$。$D$ 分成互相无边的各块 $D_j$。从 $D$ 到 $S$ 的边只通往 $s,t$，并且对每块分别满足
$$
   J_{is}=2u_i a_j,\qquad J_{it}=2u_i b_j\qquad (i\in D_j),
   \qquad u_i,a_j,b_j\ge0.
$$
不同块的 $(a_j,b_j)$ 不必成比例。$D_j$ 内和 $S$ 内的图任意。取每块上同号的实系数 $w_i$，不同块的符号可不同，置 $W_j=\sum_{i\in D_j}w_i z_i,\ W=\sum_j W_j$。则
$$
 \boxed{\quad
     \min_{\alpha,\beta\in\mathbb R}
          \mathbb E|W-\alpha z_s-\beta z_t|^2
                  \le\mathbb E_D|W|^2 .
   \quad}                                                               \tag{1}
$$
只使用两个出口的线性预测即可。若 $G$ 为全图的点积矩阵，$G^D$ 为删除后的自由点积矩阵，则尤其
$$
         w^{\mathsf T}(G_{DD}-G_{DS}G_{SS}^{-1}G_{SD})w
                    \le w^{\mathsf T}G^D w .
$$
左边是允许所有 $S$ 上的线性预测后的残差。各块可以各自是一个点，因而 (1) 对只有两个出口、内部无边的情形允许完全任意实源。

## 两种角权

设 $x=1+\operatorname{Re}(z_s\bar z_t)$，未加权的分布为
$$
                  d\rho(x)=\frac{dx}{\pi\sqrt{x(2-x)}}\quad (0<x<2).
$$
给定两个出口，先将 $S$ 内的其余点积分，记所得函数为 $B(x)$。它是正数倍的有限乘积 $\prod_l(x+y_l)$、$y_l>0$ 在 $[0,2]$ 上的一致极限。事实上对每条边用
$$
     (1+J_{ij}z_i/(2m z_j))^m(1+J_{ij}z_j/(2m z_i))^m
$$
逼近实际边权，$m$ 取充分大。以各点的 $z_i^{m\deg i}$ 清除分母，得到非负系数线性式的乘积，所以是实稳定齐次多项式。对每个待积点抽取 $z_i^{m\deg i}$ 的系数，保留稳定性或给零，这是反复微分并特化零的结果。温度权有正的常数项，故不为零。剩下的两变量式齐次，在 $z_t=1$ 时只有实非正零点。除去用于清分母的单项式，以 $u=z_s/z_t$ 表示原来的 Laurent 多项式。它在 $u\mapsto1/u$ 下不变。在单位圆上各近似边权严格正，故非零根按 $-r,-r^{-1}$ 成对，$r>0$ 且 $r\ne1$。每对给出
$$
             u+u^{-1}+r+r^{-1}
                  =2\left(x+(r+r^{-1})/2-1\right) .
$$
这证明所需逼近，也适用于 $B$ 为常数的情形。

对 $d\rho_+=x\,d\rho,\ d\rho_-=(2-x)d\rho$，记 $M_k^\pm$ 为各自的 $k$ 次矩。Beta 积分给
$$
       M_{k+1}^+/M_k^+=\frac{2k+3}{k+2},\qquad
       M_{k+1}^-/M_k^-=\frac{2k+1}{k+2}.
$$
两种情况下 取 $d_0=0$，$d_k=k M_{k-1}^\pm/M_k^\pm$ 于 $k\ge1$。所得 $k(k+1)/(2k+1)$ 和 $k(k+1)/(2k-1)$ 均不减，后者前两个正项相同。由此对任意 $y_l>0$，在
$d\nu_\pm\propto\prod_l(x+y_l)\,d\rho_\pm$ 下均有
$$
  \operatorname{Var}_{\nu_\pm}\left(\sum_l\frac{c_l}{x+y_l}\right)
       \le \mathbb E_{\nu_\pm}\sum_l\frac{c_l^2}{(x+y_l)^2}
                    \qquad(c_l\in\mathbb R).                             \tag{2}
$$

为核对 (2)，记 $P=\int\prod_l(x+y_l)\,d\rho_\pm$。$\log P$ 对 $y$ 的 Hessian 非对角元为同向单调函数的协方差，故非负。展开乘积，令集合 $I$ 的权正比于 $M_{|I|}^\pm\prod_{l\notin I} y_l$。将所有 $y$ 导数相加等价于在乘积中对 $x$ 求导，故
$$
   \sum_l\partial_l\log P=\mathbb E_I d_{|I|},\qquad
   \partial_i\sum_l\partial_l\log P
       = y_i^{-1}\operatorname{Cov}_I(d_{|I|},\mathbf1_{\{i\notin I\}})\le0 .
$$
最后一步因给定 $|I|=k$，$i\notin I$ 的概率随 $k$ 不增。它等于
$e_k/(e_k+e_{k-1}/y_i)$，$e_k$ 是除 $i$ 外各 $1/y_l$ 的初等对称式，使用 Newton 不等式即可。因此 Hessian 非对角非负、行和不正，故半负定。沿 $c$ 求两次导数便是 (2)。

## 各块的条件响应

记
$$
 U_j=\sum_{i\in D_j}u_i z_i,\quad V_j=a_j z_s+b_j z_t,\qquad
 X_j=|V_j|^2=(a_j-b_j)^2+2a_j b_j x .
$$
给定出口后第 $j$ 块的额外作用为 $U_j\bar V_j+\bar U_jV_j$。用 $\mathbb E_{D_j}$ 表示该块的自由律。置
$$
 L_j(X,h)=\mathbb E_{D_j} e^{X U_j+\bar U_j+h W_j},\quad
 A_j(X)=L_j(X,0),\quad
 r_j(X)=\partial_h\log L_j(X,0),\quad
 d_j(X)=-\partial_h^2\log L_j(X,0).
$$
全图的 $x$ 边缘为 $d\nu\propto B(x)\prod_j A_j(X_j)\,d\rho$。由[条件均值和横向核](../../large-charge/obstacleloss.md#条件均值随半径的变化)，
$$
 \begin{aligned}
  m_j&=\mathbb E[W_j\mid z_s,z_t]= V_j r_j(X_j),\\
  \mathbb E[|W_j-m_j|^2\mid z_s,z_t]
     &\le\mathbb E_{D_j}|W_j|^2-X_jd_j(X_j) .                         \tag{3}
 \end{aligned}
$$
确实，在沿 $V_j$ 和垂直 $V_j$ 的坐标下，平行方差等于横向方差减 $X_jd_j(X_j)$，横向方差至多为自由值。单块源反号只使 $r_j$ 变号。

还需同处证明的多项式逼近性质。存在 $(A_{jm},r_{jm},d_{jm})$，在这里所需的紧区间上一致趋于 $(A_j,r_j,d_j)$，满足
$$
 \begin{aligned}
 A_{jm}(X)&=C_{jm}\prod_l(X+\lambda_{jl}),\\
 r_{jm}(X)&=c_{j0}+\sum_l c_{jl}/(X+\lambda_{jl}),\\
 d_{jm}(X)&\ge\sum_l c_{jl}^2/(X+\lambda_{jl})^2 ,
 \end{aligned}                                                         \tag{4}
$$
其中 $C_{jm},\lambda_{jl}>0$，略去右边参数的 $m$ 下标。该性质来自[双变量实稳定铅笔](../../large-charge/obstacleloss.md#条件均值随半径的变化)的一次对角化及保留对角平方。

## 同时支付全部混合项

以 $\nu_+,\nu_-$ 表示将 $\nu$ 分别乘 $x,2-x$ 并归一化的分布。对任意实向量 $\gamma$ 有
$$
 \operatorname{Var}_{\nu_\pm}\sum_j\gamma_j r_j(X_j)
                  \le\mathbb E_{\nu_\pm}\sum_j \gamma_j^2d_j(X_j).        \tag{5}
$$
事实上先把 $B$ 换成上述有限乘积，用 (4) 作有限逼近。$a_j b_j>0$ 时每个 $X_j+\lambda_{jl}$ 均为常数 $2a_j b_j$ 乘某个 $x+y_l$，$y_l>0$。在全部因子上应用 (2)，对来自 $B$ 的因子指定系数零，对其余因子取 $\gamma_j c_{jl}/(2a_j b_j)$，所得右端由 (4) 控制。$a_j b_j=0$ 的块在左边只加常数，右边的对应项非负。最后用紧集上的一致收敛。

写 $Z_\pm=(z_s\pm z_t)/\sqrt2$，这两个复数在实平面逐点正交，平方模分别为 $x,2-x$。全部条件均值之和为
$$
           m=\sum_j m_j=\frac{Z_+}{\sqrt2}\sum_j(a_j+b_j)r_j(X_j)
                    +\frac{Z_-}{\sqrt2}\sum_j(a_j-b_j)r_j(X_j).
$$
把两个系数分别用常数作最小均方拟合，得到
$$
\begin{aligned}
  \min_{\alpha,\beta\in\mathbb R}\mathbb E|m-\alpha z_s-\beta z_t|^2
    &=
    \frac{\mathbb E_\nu x}{2}
        \operatorname{Var}_{\nu_+}\sum_j(a_j+b_j)r_j(X_j)
      +\frac{\mathbb E_\nu(2-x)}{2}
        \operatorname{Var}_{\nu_-}\sum_j(a_j-b_j)r_j(X_j)\\
    &\le\mathbb E_\nu\sum_j X_jd_j(X_j).
\end{aligned}
$$
这里由 (5) 及
$x(a_j+b_j)^2+(2-x)(a_j-b_j)^2=2X_j$ 得到最后一行。给定出口后各块独立，相加 (3) 恰好抵消最后一行。删除 $S$ 后各块自由且均值为零，故得到 (1)。

## 限制

本页使用每一块内部只见单一方向的条件场，但对各块之间的相位和强度没有独立性假设。若同一连通块能从两组不成比例的边强度看见两个出口，(3) 的单方向表示便不再直接适用。一般截面的投影误差尚未由本页控制。
