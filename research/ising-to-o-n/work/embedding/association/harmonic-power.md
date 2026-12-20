# 多荷估计中的距离幂与同时正规尺度

取三维最近邻 XY 零场自由态，$\beta_\chi\le\beta\le\beta_m$。本页使用[同侧比较与背景递推](harmonic-array.md)的 $K_q(x),k_q(r),c(P),N_\theta(P)$。用 $|x|=|x|_\infty$。这里的幂控制允许位置间距之比任意大。常数和幂都可以依赖整个有限荷表，暂不要求它们随插入数线性增长。

## 一组尺度同时处理所有固定荷

给定 $\delta>0$，可取一组二进指标 $\mathcal I\subset\mathbb N$，其补集上密度至多 $\delta$，对每个固定正整数 $m$ 有 $A_m<\infty$，使 $R=2^j,\ j\in\mathcal I$ 时
$$
  (1+r/R)^{-A_m}\le \frac{k_m(r)}{k_m(R)}
                         \le (1+R/r)^{A_m}\qquad (r\in\mathbb N,\ r\ge1).
                                                                    \tag{1}
$$
$A_m$ 可取 $C_\beta(1+m)^4(1+\delta^{-1})$。特别，对任何正上密度的指标集，选择更小的 $\delta$ 后可以在它和 $\mathcal I$ 的交集里取趋向无穷的子列。

先说明幂次下界。把 $m$ 个相同的单位差荷补零至下一个二次幂，逐层用[乘积下界](../../infrared/charged.md#证明)的推论 $c(P+Q)\ge c(P)^2c(Q)^2$。得到 $k_m(r)\ge g(r)^{2m^2}$。由[普通二点的下界](../../infrared/scale.md#结论与临界点)和[闭温区扩展](../../infrared/sharpness/extension.md)，可取
$$
         0\le -\log_2 k_m(2^j)\le C_\beta m^2(1+j).
$$
左侧随 $j$ 不减。考察其逐格增量 $b_i^{(m)}\ge0$，$i\ge1$，前 $n$ 项和至多 $C'_\beta m^2 n$。去掉那些 $j$，使某个以 $j$ 为端点的二进指标区间内的增量均值大于 $B_m$，其中 $B_m\ge4C'_\beta m^2$。在 $0\le j\le n$ 中，这些区间的另一个端点都不超过 $2n+2$，由前缀和上界可知。将区间视为实区间，按长度贪心取不交子集，三倍扩张覆盖全体。故所去整数点数至多 $C''_\beta m^2(n+1)/B_m$。取 $B_m=C'''_\beta(1+m)^4(1+\delta^{-1})$，对所有 $m$ 同时去掉，常数充分大时去掉的上密度至多 $\delta$。在剩下的指标上，对任意两端之一为 $j$ 的区间用平均上界，再用单调性在相邻二进半径之间作比较。放大固定倍数便得到 (1)。

## 分离配置的双边控制

下文也适用于任何满足 (1) 的半径组，给定荷表时只需其中出现的阶数及以下各阶。对 $n$ 个不同标记点 $x_i$，皆带固定非零整数荷 $q_i$，令
$$
      W=\prod_i\sqrt{k_{|q_i|}(R)},\qquad
      l=\min(R,\min_{i\ne j}|x_i-x_j|),\qquad
      D=\max(R,\max_{i\ne j}|x_i-x_j|),\qquad B=D/l .
$$
对 $n=1$ 约定 $l=D=R$。有依赖于荷表的有限 $C,p$ 使
$$
                 c\left(\sum_i q_i x_i\right)\le C B^p W .           \tag{2}
$$
若全部荷可按大小相等、符号相反配对，还有
$$
                 c\left(\sum_i q_i x_i\right)\ge C^{-1} B^{-p}W .    \tag{3}
$$
对同侧标记，若把所有深度也计入 $l,D$，则坐标或面对角整面反射都有
$$
       C^{-1}B^{-p}W^2\le N_\theta\left(\sum_i q_i x_i\right)
                                           \le C B^p W^2.            \tag{4}
$$
深度用整数法向与点位移的内积绝对值来量，法向取 $e_i$ 或 $e_i\pm e_j$。若最小距离小于固定常数，上界直接用 $c\le1$ 和 $k_m(R)\gtrsim R^{-C_m}$，下界将各标签配对后用 $K_m(x)\gtrsim(1+|x|)^{-C_m}$ 及乘积下界即可。

## 两荷反射的定量比较

写 $f\lesssim_* g$ 表示 $f\le C B^p g$，幂次和常数可按固定荷表调整。任何距离在 $[c l,C D]$ 的 $K_m$ 都与 $k_m(R)$ 在此意义下可比，用 (1) 和[所有谐波的同侧比较 (1)](harmonic-array.md#全部谐波的同侧比较)。下面给[两荷反射](harmonic-pair.md#反号的归纳)中的横移步骤一个纯格点版本。

沿用该处的 $o,z,v=\theta o,z'=\theta z$，$m\ge b\ge1$。为避免与距离记号相混，将第二个荷的大小写作 $b$。记 $N_{m,b}=N_\theta(mo-bz)$，以 $m+b$ 归纳。单点双边及两点同号上界、反号下界已由 (1) 和[折叠比较](harmonic-fold.md#结论)给出。设
$$
             Z=\frac{N_{m,b}}{k_m(R)k_b(R)}.
$$
在反射空间中将 $mo-bz$ 和 $(m-1)o-(b-1)z$ 所给向量各自归一，记作 $f,h$。由[两荷比较 (5)](harmonic-pair.md#反号的归纳)、较小阶的上界及反号下界，得
$$
                  \|f-h\|^2\lesssim_* 1/Z.                          \tag{5}
$$
内积非负，所以可用 $1-t\le1-t^2$。若 $m=b=1$ 则 $h$ 是真空单位向量。

选择与原反射面平行的整格位移 $s$，长度为 $D$ 的一个大固定倍数。可以使过另一整面的反射 $\vartheta$ 单独隔开 $o$ 与 $z,v_s=v+s,z_s'=z'+s$，这些点到新面及彼此距离都在 $[c l,C D]$。确切地取法向 $e$ 使 $e\cdot(z-o)\le-l$，且 $e$ 不与原法向平行。可先取最大绝对坐标的反向，若平行则再加另一带号坐标轴，令内积不增。$s$ 可取 $-e$ 在原面上正交投影的整数倍，使 $e\cdot s$ 为负且绝对值充分大。新面取 $e\cdot(x-o)=-\lfloor l/2\rfloor$，小 $l$ 在上节已处理。

记作用于反射空间的切向平移为 $T_s$。对 $\langle f,T_s h\rangle$ 再用新面反射，单独一侧给 $k_m(R)$ 的上界因子，另一侧的平方范数为
$$
 N_\vartheta(bz+(m-1)v_s-(b-1)z_s')
   \le 2^{b(m-1)}
        \frac{N_\vartheta(T+bz)N_\vartheta(T+(m-1)v_s)}
                         {N_\vartheta(T)},\quad T=-(b-1)z_s'.
$$
分子两项都可用较低总数的归纳，分母只需单点比较，正是[反号归纳](harmonic-pair.md#反号的归纳)的分拆。除以两向量原来的范数得
$$
                      |\langle f,T_s h\rangle|
                                       \lesssim_* 1/\sqrt Z .       \tag{6}
$$

关键是 $h$ 的横移自配对有显式下界。写
$$
        P=(m-1)(o-v_s),\quad Q=(b-1)(z-z_s').
$$
由[乘积下界](../../infrared/charged.md#证明)
$$
       c(P-Q)\ge \frac{c(P)^2 c(Q)^2}{c(P+Q)} .
$$
分子两个二点都在所述距离范围，分母用**原来的**反射面。因切向平移酉，得到
$$
       c(P+Q)\le N_\theta((m-1)o+(b-1)z)
                                  \lesssim_* k_{m-1}(R)k_{b-1}(R).
$$
所以 $c(P-Q)\gtrsim_* k_{m-1}(R)k_{b-1}(R)$，指标为零时读 $k_0=1$。用归纳控制归一分母，得到
$$
           1\lesssim_* \langle h,T_s h\rangle
                  \le \|h-f\|+|\langle f,T_s h\rangle|
                  \lesssim_* 1/\sqrt Z .
$$
即 $Z\lesssim_* 1$。完成两荷反号上界，再用 (4) 所需的双副本乘积下界得到两荷同号下界。

## 任意阶

从两荷到任意荷的归纳现在只涉及有限次乘除及取平方根。具体按[反射范数 (3)](harmonic-array.md#反射范数)用两个同号点和其余表的公共背景递推，由较短读数的两侧比较得到更长读数的上界，再用反号上界与双副本乘积得到下界。故在原来的 $l,D$ 范围内全程适用 $\lesssim_*$，即得 (4)。

对 (2)，任选一个方向的最大投影跨度至少为 $l$，最大投影空隙至少 $l/(n-1)$。在间隙内取整面反射，若 $l$ 小于 $4n$ 先用前述小距离界。两边的各项距离和深度在 $[c_n l,C D]$，由 (4) 和反射 Cauchy–Schwarz 即得 (2)。对 (3)，逐对使用 $c(A+B)c(A-B)\ge c(A)^2c(B)^2$，以 (2) 估计反号项，和[可匹配时的下界](harmonic-array.md#任意分离构形)完全相同。

本页估计中的 $p$ 依赖于固定荷表及 (1) 的常数，不依赖于半径和配置。尤其可以让最大、最小距离之比随 $R$ 改变。这里没有给出统一于标签数的线性增长指数。
