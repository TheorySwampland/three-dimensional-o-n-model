# 两份真正局部的非负能量

**研究推导，待复核。** 在自由 $\beta_\chi$ 的三维最近邻零场 XY 上，采用[正序二分](order.md)的嵌套矩形 $\bar U\subset W$、原格能量 $H$、物理能量 $H_R=RH$、压强余项 $p_R$。以下在整个原格 Hilbert 空间上取非负算子，并在一个固定原始带上控制全部输出。

## 格点定理

存在常数 $a,\zeta,b>0$，使得有真实有界自伴算子 $T_R,S_R$ 分别支在 $W,U^c$ 上，满足
$$
 \boxed{\begin{gathered}
     0\le T_R,S_R\le C R,\qquad
     \|(T_R+S_R-H_R-b p_R)P_a\|\le e^{-cR^\zeta},\\
     \|T_R(H_R+p_R)^{-1}\|+\|S_R(H_R+p_R)^{-1}\|\le C,\qquad
                    P_a=\mathbf1_{\{H\le a\}} .
 \end{gathered}}                                                     \tag{1}
$$
还可取某个固定 $\nu<1$ 任意接近一，使对每一固定 $k\ge0$，
$$
   \|P_a\,\operatorname{ad}_{H_R}^k(T_R)\,
                           P_a(H_R+p_R)^{-1}\|
                \le C^{k+1}(k!)^{1/\nu}+o_k(1),                     \tag{2}
$$
$S_R$ 也一样；交换子按两端限带的形式读取。常数 $b p_R$ 为整个加法的平移，允许分配给两份局部算子的单位元。并未声称可以使两份都湮灭真空。

## 正带中的平滑

在 $U,W$ 之间的两矩形上先取[正序二分 (1)](order.md#结论)，两份分别加同一个充分大的固定倍数 $p_R$。用一份非负实 Gevrey 阶 $1/\nu$ 时间窗在充分短的固定物理时间段平滑，窗积分为一。取 $\nu$ 大于该二分的 $\sigma$ 且大于 $1/2$。以 $Q=\mathbf1_{\{H_R<\lfloor d R\rfloor\}}$ 限在所给的固定原始能带内，得到 $K_1,K_2$。它们在 $Q$ 上有
$$
   p_R Q\le K_j\le Q(H_R+C p_R)Q,\qquad
        \|K_1+K_2-Q(H_R+b p_R)Q\|\le e^{-R^\sigma}.                \tag{3}
$$
在 $1-Q$ 上均补 $p_R$ 倍恒等。记单位物理能量格为 $E_i$，由[局部演化的带估计 (4)](flow.md#平滑与能量转移)有
$$
     \|E_i K_j E_l\|
           \le C\,(p_R+\max(i,l))e^{-c|i-l|^\nu},\qquad
                                  \|K_j\|\le C R.                    \tag{4}
$$
(4) 直接给出 $\|K_j(H_R+p_R)^{-1}\|\le C$，因为 $p_R\ge1$，各格相除后至多多出 $1+|i-l|$。同样乘 $O((1+|i-l|)^k)$ 后行列求和给 (2)。

用[把生成元本身放进矩形](flow.md#把生成元本身放进矩形)，可在两侧得到 $L_j$，分别支于 $W,U^c$，满足
$$
            \|L_j\|\le e^{C R^\sigma},\qquad
            \|(L_j-K_j)P_{a_0}\|\le C e^{-cR^\sigma}
                                                                      \tag{5}
$$
对某个 $0<a_0<d$。两处均可由[严格矩形分隔](duality.md#矩形)及[联合交换的核提升](toeplitz.md#次指数的幂次)使用任意辅助。外侧强实现用整个补因子与内矩形互为对易代数。此步只是先得到自伴的 $L_j$，全谱正性还需要下节。

## Chebyshev 递推只在低能侧进行

固定一份，略去下标。取 $B=C_2 R$ 使 $K\le B$，令
$$
    X=\frac{2K-B-p_R}{B-p_R},\qquad
    Y=\frac{2L-B-p_R}{B-p_R},\qquad
    F=\mathbf1_{\{L<0\}\cup\{L>2B\}} .
$$
则 $\|X\|\le1$，而 $F$ 上 $|Y|\ge1+c/R$。记第一、第二类 Chebyshev 多项式为 $\mathcal T_n,\mathcal U_n$。令 $P_0=P_{a_0}$，$P_1=P_{a_0/2}$。对 $0\le n\le m=\lfloor c_0R^\nu\rfloor$，取 $c_0$ 足够小，有
$$
             \|(1-P_0)\mathcal T_n(X)P_1\|\le C e^{-c'R^\nu}.        \tag{6}
$$
由 (4)，以 $e^{c|i-l|^\nu/2}$ 加权的分块行和、列和对 $X$ 有一致界（在 $Q$ 上 $\max(i,l)\le dR$，其余部分是常数）。此类加权行列界在乘法下次乘，故 $\mathcal T_n(X)$ 的对应界至多 $C_3^{n+1}$。两个投影之间的能量间隔至少 $a_0 R/2$，故得 (6)，同样适用于 $X\mathcal T_n(X)$。

设 $A_n=P_0\mathcal T_n(X)P_1$。由 (5)、(6) 得
$$
   A_0=P_1,\quad A_1=Y A_0+D_1,\qquad
           A_{n+1}=2Y A_n-A_{n-1}+D_{n+1},\qquad
                \|D_j\|\le C e^{-c''R^\sigma}.
$$
确实只需估计
$(P_0 X-X P_0)\mathcal T_n(X)P_1$
及 $(X-Y)P_0\mathcal T_n(X)P_1$。前者用 (6) 和含 $X$ 的版本，后者用 (5)。不会出现 $Y(1-P_0)$ 的范数。于是
$$
    A_m=\mathcal T_m(Y)P_1+\sum_{j=1}^m\mathcal U_{m-j}(Y)D_j .
$$
只在 $F$ 上乘 $\mathcal T_m(Y)^{-1}$。对 $|x|\ge1+c/R$，写 $|x|=\cosh u$，有 $u\ge c'/\sqrt R$，从而
$$
   |\mathcal T_m(x)|^{-1}\le 2e^{-c'm/\sqrt R},\qquad
   \left|\frac{\mathcal U_{m-j}(x)}{\mathcal T_m(x)}\right|
       \le 2m .
$$
后式由 $\sinh((m-j+1)u)/\sinh u$ 的等比和直接得到。即使 $L$ 的范数很大，上界也不变。由 $\|A_m\|\le1$ 有
$$
                  \|F P_1\|\le C e^{-c_4R^\zeta},
                  \qquad \zeta=\min(\nu-1/2,\sigma)>0.              \tag{7}
$$

## 高低两端同时截取

在真实局部因子内取 $L_+=\max(0,\min(L,2B))$。取 $P_2=P_{a_0/4}$。由 (4)、(5)、(7)，
$$
   \|F L P_2\|
      \le \|(L-K)P_2\|+\|F P_1\|\,\|K\|
                         +\|(1-P_1)K P_2\|
      \le C e^{-c_5R^\zeta}.
$$
因 $|L_+-L|\le |F L|$，遂有
$\|(L_+-K)P_2\|\le C e^{-c_6 R^\zeta}$。
对两份各作一次即得 (1) 的第一行。第二行在 $P_2$ 上由 (4) 取得，在其余输入上直接用 $\|L_+\|\le2B$。最后 $P_2$ 上每一固定次交换子的差至多付 $(2a_0 R)^k$，仍趋于零，故得 (2)。

同一对算子的实时间酉保留[同一矩形内的局部时间实现](flow.md#结论)，只须把输入带再缩小固定比例，误差指数幂改成 $\zeta$。事实上仍可用 (4) 计算能量矩及伸缩指数尾，最后 Duhamel 比较已只付线性范数。取 $p_R$ 有界的列时，(1) 也可把两份能量在固定物理能量单位下使用。
