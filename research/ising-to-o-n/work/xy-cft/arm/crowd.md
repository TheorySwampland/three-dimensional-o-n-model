# 三段圈中一段靠近另一顶点的费用

**研究推导，待复核。** 取[三段圈](../drift/triangle.md)的三维最近邻自由 XY、$\beta_\chi$、$G,K,Y_R,Q,U$ 及复单位。$Q_{yz}$ 中两条指定配对的普通桥各从 $y$ 到 $z$，记为 $A,B$，其绝对时间为 $T_v(A),T_v(B)$。写 $D_s(B;x)=\sum_{v\in x+Q_s}T_v(B)$。仅假设 $Y_R=R^{o(1)}$。固定任意 $M\ge2$，取
$$
     1\le r=|x-y|_\infty\le R,\qquad
         2r<t=|x-z|_\infty\le R^M .
$$
取固定充分小的 $c_0>0$ 及 $s_0=1\vee\lfloor c_0r\rfloor$。则 $U_{xyz}=\int T_x(A)\,dQ_{yz}$，并且
$$
    \boxed{\qquad
       \int T_x(A)\,
             \max_{1\le s\le s_0}\frac{D_s(B;x)}{s^{3/2}}\,dQ_{yz}
                    \le R^{o(1)} t^{-3}r^{-3/2} .
      \qquad}                                                       \tag{1}
$$
因此对任意 $\eta>0$，在某个 $s\le s_0$ 有 $D_s(B;x)\ge R^{-\eta}s^{3/2}$ 的部分，求和 $z$ 后已经有 $R^{\eta+o(1)}r^{-3/2}$ 上界。可用的 $\eta$ 任意小。剩余情形中先读 $B$，再在其余图从 $y$ 到 $z$ 读过 $x$ 的桥。

## 第二个切口放在另一条桥上

令 $C(P)=\langle z^P\rangle$。给 $A$ 在 $x$ 作一处时间切口，给 $B$ 在 $v$ 作一处时间切口。照[两处切口](../drift/triangle.md#两处时间切口)，四条指定配对的链段可反向、换序而不改权。对 $v=x$ 也一样，因为切口在不同的桥上。于是
$$
 \begin{split}
   16\int T_x(A)T_v(B)\,dQ_{yz}
     &\le C(2x+2v-2y-2z)\\
     &\le16\int T_x(A)T_v(B)\,dQ_{yz}
                 + K(x-y)K(v-z)+K(x-z)K(v-y).
 \end{split}                                                        \tag{2}
$$
事实上 $24$ 种端腿指派中，令 $x,v$ 各有一根腿到 $y$ 且另一根到 $z$ 的有 $16$ 种。另两组各四种。对每组先抽一对同端点桥，再在余图抽另一对，后一对由 Ginibre 放回原图。计数和不等式先在有限自由盒成立，再取[固定条数桥的自由极限](../drift/triangle.md#两处时间切口)。

## 共同平移两个切口

先设 $s\le c_0 r$，$c_0>0$ 固定充分小。记
$$
        F(u,v)=C(2u+2v-2y-2z) .
$$
在 $|v-x|_\infty\le s$ 时把 $x,v$ 视为一组，局部函数为 $z_x^2 z_v^2$。由[分离解析图](../../ward/flux/chart.md#结论)和[从行和到点值](../drift/triangle.md#从行和到点值)，有某个固定 $0<c<1/8$ 使
$$
       F(x,v)\le \frac{R^{o(1)}}{r^3}\sum_{a\in Q_{c r}}F(x+a,v+a)
                       +O(R^{-10M}).
$$
实多项式次数取 $C_M\log R$，三个组的距离只须 $\gtrsim r$。当 $r\le (\log R)^4$ 时，直接保留 $a=0$ 一项。这里既保留了 $v-x$ 也保留了 $y,z$。在 (2) 右侧的两项乘积逐点至多为 $R^{o(1)}t^{-3}r^{-3}$，由[二荷位置比较](../../large-charge/onefar.md#固定倍率和多标记比较)及 $Y_{3R^M}=R^{o(1)}$。

对 $v\in x+Q_s$ 求和，平移后 (2) 首项之和至多为常数乘
$$
            \int D_r(A;x)\max_{u\in x+Q_r}D_s(B;u)\,dQ_{yz}.
$$
每一条桥的边缘都受 $\mu_{yz}$ 支配。以[任意集合上占据 (3)](../../large-charge/finitebridge.md#结论)估计任意固定 $p\ge4$ 阶矩，$D_r(A;x)$ 的 $p$ 阶矩至多 $C_p R^{o(1)}r^{3p/2}$，最大值的至多 $C_p R^{o(1)}r^3s^{3p/2}$。再用 $Q_{yz}(1)=K(y-z)/2\le R^{o(1)}t^{-3}$，Hölder 给出上式至多
$$
                   C_p R^{o(1)}(r^3t^6)^{1/p}
                                    t^{-3}r^{3/2}s^{3/2}.
$$
$p$ 任意大，除以 $r^3$ 后即得 (1) 中固定 $s$ 的估计，前述乘积两项给出的 $R^{o(1)}t^{-3}(s/r)^3$ 也够用。

若 $c_0r<1$，直接由 $D_1\le27$ 和 $Q_{yz}$ 总量得结论。其余情况取二进半径并加上最大允许半径，所费对数因子在 $R^{o(1)}$ 内。由此得到 (1)。
