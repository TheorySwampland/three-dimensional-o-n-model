# 在最高矩的反例窗口上，完整物理速度严格小于半阶

**研究推导，待复核。** 取[代数衰减时间权的峰](envelope.md#结论)及其 $d,\delta,\beta$，$\ell=\log b$ 为报告步长。仍写 $\gamma=\rho/2$。缩小固定 $\delta$ 保证 $\delta<\min(1/4,\beta-\gamma)$。这里 $\beta>\gamma$，包括 $N=1,\rho=2$。

## 结论

在 (1) 的同一列上，取 $\kappa=\delta/30$。对[完整物理速度](../extended/matrix.md#结论)的共同包络，选定足够小的固定 $\nu$ 和相应的深度尾，
$$
 \boxed{\qquad
         \sup_{|t-t_i|\le\ell d^{-\delta}/5}
                           (H_\nu(t)+\sigma(t))
                                     \le C d^{\gamma+\kappa}.
        \qquad}                                                     \tag{1}
$$
$\nu$ 还可以在以后有限表固定后取小。相应的 $d,\delta$ 和峰列无需重选。尤其局部制备从近负半阶读出非零正底时，真实速度已经比其高度倒数小一个固定幂。

在稍大的半宽 $\ell d^{-\delta}/3$ 内，先有
$$
                   a=H_\nu+\sigma\le C_\eta d^{\gamma-\eta}        \tag{2}
$$
对任一预定小 $\eta>0$。每一处各在所需固定倍对数段使用同一份局部参照，[高阶一步及根距离](envelope.md#时间上盖)给上盖 $d^{1-o(1)}$，且磁步为 $O(d^\beta)$。故完全按[正斜率排除大速度](velocity.md#真实速度)处理即可。时间和深度的指数尾皆小于任意预定幂。本页取 $\eta<\delta/1000$。

## 将速度矩阵固定在一个时刻

取半宽 $\ell d^{-\delta}/4$ 内任一报告时刻 $t$，置 $T=d^{-\delta/3}$，$S=d^{-\delta/12}$。在 $|u|\le T$，由 $D_*$ 对称且 $\|D_*'\|\le C a$，有
$$
        v'(t+u)=-D_*(t)v(t+u)+E(u),\qquad
           \|E\|_\infty\le C T d^{2\gamma-2\eta}.
$$
在固定矩阵的正交本征基内，以 $d^{\delta/6}$ 分两部分。

* 绝对值至少是门槛的正本征值从 $-T$ 积到当前，负本征值从 $T$ 积回来。在 $|u|\le S$ 两类分量的和均至多
$$
   C d^{\gamma-\eta}\exp(-d^{\delta/6}(T-S))
                       + C d^{-\delta/6} T d^{2\gamma-2\eta}.
$$
* 余下部分在 $[0,S]$ 内的变化至多
$$
     C S\big(d^{\delta/6+\gamma-\eta}+T d^{2\gamma-2\eta}\big).
$$

两式都为 $o(d^{\gamma+\kappa})$。所以
$$
       \sup_{0\le u\le S}|v(t+u)-v(t)|=o(d^{\gamma+\kappa}).        \tag{3}
$$
这是一个绝对误差界，既不用固定时刻矩阵的逆，也不要求运动中各份本征空间保持同一方向。

## 利用正向实际坐标的长度

若在上述报告时刻有 $w=a(t)\ge d^{\gamma+\kappa}$ 的反例列，则 $|v(t)|\asymp w$，由 (3) 在整段 $[0,S]$ 上 $a(t+u)\asymp w$。取子列使 $v(t)/w\to v_*\ne0$。因 $\beta>\gamma+\kappa$，正如[磁实步的使用](velocity.md#真实速度)，$v_*$ 的磁部分为零。因此有正底轨道的单位对称和 $e_O$ 使 $\langle e_O,v_*\rangle\ne0$。

按[正斜率 (1)](../extended/slope.md#结论)，同一份正坐标 $\mathfrak r_{+,O}$ 沿该段的变化为
$$
          S w\left(c_{+,O}\langle e_O,v_*\rangle+o(1)\right),
                         \qquad c_{+,O}>0 .
$$
小量在整段一致，因任取段内时刻仍趋于 $Q$，(3) 使归一速度有同一极限。另一方面两端由[实际读数与全纯读数 (1)](../extended/scalar.md#结论)及[正向上盖](forward.md#要取的坐标)，变化至多 $C w+C_\eta d^{\gamma-\eta}$。在非报告时刻也可按同页固定偏移使用，或把 $S$ 取整到 $\ell$ 的倍数。此界是 $o(S w)$，因为 $\kappa+\eta<\delta/12$。矛盾。于是全部报告时刻皆有所求上盖，实时间由包络在固定距离上的可比性得到。

在[高度下限](floor.md)及[两种制备](block.md#对真实列和换算的结论)中，半阶本身来自实际偏置，不能只把速度替成 (1) 就去掉它。
