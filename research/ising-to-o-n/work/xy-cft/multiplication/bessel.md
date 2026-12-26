# 一个周期余项控制任意正磁窗

**原格定理，研究推导待复核。** 三维零场最近邻 XY 在 $\beta_\chi$，$\mu$ 为全格自由态，$\nu_n$ 为偶数边长 $n\ge8$ 的周期立方体律。记 $\Pi_n=\log Z_n-n^3\mathsf p$，只用**这个周期**的余项。与[带权压强下的周期磁点板](../secant/field.md)共用[磁窗长度的负矩](../../non-gaussianity/cascade/radius.md)。这里保留任意大小的窗，也得同尺度的全格正场读数和[周期匹配](period.md)的固定有限表。没有使用伸缩协变或标准柱曲率界。

## 双向的正窗

设 $f_x\ge0$ 支在边长 $n/2$ 的立方体中，$Z_f=\sum_x f_x s_x$。令 $\sigma_\infty^2,\sigma_n^2$ 分别为 $\mu,\nu_n$ 下第一分量的方差。任取 $0<\delta<1/2$，有
$$
 \boxed{\qquad
     \frac{c}{\sqrt{1+\Pi_n}}\sigma_\infty
                \le\sigma_n\le C_\delta e^{\Pi_n/\delta}\sigma_\infty .
 \qquad}                                                          \tag{1}
$$
事实上由[互离整盒的乘积 (2)](period.md#互离整盒的乘积)的单块情形，对本块任一事件 $E$，
$$
                  \nu_n(E)\ge e^{-\Pi_n}\mu(E)^8.
$$
$\sigma_\infty>0$ 时，取 $E=\{|Z_f|\le2\sigma_\infty\}$，则 $\mu(E)\ge1/2$。负矩上盖给出 $\nu_n(E)\le C_\delta(\sigma_\infty/\sigma_n)^\delta$，得右界。反向取 $E=\{Z_f^1\ge\sigma_\infty/2\}$。按[分量配对](../../os/cluster.md#分量不等式)，$\mu(E)\ge c>0$ 且 $\nu_n(E)\le \exp[-\sigma_\infty^2/(8\sigma_n^2)]$，得左界。零窗显然。对任意符号的实窗 $f$ 及 $p\ge2$，另有
$$
    \|Z_f\|_{L^p(\nu_n)}
          \le C_\delta\sqrt p\, e^{\Pi_n/\delta}
                           \|Z_{|f|}\|_{L^2(\mu)}                 \tag{2}
$$
由各分量展开偶次幂后先取系数绝对值。这里不要求窗平缓或离散密度有正下界。

## 同尺度的全格磁化

写 $X_n=\sum_{|x|_\infty\le n}\mu(s_0\cdot s_x)$，$a_n=\sqrt{X_n/n^3}$，$h_n=1/(n^3a_n)$。以 $M(h)$ 表全格均匀正场沿第一轴的磁化。则
$$
 \boxed{\begin{aligned}
   c(1+\Pi_n)^{-1/2} n^3 a_n
     &\le \Big\|\sum_{x\in\mathbb T_n^3}s_x\Big\|_{L^2(\nu_n)}
                       \le C_\delta e^{\Pi_n/\delta} n^3 a_n,\\
       c a_n&\le M(h_n)\le C_\delta e^{2\Pi_n/\delta}a_n .
 \end{aligned}}                                                   \tag{3}
$$
第一行分八块用 (1) 及二点非负性。每块的全格标准差与 $n^3 a_n$ 可比，按[固定倍数的磁化率比较](../../infrared/scale.md#结论与临界点)。第二行左侧是[只保留局部正场的下界](../aperture/history.md#在一段场上积分)，仅需二点与配对。具体地只给边长 $n$ 的一块加场，取其磁和第一分量 $V$。$\mu(V^2)\asymp n^6a_n^2$，$\mu(Ve^{h_nV})\ge h_n\mu(V^2)$，$\mu(e^{h_nV})\le C$。再增场到全格即得。

按[正场周期压强](../cofinal/field.md#撤掉场的体积费用)，$p_n(h)\ge p(h)$，从而
$$
 \begin{aligned}
 n^3 h_n M(h_n)
   &\le n^3[p(2h_n)-p(0)]\\
   &\le \Pi_n+\log\nu_n\exp\left(2h_n\sum_{\mathbb T_n^3}s_x^1\right)
       \le \Pi_n+C_\delta e^{2\Pi_n/\delta}
 \end{aligned}
$$
最后一步用同色配对和第一行。这证明 (3)。若 $r/n$ 在固定正紧区间，同样计算把 $h_n$ 换为 $h_r$，由固定倍数可比也得 $M(h_r)\lesssim_\delta e^{2\Pi_n/\delta}a_r$，常数可依赖区间。没有得到任意较小尺度的共同磁化上界。

## 周期试验用固定有限表

取[周期匹配试验 (1)](period.md#试验)的 $n=2(4d+3)bH$ 和 $\Pi_n\le T_*$，用[全格平滑窗](../isolation/position.md#固定平滑窗)归一化。写 $X(u)=\Psi_H(g_{1,u})$ 为周期自旋在位置 $u$ 的双分量信号。由 (2) 对 $|u-v|\le1$ 有
$$
 \|X(u)\|_{L^p(\nu_n)}+
 \frac{\|X(u)-X(v)\|_{L^p(\nu_n)}}{|u-v|}
                    \le C_{\psi,T_*}\sqrt p,\qquad p\ge2,           \tag{4}
$$
差商限于 $u\ne v$。事实上窗及位移差商的系数绝对值由距 $u$ 两个单位内的常数倍归一化指示窗上盖，所涉真点均可放在半盒中。定标窗在一小球内有正下界，故由二点非负性和固定倍数比较，这个上盖的全格二阶矩一致有界。

将每个单位位置盒分作 $T^3$ 个小胞。取胞心 $u$ 的 $X(u)$ 投影到闭圆盘 $|z|\le A$，乘 $T^{-3/2}$ 再加一份独立标准二维高斯。记这份有限报告的匹配和为 $B_H^{\rm per}(T,A)$，保留试验的全部真角及所有 $J$。则
$$
       |B_H^{\rm per}-B_H^{\rm per}(T,A)|
             \le C_{b,d,\psi,T_*}(T^{-1}+e^{-c_{\psi,T_*}A^2}).     \tag{5}
$$
确实将信号作逐胞常数，并补入其正交补的纯白噪声。由 (4)，信号差的均方积分至多为右侧的平方乘常数，用高斯位移公式和[有限化时的条件积比较](../isolation/profile.md#一只原格自由盒)即得。

所以只须在 $b,d,T_*$ 之后选一对足够大的固定 $T,A$，若
$$
                \limsup_H e^{\Pi_n} B_H^{\rm per}(T,A)
                                     < \eta_d^8/2,
$$
即有原先的普通周期门槛，给出[面芽与径向有限带](mixture.md)及[等式场的普通匹配](period.md#变宽位置只在实际自由态控制扰动)。此项仍待证明。这里没有把 $\eta_d$ 按 $A$ 再缩小。[整张正交表的变权](mixture.md)给出定量秩估计，无须[真角桥的较强门槛](compact.md)。
