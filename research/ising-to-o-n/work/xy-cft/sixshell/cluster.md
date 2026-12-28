# 一枚远标记与近处一组标记的真实联合概率

**原格研究推导，待复核。** 沿用[同一层的纯三次点 (1)–(2)](octave.md#结论)。$E_p$ 是位置 $p$ 低权的实际事件，$a=1/U$，$\Phi=\sum_{\chi\in I}c_\chi\phi_{v_\chi}$ 是单位三次点。欧氏配对记为 $[\ \cdot\ ]_Q$，在本页 $Q$ 表磁聚点。记 $L=\log(\mathrm e/d)$。

## 结论

给定整数 $m\ge2$，存在 $\theta>0$。以下距离按字母格胞计。取近处 $p_1,\ldots,p_m$，$p_1=p$，远处 $z$，记
$$
    D=|z-p|\asymp R,\quad R d^\theta\le r\le R,\quad
    x_i=(p_i-p)/r,\qquad y=(z-p)/r,\quad T=D/r .
$$
各 $x_i$ 在预定紧集内两两有正距，$y$ 与各 $x_i$ 的距离均至少为 $c(1+T)$。则一致有
$$
 \boxed{\quad
   \frac{D^6 r^{3(m-1)}}{a^{m+1}}\,
           P\left(E_z\cap\bigcap_{i=1}^m E_{p_i}\right)
         = T^6\left[\Phi(y)\prod_{i=1}^m \Phi(x_i)\right]_Q+o(1).
           \quad}                                                   \tag{1}
$$
随 $T\to\infty$ 右端趋向 $\mathcal C_m(\mathbf x)=[\Phi(\infty)\prod_i\Phi(x_i)]_Q$，按相同的分离紧集一致。对于 $m=2$，任意两近点 $p,q$ 距 $r$，故
$$
 \boxed{\quad
   \frac{|p-q|^3 |p-z|^3 |q-z|^3}{a^3}P(E_p E_q E_z)
      = C(v,v,v)+o(1),\qquad
                   C(v,v,v)=\sum_{\chi\in I} c_\chi w_\chi .
           \quad}                                                   \tag{2}
$$
$w_\chi$ 用[有序两枚的系数](logpair.md)，右端允许为零。对 $m=3$，$\mathcal C_3$ 在任一严格时序的分离配置严格正，因为 $I$ 对共轭封闭，且有[正底热配对](../fixed/fusion.md#结论)。可先将无穷远变成一枚有限点，选变换后的轴使四点严格有序，用标量共形协变。相同论证给任意奇数 $m$ 的正性。

## 只放大一枚腿的标号

起始单位为 $r$，记 $t=t(r)$，$B=2+T$。在 $x_i$ 处用 $W_3(t)g_r/a$，在 $y$ 处用
$$
                     W_3(t+\log T^2)g_{rT^2}/a .
$$
$t+\log T^2$ 的单位为 $D^2/r$。取 $2\theta<\sigma$ 后两尺度均落在 [Z98 (1)](octave.md#结论) 的公共区间内。所有腿的支撑仍可放在同一小固定倍 $r$ 壁内。确实[实际连续定标](../extended/moving.md#结论)在一段上使用同一批原格读数，只改有限矩阵。

在近腿用 $r^3 U\mathbf1_{E_{p_i}}$，远腿用 $(rT^2)^3 U\mathbf1_{E_z}$。前者于各小壁的 $m$ 误差是 $O(d^{\lambda_0})$。后者先在 $r$ 单位作同样替换、再按 [Z98 (2)](octave.md#结论) 换算，误差至多 $C B^7 d^{\lambda_0}$，因
$$
       W_3(t+\log T^2) T_3(t,\log T^2)=T^6 W_3(t) .
$$
换算的逆至多 $C B$，近腿上界共同。按[同时切盒](../transmission/finite.md#一份真场上的多盒)，上述实际点词的期望距 (1) 左端至多 $C B^7 d^{\lambda_0}$。此处没有用 $D^2/r$ 作为远处的计费壁宽。

## 一条实际特殊共形路径

取单位方向 $n$，使 $-n$ 避开所有非零 $x_i,y$ 方向的固定小球冠。所需球冠开度只依赖 $m$，因为总面积可取小于半个球面。对 $u\in[0,1]$，用
$$
       b_u(x)=|n+u x|,\qquad
       g_u(x)=\frac{x+u|x|^2n}{b_u(x)^2},\qquad
       l_u(x)=\frac{l_0(x)}{b_u(x)^2},
       \quad l_0(x_i)=1,\quad l_0(y)=T^2 .
$$
本节 $g_u(x)$ 是位置，点标签仍由起始的 $g_r/a,g_{rT^2}/a$ 给定。具体地，把每一腿移到 $g_u(x)$，将其点行写作 $W_3(t+\log l_u(x))$，标签向量保持原值。位置过非整数格点时用[实点表的格差插值](../extended/network.md#标记与单位换算)。有
$$
 b_u(x)\asymp1+u|x|,\qquad
 |g_u(x)-g_u(x')|=\frac{|x-x'|}{b_u(x)b_u(x')}.
$$
故全程互离距离有固定正下界，位置大小至多 $C B$。近腿 $l_u$ 有共同正上下界，远腿 $c\le l_u\le C B^2$。末端连同远腿在内的全部位置、标号都落入固定分离紧集。

移动中的点词期望记为 $J(u)$。在[特殊共形流的误差 (6)](../extended/turn.md#共同移动的误差只损固定幂)作以下固定腿数的修改，得到
$$
               |J(1)-J(0)|\le C_m B^{20}d^\gamma
                                      +C_m e^{-c m_I(t)} .          \tag{3}
$$
核实改动。全部腿均在 $r$ 单位取固定半宽的小壁，足以让壳和读出壁都互离。写
$$
        W_3(t+\log l)=W_3(t)A(l),\qquad
                   A(l)=l^3 T_3(t,\log l)^{-1}.
$$
$\|A(l)\|\le C B^7$，且只有远腿可能超过固定常数。按[慢速窗口](../activation/slow.md#结论)有 $a_{\rm vel}(t')\le C d^{\gamma+\eta}$，$\eta>0$，其中 $a_{\rm vel}$ 为通量速度包络。沿有界步求和得
$$
 \begin{aligned}
   \|M_3(t+\log l)-M_3(t)\|&\le C(1+L)d^{\gamma+\eta},\\
   \|\partial_{\log l}A(l)-(3+M_3(t))A(l)\|
                                     &\le C B^7d^\gamma .
 \end{aligned}
$$
第二行先用实际连续定标的导数 $A(l)(3+M_3(t+\log l)+A_3(t+\log l))$，再付交换子。具体地，$[A(l),M_3(t)]$ 在 $l=1$ 为零，满足同一右乘方程，源项至多 $C\|A(l)\|(1+L)d^{\gamma+\eta}$。从 $l'$ 到 $l$ 的乘子范数至多 $(l/l')^{3+o(1)}$（$l\ge l'\ge1$），故积分后至多 $C B^7 d^\gamma$。有界反向段同样。

沿路径位置速度为 $|z|^2n-2(n\cdot z)z$，$\partial_u\log l=-2n\cdot z$，$z=g_u(x)$。平移用无散壳，旋转与二次速度由[三次标量 (2)](../extended/rotation.md#结论)付 $O(a_{\rm vel}(t))$，因为 $\Gamma$ 不变部 $S$ 在一切 $A(l)$ 下不变。伸缩用 $r$ 单位的壳给 $W_3(t)(3+M_3(t))A(l)$，与上一段导数相抵。局部误差总计至多 $C_m B^9 d^\gamma$ 及指数小项，每一项只用一次可能增长的远腿模界。

其余分部区域用[移动路径 (6)](../extended/turn.md#共同移动的误差只损固定幂)的近远两区。近区半径 $C B$，速度至多 $C B^2$，体积 $O(B^3)$，散度均可在固定尺度给小壁，连同原腿同时切出，至多 $C_m B^{12} d^\gamma$。外部每一二倍环用去均值整团的偶预测，团的 $m$ 至多 $C_m B^7$，故半径 $b>C B$ 的费用至多
$$
              C_m B^7 b^{1+\nu}(B/b)^{1+\delta_1} d^\gamma,
                                     \qquad \delta_1>\nu .
$$
可取 $\nu<1/4$。最外截断与格差插值误差仍指数小，因为 $\log B=O(L)=o(m_I(t))$。这里所有腿都用同一单位的应力网，变化的标号只在矩阵 $A(l)$ 中出现。积分即得 (3)。

## 末端取固定几何的极限

取 $20\theta<\min(\gamma,\lambda_0)$。在 $u=1$ 时所有腿可用固定倍率换算。因 [Z98 (1)](octave.md#结论) 给初始标签在全段一致趋于 $v$，由[分离点词](../extended/alphabet.md#一枚点的读法)，
$$
       J(1)=
          \left(\prod_{x\in\{x_i,y\}} l_1(x)^3\right)
                 \left[\prod_{x\in\{x_i,y\}}\Phi(g_1(x))\right]_Q+o(1).
$$
这里可按任一位置列取收敛子列，连同 $n$ 一起取极限。误差因而一致。用[实际极限场的欧氏共形律](../copy/euclidean.md#结论)把右端移回，全部 $b_1(x)^{-6}$ 抵消，只余 $T^6$，得到 (1)。$T\to\infty$ 时远点移到 $n$，标号趋于一，仍与近团互离，故无穷远断言也成立。三点式 (2) 用三枚三次标量的共形核，再用[保荷与正配对](../fixed/fusion.md#结论)求和。因三处都是同一批实际指标，(2) 不含未归一的真空背景。
