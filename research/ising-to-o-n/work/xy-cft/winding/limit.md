# 连续磁迹二次型不能在许多尺度中逼近零

**条件定理，研究推导待复核。** 在[单尺度反演](scale.md)的 W 及 $\liminf_n\mathcal T_n<\infty$ 下，任一有限坐标方窗或单个立方体全表面上的对称二次系数有
$$
       \boxed{\quad c N_\infty(f)^2
                 \le E|F_\infty(f)|^2\le C N_\infty(f)^2 .\quad}     \tag{1}
$$
先取任意有限阶梯表，再按独立二腿范数延拓。常数不依赖方窗或立方体的边长。此处不假设共形性。要点是在每个指定的尺度，都可按**该尺度**选一列格距取得反演。下述局部化使这种选择足够。

## 在对数尺度上截取一段

用[六面尺度坐标](haar.md)中的连续 Haar 坐标 $v$，记
$$
         \mathbb M=2\mathbb A+\mathbb U,\qquad
                     \mathbb U=\sum_l\mathbb U_l .
$$
其二次型非负，等于所求的真实磁迹方差。按[尺度估计 (1)](haar.md#结论)，$\mathbb A\asymp I$ 且 $\mathbb M$ 有界，已得 (1) 上界。对 $(i,j)$ 用指标 $q=\max(i,j)$ 分块，块投影记为 $P_q$。则
$$
                   \|P_q\mathbb M P_{q'}\|\le C 2^{-\lambda |q-q'|}.
                                                                    \tag{2}
$$
确实在原二元指标上按行列和合并，$\mathbb A$ 给出两个指标差的指数衰减；$\mathbb U_l$ 对所有 $l$ 求和同样有此衰减。这一合并不付同一 $q$ 对应的指标数。

若 (1) 下界失败，任给大整数 $J$ 可取对称 $\|v\|=1$ 且 $\langle v,\mathbb M v\rangle\le J^{-2}$。取光滑紧支实函数 $\rho$ 于 $(-1,1)$，平方积分一，令
$$
                     D_t=\sum_q \rho((q-t)/J) P_q .
$$
有 $\int\|D_t v\|^2dt/J=1$。在方差中，$(q,q')$ 项乘以 $\rho$ 与平移 $(q-q')/J$ 后自身的内积。它与一的差至多 $C |q-q'|^2/J^2$，由 (2) 及行列和，
$$
              \int\langle D_t v,\mathbb M D_t v\rangle\,dt/J
                             \le C J^{-2}.
$$
因此存在范数一的对称表 $w$，只用某段至多 $2J+2$ 个相邻 $q$，且
$$
                              \langle w,\mathbb M w\rangle\le C' J^{-2}.
                                                                    \tag{3}
$$
对应的实际系数 $g$ 是有限阶梯表，$N_\infty(g)\asymp1$。

## 保留分离组

先以固定小 $\delta>0$ 去掉四点核中相对直径的最短距不超过 $\delta$ 的部分，在 $2\delta$ 以前平滑过渡。被删项在坐标 $v$ 上的范数由[近部估计](haar.md#四点核)至多 $C\delta^\lambda$。取 $\delta$ 使这个数小于 $\mathbb A$ 统一下界的四分之一。再把余下各档直径 $l$ 限在 (3) 的尺度段两侧各放宽 $C_0$ 档的区间内。被删的绝对二次型至多 $C2^{-c C_0}$。确实用[尺度估计 (1)](haar.md#结论)，至少一个 Haar 指标取到所选段中的 $q$，与段外 $l$ 有相应间隔。对四个指标和直径用几何级数及行列和即可。固定充分大 $C_0$，余下有至多 $C J$ 个直径档，由 (3) 必有
$$
                    c_*>0,\qquad
                    c_*\le\sum_{l\ \mathrm{保留}}
                         |\langle w,\mathbb U_{l,\mathrm{sep}} w\rangle| .
                                                                    \tag{4}
$$

对任一保留的直径 $l$，有
$$
              |\langle w,\mathbb U_{l,\mathrm{sep}} w\rangle|
                                          \le C_\delta S_l(g)^2 .   \tag{5}
$$
具体地，将第一点切到边长 $O(l)$、中心 $z\in l\mathbb Z^3$ 的光滑小盒，所有点仍在其固定倍数扩大内。除以 $l^{-2p}$ 后的余核在各个位置有一致的缩放光滑界。四份三维位置同时作 Fourier 级数，按频标长度有任意固定幂快降。前后各一对补回平滑截断，在原支撑上为一，保证两位置仍相距至少 $c_\delta l$。每侧至多十六阶的测试费用为频标长度加一的十六次幂。选快降次数足够大后，按[单尺度测试的定义](scale.md#结论)分两侧对 $z$ 用 Cauchy 即得。这里的 $b,B$ 可依赖 $\delta$，不依赖 $J$。

## 每次只用一根长度

对每一项分别用[反演 (1)](scale.md#结论)，$\epsilon=J^{-1/6}$。因 (3)，(4) 右侧至多
$$
                  C_\delta J(\epsilon^{-4}J^{-2}+\epsilon^8)
                                     =O_\delta(J^{-1/3}).
$$
与 (4) 矛盾，证毕。这里使用二阶对数尺度截断误差 $J^{-2}$，仅以硬截断取得 $J^{-1}$ 不能与 $O(J)$ 个不同直径的逐项估计合用。
