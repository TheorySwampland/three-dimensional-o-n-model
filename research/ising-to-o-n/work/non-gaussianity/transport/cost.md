# 恢复精度要求的删链密度增长

**研究稿，待复核。** 沿用[终点密度](density.md)的临界 XY 自由态、单尺度增长及 $\mathbb R^2$ 双分量报告。以 $U$ 为固定非负非零正时间磁窗的实部，$f_i=w(i/R)/\sqrt{R^3X_R}$，令 $P$ 表示给定全部真过去的条件期望。取
$$
 D=\{x:-\delta R\le x_1\le0,\ |x'|_\infty\le MR\},
 \quad
 A_R=2+\max_{r\le R}X_r/r^{3/2},\quad
 \Gamma_R=A_R^4\log^{3/2}(2+R).
$$
$\delta>0$ 固定，$M$ 固定充分大。$P_b$ 表示报告律，$\Gamma_R$ 仅在本页指上述精度倍率。定义
$$
             C_R(b)=|D|^{-1}\sum_{j\in D}
                         \int r_{j,b}^2\,dP_b
                 =1+|D|^{-1}\sum_{j\in D}\chi^2(Q_{j,b}\Vert P_b).
$$

对 $0<b\le1,\ H=bX_R$，当 $H/\Gamma_R\to\infty$ 时
$$
 \boxed{\qquad
             C_R(b)\ \ge\ c\, H^{1/3}\Gamma_R^{-4/3}.
 \qquad}                                                            \tag{1}
$$
这里不要求 W。$A_R=R^{o(1)}$ 时，任取
$\log\Gamma_R=o(\log H),\ \log H=o(\log R)$，有 $C_R(b)\ge H^{1/3-o(1)}$。相反，[终点密度 (1)](density.md)说明在 W 下 $H$ 为充分小的固定常数时 $C_R(b)=1+o(1)$。每个 $r$ 对应的两种报告都有相同降精度核，因此 $C_R$ 不减。

## 从真自旋的读数到报告的梯度

由[厚壳估计 (1)](../speed/curvature.md)，在 $b/2$ 的精度可以构造有界 $V(s_D)$ 满足
$$
 \|V-PU\|_2\le\eta,\qquad
    \mathbb E|T(W_{b/2})-V|^2\lesssim(\Gamma_R/H)^{4/3},
              \qquad T(W_{b/2})=\mathbb E[V\mid W_{b/2}] .
$$
取独立标准高斯 $Z'$，写
$F(y)=\mathbb E_{Z'}T((y+Z')/\sqrt2)$。则 $F$ 光滑有界且
$$
   \|F(W_b)-PU\|_2\le\eta+o(1),\qquad
     \mathbb E\|\nabla F(W_b)\|^2\lesssim(\Gamma_R/H)^{4/3}.           \tag{2}
$$
确实第一式用 Jensen。给定 $s_D,W_b$，梯度是 $T((W_b+Z')/\sqrt2)-V$ 在 $Z'$ 的一次 Hermite 坐标上的内积向量，第二式用 Bessel 即得。

在普通纪录上 $\|PU\|_2\gtrsim1$，因为它的平方为与反射窗的协方差，且固定倍率的 $G\gtrsim a_R$。固定充分小 $\eta$ 后 $\mathbb E[U F(W_b)]\gtrsim1$。由[正测度分部积分 (3)](identity.md#双分量高斯报告)和 Cauchy–Schwarz，
$$
   1\lesssim
   b\left(\sum_{j\in D} g_j^2\int r_{j,b}^2\,dP_b\right)
                            \mathbb E\|\nabla F(W_b)\|^2 .
$$
由 $g_j\lesssim\sqrt{a_R}$、$|D|a_R\lesssim X_R$ 即证 (1)。

## 阈值所需的量

即使不使用厚壳估计，对任意 $b>0$ 和给定的 $V(s_D)$，只要 $\mathbb E[U T(W_{b/2})]\ge c_0>0$，同一论证给
$$
       \mathbb E\operatorname{Var}(V\mid W_{b/2})
                         \gtrsim_{c_0} [H C_R(b)]^{-1}.
$$
因此若试图把 (2) 中的 $\Gamma_R$ 压到固定常数，对大固定 $H$ 就必须允许 $C_R(b)$ 至少按 $H^{1/3}$ 增长。这个检验只使用平均磁响应，不使用后验协方差的最大特征值。未控制任意大固定 $H$ 时的 $C_R$，也未证明只要发生这种增长就能恢复 $PU$。
