# 带号振幅窗的预测差在报告时段内的振荡

**研究推导，待复核。** 加强[近处报告的互信息估计](hidden.md)。下面不用该文中需要正窗的式 (6)，改在给定全部隐藏值的报告创新中估计预测差的运动。由此允许任意实系数，且得到双向和极大值版本。

## 结论

取[相同的信号、隐藏读数和报告时段](hidden.md#设定和结论)。写
$$
 M_s(U)=\mathbb E[U\mid H,\mathcal Y_s]-\mathbb E[U\mid\mathcal Y_s],
 \qquad
 \Delta=I(H;\mathcal Y_v\mid\mathcal Y_u).
$$
对 $U=b_0+\sum_j w_j q_j$，各 $w_j\in\mathbb R$。记
$$
   c_{m,s}(U)=\operatorname{Cov}(U,X_s\mid H,\mathcal Y_s),\qquad
   c_{0,s}(U)=\operatorname{Cov}(U,X_s\mid\mathcal Y_s).
$$
任取 $0<\delta<1/2$，存在有限 $p=p(\delta)$ 使
$$
\boxed{\begin{aligned}
   &\left\|\sup_{u\le s\le v}|M_s(U)-M_u(U)|\right\|_2\\
   &\quad+\left(\int_u^v\mathbb E\big[
          \lambda_s |c_{m,s}(U)-c_{0,s}(U)|^2\big]ds\right)^{1/2}
              \le C_\delta\|U\|_p\,\Delta^{1/2-\delta}.
\end{aligned}}                                                       \tag{1}
$$
因此 $\sqrt{Q_s(U)}=\|M_s(U)\|_2$ 在同一时段内的任意两时刻相差也至多是右侧的常数倍。所有矩按真实联合律计算，不要求给定报告后的条件矩有一致上界。

## 创新系数

由齐次性设 $\|U\|_p=1$。只需 $0<\Delta\le1$，端点 $\Delta=0$ 可在以下估计中令 $t\downarrow0$，$\Delta>1$ 则由 Doob 和[报告创新估计 (5)](hidden.md#隐藏序列上的协方差增量)直接成立。

取 $r,k\ge1/\delta$，$k$ 为整数，$p\ge\max(2kr,2k r',2(k+1),4)$，其中 $r'$ 与 $r$ 共轭。固定 $s$ 省略时间下标。由[有界 Fourier 测试 (13)](hidden.md#无序对中的有界-fourier-测试)，对 $A=T_t(U)$ 有
$$
   \int_u^v\mathbb E\left[
        \lambda_s\sum_i E_{i-1}|c_i(A)-E_{i-1}c_i(A)|^2\right]ds
           \le C_{k,r}[t^{2k}+t^{-2}\Delta^{1-1/r}].
$$
该式只用 $U^++U^-$ 可由逐点无序对读出，允许各系数有符号。以 $M_i(A)=E_i c_m(A)$ 表固定 $s$ 时隐藏方向的鞅。上式左端若改成 $M_i(A)$ 的增量平方和，至多再乘二并加 $C_k t^{-2}\Delta$，由[式 (7)](hidden.md#隐藏序列上的协方差增量)及 $\|A\|_\infty\le C_k/t$ 得到。该式也控制 $c_0(A)-M_0(A)$ 的平方积分。由鞅正交性，
$$
      \int_u^v\mathbb E[\lambda_s |c_m(A)-c_0(A)|^2]\,ds
                    \le C_{k,r}[t^{2k}+t^{-2}\Delta^{1-1/r}].
$$

由同页 (11)，$\|A-U\|_2\le C_k t^k$。给定全部 $H$ 或不给出 $H$，各自的报告创新等距皆给
$\int_u^v\mathbb E[\lambda_s|c_i(A-U)|^2]\,ds\le\|A-U\|_2^2$，其中 $i=m,0$。于是取 $t=\Delta^{\delta/2}$ 给出 (1) 第二项。

## 报告中的运动

记 $x_i=E_i X_s$。给定全部 $H$，创新布朗运动记为 $W^H$，即
$dW^H=dY_s-\sqrt{\lambda_s}\,x_m ds$。两个预测鞅用各自的创新展开，相减得
$$
   d M_s(U)=\sqrt{\lambda_s}\,[c_m(U)-c_0(U)]\,dW^H
                          -\lambda_s c_0(U)(x_m-x_0)\,ds.
$$
随机积分由上一节和 Doob 给出所需界。置
$$
        Z=\int_u^v \lambda_s |c_0(U)|^2\,ds.
$$
由不给出隐藏资料的报告创新和 Burkholder–Davis–Gundy，$\|Z\|_r\le C_r$。在 $Z\le\Delta^{-2\delta}$ 上，漂移全变差平方至多为
$\Delta^{-2\delta}\int_u^v\lambda_s |x_m-x_0|^2 ds$，期望至多 $2\Delta^{1-2\delta}$。在其余部分，直接用 $\sup_s|M_s(U)|$ 的四阶界，由两个预测鞅各自的 Doob 不等式即得。该部分对振荡平方期望的贡献至多 $C_r\Delta^{r\delta}$。因为 $r\delta\ge1$，这就证明 (1)。

若 $H$ 为可数列，先对其有限前缀使用上述证明。给定全前缀的条件预测随前缀增大在每个固定时刻二阶收敛，对任意有限时间网格取极大值，再取稠密网格。第二项在几乎处处时刻由条件期望收敛及 Fatou 即得。
