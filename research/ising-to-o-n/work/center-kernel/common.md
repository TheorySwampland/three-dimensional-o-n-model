# 所有中间比较共用一个逐点核

## 一　增加两份私有噪声

沿用[高斯分解](product.md)的 $x,\Lambda,\sigma,H,U,T$ 和 $\beta>0$。对每个实层转移，可独立选取分块对角矩阵 $D_-,D_+$，各格点块均为标量乘 $I_N$。要求
$$
             C_\pm=\tfrac12 H+D_\pm\succeq I_d .
$$
例如两边都可取 $D_\pm=3I_d$。令 $J_\pm=(C_\pm-I_d)^{1/2}$，以三个 $\mathbb R^d$ 的直和为中间变量空间，参考律为标准高斯 $\tau$。定义
$$
     R x=(x,J_-x,0),\qquad S x=(x,0,J_+x).
$$
于是 $R^*S=I_d,\ R^*R=C_-,\ S^*S=C_+$。中间变量为 $z$，记
$$
 \begin{aligned}
 h_-(z)&=\sqrt\beta R^*z,\qquad h_+(z)=\sqrt\beta S^*z,\\
 A(x,z)&=U(x)e^{x\cdot h_-(z)-\beta|Rx|^2/2}
                        =e^{x\cdot h_-(z)-b_-},\\
 B(x,z)&=U(x)e^{x\cdot h_+(z)-\beta|Sx|^2/2}
                        =e^{x\cdot h_+(z)-b_+},
 \qquad b_\pm=\tfrac\beta2\sum_{i\in\Lambda}(D_\pm)_{ii}^{\rm sc} .
 \end{aligned}                                                        \tag{1}
$$
上标 $\rm sc$ 表示该格点块的标量系数。由高斯积分 $AB^*=BA^*=T$。恒长与 $C_\pm$ 中的 $H/2$ 保证 (1) 对两侧都没有水平二次项。

给定从近中心到远中心的一对真实层 $(X,Y)$，中间变量为
$Z=\sqrt\beta(RX+SY)+G$，$G$ 为独立标准高斯。故两侧读出的场分别是
$$
  \boxed{\quad
     h_-=\beta(C_-X+Y)+\xi_-,\qquad
     h_+=\beta(X+C_+Y)+\xi_+,\qquad
     \operatorname{Cov}(\xi_-,\xi_+)_\mathrm{joint}
        =\beta\begin{pmatrix} C_-&I_d\\I_d&C_+\end{pmatrix}.
   \quad}                                                            \tag{2}
$$
即两份场均含有 $\beta(X+Y)+\sqrt\beta G_0$，此外各自还含有一份对本端自旋的独立高斯观测
$\beta J_\pm^2 x+\sqrt\beta J_\pm G_\pm$。$G_0,G_-,G_+$ 为三个独立的标准高斯。当 $D_\pm=3I_d$ 时，
$$
        J_\pm^2=\tfrac12\sum_{\{i,j\}\text{ 水平边}}
              (e_i+e_j)(e_i+e_j)^{\mathsf T}\otimes I_N
                    +\tfrac12\operatorname{diag}(4-\deg_i)\otimes I_N .
$$
因此私有部分可用每条水平边上对该边两个自旋之和的独立观测，加上边界处的单点观测来实现。

## 二　混合核及配平代价

记 $\Phi_N(t)=\int e^{t\cdot s}d\sigma_N(s)$。对任意两个来自 (1) 的半步核 $F,F'$，包括完全相同的两份，记其对应线性映射为 $h,h'$，常数为 $b,b'$。则
$$
 \begin{aligned}
   (F^*F')(z,w)&=e^{-b-b'}K(h(z),h'(w)),\\
        K(u,v)&=\prod_{i\in\Lambda}\Phi_N(u_i+v_i).
 \end{aligned}                                                       \tag{3}
$$
$K$ 是正定核，因为它是 $x\mapsto e^{x\cdot u}$ 在 $L^2(\sigma)$ 中的 Gram 核。给定真实路径上两个连续的中间变量，中间的实层为独立球面自旋的乘积，单点场正是 (3) 中的 $u_i+v_i$。对自耦合或跨步的最优律也一样，先取中间变量的最优耦合再补实层即可。

沿用[左右半步的代价 (2)](directed.md#一半步及其两种自耦合)，对任意实际中间边缘 $\rho,\zeta$，
$$
 \boxed{\qquad S_{FF'}(\rho,\zeta)= S_K(h_\#\rho,h'_\#\zeta).\qquad}     \tag{4}
$$
这里 $S_K$ 是普通的 $\Phi_K$ 减去两侧自耦合项的半和。证明时，在优化互信息减核对数积分中，推前到 $u,v$ 只会降低互信息。而任意场耦合都可按两侧给定场的原条件律分别补回 $z,w$，互信息保持。核的两个常数在扣自耦合后消去，由此得到 (4)。高斯边缘的可积性同[原高斯分解](product.md#一分解与中间层的真分布)，$\log K$ 对两场至多线性增长。特别地，不仅交叉项，全部自耦合项也共用 (3)。

## 三　同步困难的另一表述

在距中心 $j-1,j$ 的实层之间，令 $P_j^\pm$ 分别为 (2) 两个场的边缘。对每步各选 $C_\pm$，记
$$
       u_j=S_K(P_{j-1}^+,P_j^-),\qquad
       w_j=S_K(P_{j-1}^+,P_{j+1}^-).
$$
由[交替变分 (3)](directed.md#二退回同一个中间边缘)和 (4)，在 $3\le j<L$ 有
$$
       u_j\le\Delta_{j-1}+\Delta_j,\qquad
       w_j\ge R_{j-1}-V_0+u_j+u_{j+1}.                                \tag{5}
$$
这里 $R,\Delta,V$ 均只用原实层。由[同步比较](directed.md#三同步比较)，若 $q_L=O(L\log^2 L)$ 而固定中心交换差不趋零，则沿某子列在几乎全部对数尺度上，$u_j+u_{j+1}$ 相对于 $w_j$ 至少要小一个 $(\log L)^{-\alpha}$ 因子，任意固定 $\alpha<1$ 都可。此要求同时适用于全部允许的 $C_\pm$。

(5) 的中间两份场 $P_j^-$ 和 $P_j^+$ 各读同一条真实转移的不同一端。即使两侧都取 $C_\pm=H/2+3I_d$，两份场也未必同律。因此如果拟用 $S_K$ 的连续数次比较来估计 $w_j$，还需处理 $S_K(P_j^-,P_j^+)$。仅有 (3) 的逐点分解，既未比较这两份场，也未给出 $S_K$ 对非乘积边缘的准三角不等式。
