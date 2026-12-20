# 共同访问的两种荷二点估计

本页把[奇数个共同访问标记](jointgate.md)与[荷二三点的反射上界](radialcharge.md)结合。只要通常二点和荷二二点平方根的乘积存在正的体积幂增益，局部融合的总平方就受该乘积的尺度控制。

## 结论

在三维最近邻零场铁磁 XY 的自由极限中，记
$$
 G(i-j)=\langle z_i\bar z_j\rangle,\quad
 K(i-j)=\langle z_i^2\bar z_j^2\rangle,\quad
 H_{ij}(x)=\langle z_i z_j\bar z_x^2\rangle.
$$
取边长 $C_0R$ 的立方体包含 $W$ 和非负窗 $f$ 的支撑。设 $R\ge1$，
$$
 M=\sum_i f_i z_i,\quad \langle|M|^2\rangle=1,\quad
 H_f(x)=\langle M^2\bar z_x^2\rangle,\quad d=1-\tfrac12\langle|M|^4\rangle.
$$
假设 $0<h\le g$，$p,t\ge0$，$v=p+t<3$，并且
$$
 \|f\|_\infty\le \frac{C_0}{R^3\sqrt g},\qquad
 G(j e_1)\le C_0g(R/(1+j))^p,\qquad
 \sqrt{K(j e_1)}\le C_0h(R/(1+j))^t\qquad (0\le j\le R).           \tag{1}
$$
则有常数 $C,b<\infty$ 仅依赖 $C_0,p,t$，对整数 $q\ge2$ 成立
$$
 \boxed{\quad \sum_{x\in W}H_f(x)^2\le C q^b R^3 h^2
                    \left(\frac{dg}{h}\right)^{1-1/q}.\quad}         \tag{2}
$$
特别地，若 $dg/h\to0$，则左侧为 $o(R^3 h^2)$。若 $0<dg/h\le1$，取 $q=\max(2,\lceil\log(h/(dg))\rceil)$，上界为 $C R^3gh\,d\log^b(eh/(dg))$。与普通二点给出的 $R^3g^2$ 相比，乘积尺度 $R^3gh$ 在 $h/g\to0$ 时更小。

## 以每个负标记为中心拆分

置 $a=3-v>0$。由[荷二三点上界 (2)](radialcharge.md#共线时也可用反射)，在本文的盒中有
$$
 H_{ij}(x)\le Cgh\left(\frac R{1+\min(|i-x|_\infty,|j-x|_\infty)}\right)^v.
$$
大于 $R$ 的轴距用单调性并调整常数。记 $A_l=(R/l)^v$，$1\le l\le C R$。把上式中的距离幂以对应两项之和控制，利用 $v<3$ 及 (1) 分壳求和，得到
$$
\begin{aligned}
 H_{ij}(x)&\le Cgh A_l &&(|i-x|_\infty,|j-x|_\infty\ge l),\\
 \sum_i f_i H_{ij}(x)&\le C\sqrt g\,h A_l &&(|j-x|_\infty\ge l),\\
 H_f(x)&\le Ch.&&
\end{aligned}                                                        \tag{3}
$$

取奇数 $m\ge3$，标记点 $x_1,\ldots,x_m$ 两两距离至少 $l$。沿用[共同访问标记](jointgate.md#奇数个标记同时转向)的 $E,B_x$ 和两条指定的开迹。令 $J$ 表示 $E$ 且全部 $B_{x_i}$ 发生，第一条开迹依序经过标记，第二条依序或逆序。切开并同时转向给出
$$
 \Pr(J)\le C^m
 \left\langle M^2\prod_{i\text{ 偶}}z_{x_i}^2
                  \prod_{i\text{ 奇}}\bar z_{x_i}^2\right\rangle^2.    \tag{4}
$$
在有限自由盒中将括号内的关联与一份真空叠加，作[双定向展开](../switch/identity.md)。两套方向具有相同外源。任取一个负标记的两条带编号的负腿，在第一套方向中沿两条开迹追至两条正腿，同时反向两条开迹和端头，第二套方向不动。固定这两条正腿的标签后，可从负标记出发逆转该操作。舍弃连接限制后得到一份 $H_{ij}(x)$ 与一份剩余关联的乘积。对剩余关联继续操作，直至每对负腿都被抽出。零长迹依旧适用，外腿始终带标签，至多有 $(m+1)!$ 个分组。

若两个 $M$ 端分到同一对负腿，用 (3) 第三行一次、第一行 $(m-1)/2$ 次。若分到不同对，用第二行两次、第一行 $(m-3)/2$ 次。故括号至多为
$$
 C^m (m+1)!\, h (gh)^{(m-1)/2} A_l^{(m+1)/2},
$$
其中可能有 $A_l<1$ 的常数损失已吸收。这里有限自由盒内各非负关联以全空间对应量控制，使用 Ginibre 单调性。由 (4) 得
$$
 \Pr(J)\le C^m (m!)^2 h^2(gh)^{m-1}(R/l)^{v(m+1)}.                    \tag{5}
$$
估计中的额外两次 $R/l$ 的 $v$ 次幂与标记数无关。

## 吸收额外两次距离损失

取边长与 $R$ 可比且覆盖 $W$ 的二进盒。对其中边长 $r$ 的二进盒 $D$，记
$$
 N_D=1_E\sum_{x\in W\cap D}1_{B_x},\qquad D_r=R^3gh(r/R)^{a/2}.
$$
据[单点计数 (4)](jointgate.md#同号相连和单点标记)和 (3) 有
$$
 \tfrac1{12}\sum_{x\in W\cap D}H_f(x)^2\le\mathbb E N_D\le C r^3 h^2.   \tag{6}
$$
此处及以下先在有限盒证明，(6) 左侧此时也取有限盒关联，右界取全空间参数。若 $f$ 依全空间方差定标，固定 $R$ 并取充分大自由盒后可将其再归一化，(1) 中 $C_0$ 至多增大一倍。

为给定 $q\ge2$，选最小奇数 $m\ge 2q+1+4v/a$，令 $H=m^2$，取最小二的幂 $L\ge2$ 使
$$
 (54H^2)^q L^{-a(q-1)/2}\le1/2 .
$$
则 $m\le Cq$，$L\le(Cq)^{C/a}$。对 $r\ge L$，把 $D$ 分成 $L^3$ 个子盒 $D_i$，以 $T_m$ 计 $D$ 中满足 (5) 事件的有序元组数，间距至少 $r/L$。于是
$$
 \mathbb E T_m
 \le(Cm^2 L^3)^m r^3h^2 D_r^{m-1}
       (r/R)^{a(m-1)/2-2v}
 \le(C'm^2 L^3)^m r^3h^2 D_r^{m-1}.                                   \tag{7}
$$
第一步直接把 $r^{3m}$ 乘 (5)，用了 $v(m+1)\le 3m$ 时的 $L$ 次幂上界。此不等式由 $am\ge v$ 保证。第二步用 $a(m-1)/2\ge 2v$，母盒边长至多 $CR$。这就是采用一半体积增益的原因。

按[共同访问的分格论证](jointgate.md#二进分格与全阶矩)，逐样本有
$$
 N_D^q\le (54H^2)^q\sum_i N_{D_i}^q+D_r^{q-1}N_D+2H^m D_r^{q-m}T_m.
$$
由 (1) 在 $j=0$ 的条件，$D_r\ge D_1\ge c$。当 $r<L$ 时以 $N_D\le L^3$ 和 (6) 直接估计。对 $r\ge L$ 用 (6)、(7) 递推，子盒的 $r^3$ 项相加不变，余下倍率至多 $1/2$，故
$$
 \mathbb E N_W^q\le (Cq^b)^q R^3h^2 (R^3gh)^{q-1}.
$$
因 $N_W$ 支撑在概率为 $d$ 的事件上，用 Hölder 不等式和 (6) 即得 (2)。固定 $R$ 取自由盒极限即可。这里 (1) 是明确的尺度输入，证明本身不预设临界指数或幂律存在性。

本界仍留下 $h/g$ 这一比例的损失。在 $h/g\to0$ 时，即便 $\sum H_f^2\asymp R^3h^2$，(2) 只推出 $d\gtrsim h/g$，还没有一致正常数下界。
