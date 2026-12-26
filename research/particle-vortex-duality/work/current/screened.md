# 正场屏蔽在真实升温列上的传递

**条件定理，研究推导待复核。** 三维最近邻自由 XY，$\beta_c=\beta_\chi$。取 $Q_s=[-s,s]^3\cap\mathbb Z^3$，$v_s^2=s^{-3}\sum_{Q_s}G_{\beta_c}$。假设
$$
   v_r/v_s\le C(s/r)^{\Delta_*},\quad \Delta_*<1,\qquad
   T_s=s^3p_s,\quad
   h_{\beta_c}(r)\le C p_r,\quad
   c\le p_r/p_s\le C(s/r)^{d_0},\quad 0<d_0<2
       \quad(1\le r\le s).
$$
热预测 $h$ 及单位可取[自由盒单标及其幂包络](../thermal/unit.md)，小半径用固定正单位。假设临界标准柱曲率有一致界。

令 $A=Q_s,\ B=\partial Q_{8s}$，在 $Q_{6s}\setminus Q_{2s}$ 取任意纵场 $0\le w\le U/(s^3v_s)$，其中 $U$ 有限。记
$$
 F_{b,s}(w)=\log\frac{\Pr_{b,w}(A+,B+)}
                             {\Pr_{b,w}(A+)\Pr_{b,w}(B+)} .
$$
这是整格齐次逆温 $b$，加场 $w$ 后固定全零角的 Haar 密度比。固定 $L<\infty$，取 $0\le\beta_c-b\le L/T_R$ 且 $b>0$。则有某个 $\zeta>0$ 满足
$$
 \boxed{\quad
  0\le F_{b,s}(w)\le F_{\beta_c,s}(w)
                   + C_L(1+U)^2(s/R)^\zeta,\qquad 1\le s\le R .
       \quad}                                                       \tag{1}
$$
这是单侧估计。没有假定加场后混合压强随温度单调。

由此，若满足临界整格检验
$$
       \inf_{U<\infty}\limsup_{s\to\infty}
                   \inf_{w\ {\rm 如上}} F_{\beta_c,s}(w)=0 ,         \tag{2}
$$
则给定任意 $\epsilon>0$，存在 $U<\infty,\rho>0,s_0<\infty$，对每个
$$
                         s_0\le s\le\rho R
$$
均可选一份上述 $w$，使**自由盒 $Q_{10s}$** 内的 $F_{b,s}(w)\le\epsilon$，同时适用于所给整个升温区间。若使用 (2)，柱曲率假设已由[一次压强门槛](../../../ising-to-o-n/work/xy-cft/surface/warm.md)推出。这里不要求全格距收敛，分离热核也不必收敛。

## 一枚键附近的软磁场

可在边长 $N\ge100s$ 的齐次逆温 $b$ 环面上工作。写 $E_e=\cos\nabla_e\theta$，$\bar E_b$ 为无限体积自由态零场均值。若非负外场 $H$ 与一枚键 $e$ 相距至少 $s$，允许硬场，则
$$
       \left|\langle E_e\rangle_{H+w}-\bar E_b\right|
                            \le C_L(1+U)^2 p_s.                     \tag{3}
$$
只用 $w$ 的剂量上限。先不用 $w$，把与 $e^-$ 距离 $\ge s$ 的全部外界影响换成任意非负场或任意铁磁外图，保留半径 $s/2$ 内齐次规格。取 $l=\lfloor s/20\rfloor$，在 $\partial Q_l(e^-)$ 做预测。该层边缘由 $Q_{4l}$ 的零场自由边缘乘统一常数控制。
确实把外图接回，在观测层全零角时密度比最大。该处读数又由 $Q_{4l}$ 的外层全钉控制，按[钉扎密度上界 (2)](../thermal/increment.md#先加正项)及临界曲率上盖即可。于是在有外图下，给此层后 $\varepsilon=E_e-\bar E_b$ 的条件均值的一阶范数至多 $C h_b(l)\lesssim_L p_s$，用[当温热单标 (1)](../thermal/actual.md#当温热标)。一切小半径允许改用有界性。

由远至近加入 $w$，先把距 $e^-$ 至少 $s$ 的部分并入外图。加入 $x$ 处场时置 $r=1+|x-e^-|_\infty$。此时 $e^-$ 半径 $r/2$ 内仍无场，若 $r$ 有界直接用常数。对 $x$ 和 $e^-$ 各取半径 $\lfloor r/40\rfloor$ 的小盒，给定外部后两处独立。$x$ 处自旋的条件均值模一致至多
$$
           C v_r+\frac{CU}{s^3v_s}\sum_{Q_r} G_{\beta_c}
                       \le C(1+U)v_r .                             \tag{4}
$$
第一步按[任意角与全正比较](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)把小盒边界锁正，然后用[正纵场次可加](../../../ising-to-o-n/work/lee/response.md#正场与分离源)，全正边界一项用[临界一臂](../../../ising-to-o-n/work/continuity/arm.md#结论)，剩余软场一项用零场线性上界。第二步用磁尺度条件。

因此这一场位置的导数 $\operatorname{Cov}(\varepsilon,\cos\theta_x)$ 绝对值至多 $C_L(1+U)p_r v_r$，乘积项和两均值项分别用相同估计。对二进壳求和，改变量至多
$$
       C_L U(1+U)p_s
                  \sum_{j\ge0}2^{-j(3-d_0-\Delta_*)}.
$$
这给 (3)。证明没有要求任意稀有外角下热预测都很小。

## 对每枚键舍去较近的一端

把两组硬场先换为任意有限的非负纵场。于环面上以 $D_A,D_B$ 表加这组场后的值减去原值。混合压强沿齐次逆温的导数是
$$
                   \sum_e D_A D_B\langle E_e\rangle_w.
$$
对每条键都能选一个距离至少 $s$ 的端，例如 $B$。由 Ginibre，
$$
       D_A D_B\langle E_e\rangle_w
                  \ge -D_B\langle E_e\rangle_w
                  \ge -C_L(1+U)^2p_s.                              \tag{5}
$$
首步仅丢掉在已有 $A$ 场时增添 $B$ 的增量。第二步对有无 $B$ 的两项使用 (3)，消去相同的 $\bar E_b$。在 $[b,\beta_c]$ 上积分再取硬极限，得
$$
         F^{\rm per}_{b,s}(w)-F^{\rm per}_{\beta_c,s}(w)
               \le C_L (1+U)^2 (N/s)^3 (s/R)^{3-d_0}.
$$
该方向正好避免估计距硬边界一格的热响应。

取 $N\asymp M s$，$M$ 充分大。由[局部增量 (1)](../thermal/increment.md)，混合压强从环面到全格之差至多 $C M^{-\gamma}$，$\gamma>1/2$。只需比较有无 $B$ 时在 $w$ 上再加 $A$ 的两次局部增量，硬场强度不进常数。用的是分隔壳以内的无场曲率，减弱至当温仍可用临界界。取 $M$ 为 $(R/s)^{(3-d_0)/(3+\gamma)}$ 的充分大常数倍即得 (1)，$\zeta=\gamma(3-d_0)/(3+\gamma)$。压强非负仍由 Ginibre。

## 从整格到自由盒

在同一齐次 $b$ 下，沿任意 $s\to\infty$，整格的 $F_{b,s}(w)\to0$ 蕴涵 $Q_{10s}$ 自由盒内同样趋零。这里 $b$ 可以变化。说明[整格到自由盒的传递](../../../ising-to-o-n/work/xy-cft/winding/pressure.md)中常数的一致性。

* [零场边缘的反向一致可积性](../../../ising-to-o-n/work/xy-cft/smoothing/box.md#定理)沿这些列仍成立。其[面片移动](../../../ising-to-o-n/work/xy-cft/smoothing/pair.md#两张紧面片)只用齐次自由态的正转移、分离删边因子的一致界和全纯传播，后者用的是每一格的正收缩半群。固定形状的分离删边用当温柱界，补长面和余下棱带用临界的严格小接线幂，均由相位单调给出当温的同一上界。故在 $b$ 随尺度变化的反例列上，取正规族及最后送棱宽到零的证明不变。
* 在 $B$ 上给两边缘增权，公用的条件增权核除以自由盒真空均值后在 $[0,C]$ 内，且全格均值至少为一。上界是 $w$ 与 $B$ 的混合压强上界取指数，仍只用当温柱界。故全格加权均值趋零的有界非负函数，乘此增权核后在两张零场图上均值都趋零。取这个函数为 $1-\Pr_w(A+\mid B)/\Pr_w(A+\mid B+)$，它在两图中相同，增权后的均值就是 $1-e^{-F}$。

由反例列可见，给定 $\epsilon$，在充分大 $s$ 只须整格 $F$ 低于某一固定正门槛，门槛不依赖 $b$ 和场强。按 (2) 先取 $U$，再按 (1) 取 $\rho$，使两项之和小于此门槛。此后的 $s_0$ 只看这些选择。得所述同时结论。此处取得的自由盒检验用于[同号腿的硬端替换](../../../ising-to-o-n/work/xy-cft/winding/pressure.md#保留任意外部图的硬端替换)，无须在有内洞的自由环上另证同一估计。
