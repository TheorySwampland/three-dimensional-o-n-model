# 格距依赖的能差截断给局部荷指数误差

**原格引理，研究推导待复核。** 三维最近邻零场自由 XY，$0<b\le\beta_\chi$。用[固定格点能带的局部荷](../thermal/discrete.md)全部几何、压缩和算子约定，将其中的格点距离 $R$ 改写为 $D$。存在 $\lambda,c,\gamma>0$，对所有充分大 $D$ 可以取实偶非负光滑截止 $\phi_D,\psi_D,\zeta_D$，模至多一，在各自固定的零点邻域等于一，支撑分别在 $(-1,1)$ 和后两份的 $(-\lambda/16,\lambda/16)$ 中，使
$$
 \boxed{\begin{aligned}
    \|P_\lambda([\alpha_t(Q_{\phi_D}),A]-q A)P_\lambda\|
          &\le C e^{-\gamma D}\|A\|, && |t|\le cD ,\\
    \|([\alpha_t(Q_{\psi_D}),A_{\zeta_D}]-q A_{\zeta_D})P_{\lambda/2}\|
          &\le C e^{-\gamma D}\|A\|, && |t|\le cD/3 .
 \end{aligned}}                                                           \tag{1}
$$
这里 $\alpha$ 仍用格步一。每个固定阶导数一致有界。还可预给任一固定 $\epsilon>0$，要求 $\psi_D,\zeta_D$ 及
$$
                   g_D(\omega)=-(\omega/2)\coth(\omega/2)\psi_D(\omega)
$$
的逆 Fourier 核在 $|t|>\epsilon D$ 上的一阶绝对积分至多 $C_\epsilon e^{-\gamma_\epsilon D}$。这不要求一枚固定紧支截止有指数 Fourier 尾。

## 有限阶导数

先选一枚实偶光滑紧支底窗，在所需零点邻域稍大处为一，在支撑限内留固定宽度 $\rho>0$，取值于 $[0,1]$。将它和 $J$ 份支在 $[-\rho/J,\rho/J]$ 的均匀概率卷积，$\rho$ 也小于前一余量。所得 $u_J$ 有
$$
     \|\partial^l u_J\|_\infty\le(C J)^l\quad (0\le l\le J).
$$
每个微分给一份均匀概率，使用导数测度的总变差。固定阶另可全给底窗，故有共同上界。乘以固定解析因子时，仍有 $C(C J)^l$ 的估计，直接用 Leibniz 和 $l!\le J^l$。取 $J=\lfloor c_1 D\rfloor$，在 $|t|>\epsilon D$ 时作 $J$ 次分部积分，得 $C(CJ/|t|)^J$。先取 $c_1$ 充分小就给所需尾积分。总一阶绝对积分用固定两次微分上盖。

## 局部荷的全区间多项式逼近

仅需在[该文 (7)–(8)](../thermal/discrete.md#只剩远处的梯度流)把一阶范数的任意幂误差换成指数误差。具体取 $m$ 为 $D$ 的充分小固定倍数的整数部，用上述底窗构造 $\phi_D=u_J$，$J=\lfloor\eta m\rfloor$。取 $r>0$ 固定充分小，考察 $0<x\le e^r$ 上
$$
       p_t(x)=\tfrac i2\big(e^{it\log x}\phi_D(\log x)-1\big)
                                   \frac{x+1}{x-1}
$$
和将 $\log x$ 反号的另一份函数，后一份的双曲余切也反号。两者在 $x=0$ 都按有理式延拓。设 $x=e^r(1+\cos\theta)/2$。当 $|t|\le J$ 时，其关于 $\theta$ 的 $l$ 阶导数上界为
$$
                      C(1+|t|)(C J)^l,\qquad 0\le l\le J .                 \tag{2}
$$
事实上 $x=0$ 附近只用有理式。$x=1$ 附近用 $\phi_D=1$，把差商换为 $\log x/(x-1)$ 乘 $it\int_0^1 e^{iut\log x}\,du$。在余下的紧区间用一般乘积。说明复合的常数不积累。内函数实解析，在各小区间有统一 Taylor 系数界 $C^{l+1}$。外函数 $u_J$ 或实轴上的 $e^{it z}$ 的 $j$ 阶导数至多 $(CJ)^j$。第 $l$ 阶链式法则除 $l!$ 后，内函数非恒项的 $j$ 重乘积系数至多 $C^{l+j}\binom{l-1}{j-1}$，另乘 $(CJ)^j/j!$。以 $l!/j!\le J^{l-j}$ 求和就得 (2)。

因此 $|h|>m$ 的 Fourier 系数模至多 $C(1+J)(C J/|h|)^J$。按偶性截到 $m$ 次得到 $x$ 的 Chebyshev 多项式，取 $\eta$ 充分小，连同 $x$ 的一阶导数，尾和至多 $C e^{-c_2 m}$，导数只付 $C h^2$。截断多项式幂基系数和至多 $C_3^m$。再按[低能 Taylor 拼接](../../../ising-to-o-n/work/ising-iii/cutoff.md#兼顾全谱误差及低能-taylor-系数的多项式)，在一处匹配 $k=\lfloor c_4 m\rfloor$ 阶系数。该步骤本来就是指数精度，固定复盘内解析芽不随截止变化，只须再次限制 $|t|/m$ 到充分小的固定区间。得到原 (8) 所需的两个多项式，次数、系数上盖和精确相合阶数不变，全区间一阶范数误差为 $C e^{-c_5 m}$。

## 撤去能带之外的空白

余下步骤按[原格局部荷的撤空带论证](../thermal/discrete.md#在整层撤去外能量)。几何消去在固定能带压缩后仍是指数误差，用的只是 $C_3^m$ 型系数上界、次数和相合阶数。可先定上述各常数，再定 $m/D$ 充分小、$\lambda$ 充分小和最后的 $c$，使 $\phi_D=1$ 于 $[-2\lambda,2\lambda]$。谱误差按一阶范数先压缩，不乘撤空带的费用。相加只多付空间梯度系数绝对和 $O(D)$。这证明第一式。

最后另选上述卷积的 $\psi_D,\zeta_D$，令尾积分同时适用于 $\min(\epsilon,c/3)$。实时间卷积中用 $\phi_D\psi_D=\psi_D$，两个转移支撑保证从 $P_{\lambda/2}$ 出发全部落入 $P_\lambda$，长时间尾只付 $O(D^2)$ 及指数小量。因此第二式也成立。
