# 相消散度对平移通量的首阶漂移为零

**条件推导，待复核。** 取[两份固定模板](dilation.md)，$\chi$ 为单位球内一、半径二以外零的光滑径向函数。令 $V_{ii}=U_{ii}$，$V_{ij}=cU_{ij}$（$i\ne j$），$Y_j=\sum_i\nabla_i V_{ij}$，$c>0$。定义标量
$$
 \begin{aligned}
       P_r(c)&=\lambda^\partial\left(
               \left(\sum_{x,i}\nabla_i\chi(x/r)\,V_{ij}(x)s_0\right)_j
                              \right),\\
       B_r(c)&=\lambda\left(
               \sum_{x,i,j}\nabla_i(\chi(x/r)x_j)V_{ij}(x)s_0\right).
 \end{aligned}                                                       \tag{1}
$$
格差对整份括号以格步为一计算。两种磁定标分别见[一阶矩](dipole.md)和[零阶矩](magnetic.md)。在 $c$ 随 $r$ 变化时也有
$$
 \begin{aligned}
      P_r(c)&=-\tfrac15(2w_D(r)+3c w_F(r))
                               +o(w_D(r)+c w_F(r)),\\
      B_r(c)&=-\tfrac\Delta5(2w_D(r)+3c w_F(r))
                               +o(w_D(r)+c w_F(r)).
 \end{aligned}                                                       \tag{2}
$$

现在假设有[双向纪录](exact.md)，取该处 $n=n_k,c=c_n,u=u_k,W,c_*$。则对每个固定 $b>0$，
$$
 \boxed{\quad
         \frac{P_{bn}(c)-P_n(c)}u\longrightarrow0,\qquad
         \frac{B_{bn}(c)-B_n(c)}u
                  \longrightarrow\frac{8\pi}{5} c_* \log b .
 \quad}                                                             \tag{3}
$$
这里尺度只进入光滑窗，不必取整。因 $u=o(w_D(n))$，第一行的差是比 (2) 和慢变性本身严格更细的结论。尚未证明全部尺度上的漂移可和。

## 固定距离的计算

第二份 (2) 已在[径向和立方读数](dilation.md#径向和立方四次各测一项)取得。先分别固定对角和非对角部分。对 $P_r$ 的每份局部向量，在半径 $C_0r$ 的 $m$ 至多为 $C_\chi w_A(r) z(r)/r$。证明与[通量的单磁读数](dilation.md#单磁系数如何读出通量)一样，仅在格差上另有 $1/r$。于是用[一阶矩定标 (1)](dipole.md)可把 $\lambda^\partial$ 换成 $Mr$ 处的远腿比，除以 $w_A(r)$ 后误差为 $O(M^{-\eta})$。先固定 $M$ 令 $r\to\infty$，再令 $M\to\infty$。

以 $j=1$ 为读数轴，$x=\rho\omega$。记 $R_{ij}(x,M)$ 为
$\langle T_{ij}(x)\Phi^1(0)\Phi^1(M e_j)\rangle/
 \langle\Phi^1(0)\Phi^1(M e_j)\rangle$。
按[标准应力的三点](../stress/diagonal.md#非零性与-ward)，展开得
$$
 \begin{aligned}
 R_{ij}(x,M)=-\frac{3\Delta}{8\pi}\left[
   \frac{\omega_i\omega_j-\delta_{ij}/3}{\rho^3}
   +\frac{\omega_i(1+\omega_j^2)}{M\rho^2}
   +O(M^{-2})\right].
 \end{aligned}                                                       \tag{4}
$$
这里 $j$ 不求和，误差在远离原点的固定紧壳上一致。$M^0$ 项按中心反演消去。用 $n h(n)/g(n)\to2\Delta$ 及 $U$ 自带负号，对角部分的积分为
$$
       \frac3{16\pi}\int_0^\infty \chi'(\rho)\,d\rho
                    \int_{S^2}\omega_j^2(1+\omega_j^2)\,d\omega
                         =-\frac25 .
$$
全体之和为 $-1$，即得 (2)。

## 只在余项单位下取尺度差

格点分部积分给
$$
 \begin{aligned}
   P_{bn}(c)-P_n(c)
       &=-\lambda^\partial\left(
          \left(\sum_x f(x/n)Y_j(x)s_0\right)_j\right),\\
   B_{bn}(c)-B_n(c)
       &=-\lambda\left(\sum_{x,j}f(x/n)x_jY_j(x)s_0\right),\\
   f(y)&=\chi(y/b)-\chi(y).
 \end{aligned}
$$
此处 $f$ 支于固定紧壳。由[双向纪录的全部比例界](exact.md)，换成两处内核预测后，两份局部读数的 $m_{C_b n}$ 分别至多 $C_b u z(n)/n$ 与 $C_b u z(n)$。因而除以 $u$ 后，两份都可先用 $Mn$ 远腿，误差在 $M\to\infty$ 时一致消失。注意这里并未将 (2) 的两个误差各自除以 $u$。

据[双向纪录三点 (2)](exact.md#相同两腿能测到的部分)，第二个极限正是
$$
             -c_*\int f(\rho)\frac{d\rho}{\rho}
                        \int_{S^2}\Big(\sum_j\omega_j^4-1\Big)d\omega
                  =\frac{8\pi}{5}c_*\log b .
$$
第一项要取 $W_j$ 配对中 $1/M$ 的系数，零阶同样因反演消去。在两磁腿上 $W_j$ 为 $\partial_j T_{jj}$ 与某个三能量标量的 $\partial_j E$ 的组合。由 (4)，前者的一阶项是常数乘
$$
       \partial_j\big(\rho^{-2}\omega_j(1+\omega_j^2)\big)
                           =\rho^{-3}(1-5\omega_j^4),
$$
后者由标量三点给常数乘
$$
             \partial_j(\rho^{-2}\omega_j)
                           =\rho^{-3}(1-3\omega_j^2).
$$
两者球平均各自为零。故无需用到两种系数的比值就有 (3) 第一项。亦可在 (3) 左端把 $P_{bn}(c)$、$B_{bn}(c)$ 的 $c$ 单独换成 $c_{\lfloor bn\rfloor}$，因为[相消参数的比例差 (1)](exact.md)乘非对角通量后为 $o(u)$。
