# 易轴增压的双层上界

研究推导，待复核。采用[易轴与横场](weak.md)的三维最近邻 XY 模型和自由极限。边耦合为 $s$，单点项为 $uX_i^2+hX_i$。记 $p_s(u,h)$ 为每点压强，$m_s(u,h)$ 为纵向均值，$Q_s(u,h)=\langle\cos 2\theta_0\rangle$。$h=0+$ 取正场极限，$M_s(h)=m_s(0,h)$ 仅指各向同性模型。

## 结论

假定 $\beta_\chi<a<b<\beta_c$。对 $s\in[a,b]$，有一致于全区间的 $H_k>0$，满足 $\sum_k H_k<\infty$、$k H_k\to0$。对 $2^{-k-1}<u\le2^{-k}$，有
$$
 \boxed{\begin{aligned}
  0&\le p_s(u,0)-p_s(0,0)-u/2\le C u^{3/2}H_k,\\
  0&\le Q_s(u,0+)+m_s(u,0+)^2\le C\sqrt u\,H_k .
 \end{aligned}}                                                    \tag{1}
$$
若还有 $g_b(r)\le C(1+r)^{-p}$，$1\le p<3/2$，则第二式右边可改为 $C u^{p/2}$，第一式改为 $C u^{1+p/2}$。由[逐键比较](../axis/comparison.md#结论)可把磁化界搬到边的易轴扰动。例如对单独纵向增键 $t$ 或横向减键 $t$，只需在磁化上界取 $u=Ct$。确实，在有限盒先沿边恢复至原值，同时增加 $u$，用 $A_e,T_e\le C B_i$ 逐键支付，纵向均值非减。对场积分取压强极限再除以场取右导数，即得所述比较。

## 易轴与双层的压强不等式

对有限铁磁 XY 图在非负同轴场 $h_i$ 中记 $c_h(q)=\langle\exp(\mathrm i q\cdot\theta)\rangle_h$。对每个整数荷 $q$，
$$
                         0\le c_h(2q)\le c_h(q)^2.                  \tag{2}
$$
这用[任意复合荷的定向计数](../../../ising-to-o-n/work/loop/charge.md#任意一单位复合荷的二荷估计)。把非负场接到共同的自由鬼点，$q$ 在鬼点补成中性。两边分别为同一非负重图权下 $N_{2q}^2$ 和 $N_{2q}N_0$ 的和，其中 $N_b$ 是净源为 $b$ 的定向数。前项非零时所有顶点偶度，逐图用 $N_{2q}\le N_0$ 即可。

把 $\exp(\sum_i u_i\cos(2\theta_i)/2)$ 展成非负 Fourier 级数并逐项应用 (2)，$u_i\ge0$，得
$$
 \left\langle\exp\sum_i u_i(X_i^2-1/2)\right\rangle_h
 \le \left\langle\exp\Big(\tfrac12\sum_i u_i s_i\cdot s'_i\Big)\right\rangle_h^{\otimes2}.
                                                                    \tag{3}
$$
这里 $s_i=(X_i,Y_i)$，$s'_i$ 是独立副本。右侧由 $\theta_i-\theta'_i$ 的 $q$ 阶 Fourier 矩为 $c_h(q)^2$ 得到。齐次参数下记右侧竖边取强度 $t$ 的每点对数为 $P_s(t,h)$，按单层体积除过后送自由盒到全格。令
$$
       F_s(u,h)=p_s(u,h)-p_s(0,h)-u/2 .
$$
由 (3) 及 $Q_s(0,h)\ge0$，
$$
           0\le F_s(u,h)\le P_s(u/2,h).                             \tag{4}
$$

## 只保留末两段的双层界

写 $C(x)=G_s(x)/2$ 为各向同性零场单分量二点，$g_s(r)=G_s(r e_1)$，$B_R=\sum_{|x|_\infty\le R} C(x)^2$，$M=M_s(h)$，$\chi=M/h$，$h>0$。对每一 $R\ge1$ 和 $t\chi\le1/2$，
$$
 \boxed{\quad
 P_s(t,h)\le \frac{t M^2}{1-t\chi}
      + C_* t^2\left[B_R+\chi g_s(R)\right].
 \quad}                                                            \tag{5}
$$
这里采用[双层正场的横向开路](../../../ising-to-o-n/work/dimer-hit/bulk.md#横向开路的整段估计)及其[闭圈换根](../../../ising-to-o-n/work/dimer-hit/bulk.md#闭圈与长段)。该文主定理的尺度假设在这里不需要，下面给出保留项的选择。

取固定自由盒，两层正场均为 $h$，竖边强度 $v\in[0,t]$。竖边点积是两端磁化的乘积加纵向截断与横向二点。由[正场比较](../../../ising-to-o-n/work/lee/response.md#正场与分离源)，后两项之和至多为横向二点的两倍。每端磁化至多为 $M/(1-v\chi)$，见上述开路估计 (4)–(5)。

对横向二点求两端为同一竖边的单层体积平均。恰跨过 $2l-1$ 条竖边的开路分为 $2l$ 个水平段，$l\ge1$，均可为零长。任意削弱背景中，水平段到指定点 $y$ 的权至多为 $C(y-x)$，其中 $x$ 是该段的起点。一段连同随后竖边的行和至多为 $v\chi$，到指定点的权也至多为 $v C(y-x)$。这正是原稿 (4) 及其后的竖边权，行和要保留目标的削弱因子。

* 若有某段两端位移大于 $R$，补上末竖边，按[闭圈公式 (6)](../../../ising-to-o-n/work/dimer-hit/bulk.md#闭圈与长段)将所标的长段改成最后一段，至多付 $2l$ 倍。用 $g_s(R)/2$ 控制末段，其余各段及其竖边用行和，总贡献至多为 $l g_s(R)(v\chi)^{2l-1}$。这里用的是起点平均，且只在 $v>0$ 时补边。
* 若所有段的两端位移都不超过 $R$，只在最后两段保留位移条件。它们连同中间的竖边由 $v\|C_R*C_R\|_\infty\le v B_R$ 控制，其中 $C_R=C\mathbf1_{|x|_\infty\le R}$。其余段用行和，得到 $v B_R(v\chi)^{2l-2}$。

对 $l$ 求和，横向平均至多为 $C_* v[B_R+\chi g_s(R)]$。加上磁化平方界，对 $v$ 从零积到 $t$ 后过热力学极限即为 (5)。竖边为零时初始两层独立，横向平均为零。

## 在可求和的尺度上取场

取 $b<b'<\beta_c$，记 $d_j=2^{-2j}\sum_{|x|_\infty\le2^j}G_{b'}(x)$，
$$
                 H_k=d_{\lfloor k/20\rfloor}+2^{-k/20}.
$$
由[内壳和与滑动界](../../../ising-to-o-n/work/os/temperature.md#结论)得 $\sum H_k<\infty$ 及 $kH_k\to0$。取 $h=A u^{5/4}\sqrt{H_k}$，其中 $A\ge1$ 是固定常数。由[五次方上界 (5)](../../../ising-to-o-n/work/xy-threshold/field.md#先积分再选尺度)，
$$
     M_s(2h)\le C A^{1/5}u^{1/4}\sqrt{H_k},\qquad
                 u M_s(h)/h\le C A^{-4/5}.                          \tag{6}
$$
确实把 $2h$ 向上补成二进场 $2^{-n}$，则大 $k$ 时 $\lfloor n/6\rfloor\ge\lfloor k/20\rfloor$，可用滑动界放大 $d_{\lfloor n/6\rfloor}$。常数 $C$ 不依赖 $A$，只要 $k$ 充分大。固定足够大的 $A$ 使 (6) 最后一项至多 $1/2$。

取 $R=\lceil u^{-1/2}\rceil$。对 $r\ge C_0 2^{k/20}$ 用滑动界 $g_s(r)\le C H_k/r$，更小的 $r$ 用 $C/(1+r)$，得
$$
        g_s(R)\le C \sqrt u\,H_k,\qquad
        B_R\le C(2^{k/20}+R H_k^2)\le C u^{-1/2}H_k .
$$
代入 (5)，因 $M_s(2h)/(2h)\le M_s(h)/h$，有
$$
             P_s(u,h)+P_s(u,2h)\le C u^{3/2}H_k.                   \tag{7}
$$

记 $\bar p_s(u,t)=p_s(u,t)-p_s(0,0)-u/2$。由 (4)、(6)、(7) 得
$$
       0\le\bar p_s(2u,2h)\le 2h M_s(2h)+P_s(u,2h)
             \le C u^{3/2}H_k .
$$
$\bar p_s$ 对两个参数分别非减且凸。有限盒沿两参数的导数分别是 $Q/2$ 与纵向均值的空间平均，均有自由极限，理由同[易轴与横场](weak.md)的开头。因而 $m_s(u,h)\le\bar p_s(2u,2h)/h$，$Q_s(u,h)\le 2\bar p_s(2u,2h)/u$。这先证明了 (1) 对所选正场也成立，向下用 Ginibre 即可。有限个小 $k$ 调整常数。

在所列幂次假设下，改取 $h=A u^{1+p/4}$，用[附带幂次的场界](../../../ising-to-o-n/work/xy-threshold/field.md#有幂次输入时)得 $M_s(2h)\le C A^{p/(p+4)} u^{p/4}$。仍取 $R=\lceil u^{-1/2}\rceil$，有 $g_s(R)\lesssim u^{p/2}$，$u B_R\lesssim u^{p-1/2}\le u^{p/2}$。同样计算即得加强式。

## 局限

(1) 给出了 $m_s(u,0+)=o(u^{1/4}/\sqrt{\log(1/u)})$，仍允许[易轴有序](../disorder/axis.md)的线性下界。压强比较使用倍荷的上界，丢掉了 $c_h(2q)$ 相对 $c_h(q)^2$ 的亏损。即使单点上该比值很小，也不能直接假设多点荷的亏损随支撑大小相乘。
