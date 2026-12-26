# 二荷接近时允许外端贴近标记的三次切口界

**研究推导，待复核。** 采用[两枚近二荷](../axis/pair.md)的三维最近邻自由 XY、$\beta_\chi$ 及[纪录](../virial/slope.md) $s=2^j,\ j\in\mathcal E$。记 $a=X_s/s^3,\ b=\sqrt{K(se_1)},\ d=b/a$。固定 $c>0$，只要求
$$
       h=1+|x-y|\le s,\qquad \min(|x-z|,|y-z|)\ge cs .
$$
取非负有限支窗 $u,v,w$，每窗密度至多 $s^{-3}$、总质量至多一，允许三窗相交及覆盖 $x,y,z$ 中任意点。窗在荷表里表示独立求和的单腿。有一致的 $\gamma>0$ 使
$$
 \boxed{\begin{aligned}
 C(2x+2y-2z-u-v)&\lesssim_c a b^3(h/s)^\gamma,\\
 C(2x+2y+w-3z-u-v)&\lesssim_c a b^4(h/s)^\gamma.
 \end{aligned}}                                                     \tag{1}
$$
这可用在一条桥的[三次切口](blade.md#三次切口)，不必要求两末端与切口分离。也可将窗 $u,v$ 各自换成距 $x,y$ 均至少 $cs$ 的真点，且 $w$ 可换成距 $z$ 及换为真点的 $u,v$ 均至少 $cs$ 的真点。只要求这些跨组距离，组内可重合。

## 带有一条稠密腿的估计

写 $G_{pi}=G(p-i),\ H_{ij}(p)=C(2p-i-j)$，$P_{pi}$ 为[无限臂一访](../virial/charge.md#所有尺度)，$t_{pi}=P_{pi}/G_{pi}$。对点或窗 $i$，点要求距 $p$ 至少 $cs$，有
$$
                 G_{pi}\lesssim a,\qquad P_{pi}\lesssim b .
$$
窗外径任意。确实在 $p+Q_s$ 内用行和，在其外用点态比较。故对两个这样的点或窗 $i,j'$ 有 $H_{ij'}(p)\lesssim ab$。还有一路需保留实际 $G_{pz}$。

取 $p=x,y$，$l=p+se_1$，有 $G_{pl}\asymp a$。由[一访三角 (2)](cone.md#小锥和两端)及[逐腿反射 (1)](../../large-charge/pointmirror.md#反射和链)，
$$
       P_{pz}\le G_{pz}t_{pl}+H_{zl}(p)/G_{pl}
                   \lesssim b\sqrt{G_{pz}/a}.
$$
于是对距 $p$ 至少 $cs$ 的点或任意所给的窗 $i$，
$$
            H_{zi}(p)\le G_{pz}P_{pi}+P_{pz}G_{pi}
                          \lesssim b\sqrt{aG_{pz}}.                 \tag{2}
$$
这里以及下文可将常数 $c$ 换为任意更小的固定正数。

设 $i,j'$ 是窗或距 $x,y$ 均至少 $cs$ 的点。取 $\lambda=(h/s)^\tau$，$\varepsilon=\lambda^{1/4}$，其中 $\tau>0$ 充分小。则
$$
                 C(x+y-i-j')\lesssim a^2\varepsilon .               \tag{3}
$$
若 $i$ 是点且 $\max(G_{xi},G_{yi})\ge\varepsilon a$，右侧可用 $a^2\lambda$。确实两点时是[单侧点态估计 (3)](../axis/pair.md#一侧裂腿的点态版)，距离阈值取 $cs$ 时仍成立，因为只需将 $h/s$ 充分小的阈值依 $c$ 调小。若 $i$ 是点、$j'$ 是窗，最大值小于 $\varepsilon a$ 时用 Wick，否则同文按 $i$ 作锚用[一侧裂腿 (4)](../pole/split.md#二荷纪录处的一段)，它对第二条腿没有限制。分子中用 $H_{ij'}(p)\lesssim ab$，给加强版。

两窗时可直接用[平均裂腿 (6)](../axis/shift.md#对所有位置作一侧裂腿)，其锚腿论证只用密度和总质量。
为说明 (3) 的一致性，直接按平均裂腿中的中间纪录 $h\le r\le s(h/s)^\theta$，取锚窗 $i$。舍掉距 $x$ 不足 $32r$ 的部分，再对 $G_{xi}$ 在 $x+Q_{8r}$ 内的振幅按壳积分，至半径 $s(s/r)^{1/2}$ 以内用密度、以外用总质量，所得坏腿的 $G$ 质量至多 $Ca(r/s)^{1/2}$。两点的 $t$ 值之一超过 $c_0 d_r$ 时，另付 $Cb/d_r$，这里 $d_r=b_r/a_r$。好腿同上用一侧裂腿，合计 $\lesssim a^2((r/s)^{1/2}+d/d_r)$，缩小 $\tau$ 即可。

## 在偶极背景中取系数

选 $z'$ 距 $z$ 在 $s$ 与 $20s$ 之间，并且距 $x,y$ 及 $u,v$ 中的真点至少 $s$。再取 $t$ 距 $x$ 在 $3s$ 与 $20s$ 之间，距 $z'$ 至少 $s$，且若 $w$ 是真点，则距 $w$ 至少 $s$。用相隔 $3s$ 的若干轴点可选到。写
$$
       D=z'-z,\qquad C_D(L)=C(L+D)/C(D),\qquad
       U=d^{-1}\delta_z+a\delta_{z'}+u+v+\delta_t.
$$
沿用[一枚偶极的证明 (4)–(6)](../axis/pair.md#只加一个偶极)，这里逐项给出需要改变的地方。对 $p=x,y$ 有
$$
 \begin{aligned}
       C_D(p-U)&\asymp a,\qquad C_D(w-U)\lesssim a,\\
       C_D(2p-U^2)&\lesssim ab,\qquad
       C_D(x+y-U^2)\lesssim a^2\sqrt\varepsilon ,
 \end{aligned}                                                       \tag{4}
$$
其中 $U^n$ 表示 $n$ 枚腿都取同一个窗。证明首行时用单腿 Wick、$H_{pz'}(z),H_{wz'}(z)\lesssim ab$ 及 $C(D)\asymp a$。下界在 $|x-z|\ge Ls$ 时按所引证明用 $t$ 腿，$L$ 充分大。否则用 $a\delta_{z'}$，因为 $aG_{pz}/C(D)\gtrsim_c a$。

次行把 $p,q$ 取为相同一点或 $x,y$。若两腿中均不取 $\delta_z$，且取了 $a\delta_{z'}$，则消去一对相反的 $z'$ 后用 $H$ 界或 (3)。若两腿均为普通腿 $u,v,\delta_t$ 中的某两枚，则先用[开迹交换](../../large-charge/dipole.md#输入和交换)与真空换出 $p,q$ 的伙伴，余下 $z'$ 的普通二点付 $Ca$，所得同样。若恰取 $\delta_z,\delta_{z'}$ 各一次，或取 $\delta_z$ 两次，所用的估计完全不含窗，直接沿用[两枚近二荷](../axis/pair.md)中相应两项。

余下一枚 $\delta_z$ 加普通腿 $i$。由所引 (6)，
$$
 \begin{aligned}
 G_{pz} C(p+q+z'-2z-i)
   \le{}& C(p+q-2z) C(p+z'-z-i)\\
        &+ C(p+q-z-i) H_{pz'}(z).
 \end{aligned}
$$
$p=q$ 时，首项用 $K_{pz}/G_{pz}\lesssim b^2/a$ 及 Wick。次项对 $H_{zi}(p)$ 用 (2)，对 $H_{pz'}(z)$ 用逐腿反射，乘积保留 $G_{pz}$。除回后分子至多 $C ab^2$。
对于 $x,y$，令 $G_{pz}$ 取二者较大值。当 $G_{pz}\ge\varepsilon a$，用 (3) 的加强版及[点态第二式 (3)](../axis/pair.md#一侧裂腿的点态版)，除回后分子至多 $C a^2 b\lambda/\varepsilon$。否则与真空交换取两枚 $z$ 的伙伴，至少一枚是 $p,q$ 之一，逐腿反射给 $C\sqrt{\varepsilon}ab$，剩余二点付 $Ca$。乘 $d^{-1}/C(D)$ 得 (4)。

最后按[同号稳定性与系数](../axis/pair.md#同号稳定性与系数)，(4) 给
$$
       C_D(2x+2y-U^4)\lesssim a^2 b^2\sqrt\varepsilon,\qquad
       C_D(2x+2y+w-U^5)\lesssim a^3 b^2\sqrt\varepsilon .
$$
依次保留 $z,z',u,v$ 或 $z,z,z',u,v$ 的标签并去掉权重，得到 (1)。
