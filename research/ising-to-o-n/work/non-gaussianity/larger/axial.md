# 一根真点与本地磁窗合成的净一荷沿直线可和

**研究推导，待复核。** 三维最近邻零场铁磁球面，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态。用[二荷纪录](../twoplane/regular.md#结论)的记号 $G,g,b,X$，以及[带标号的荷表](../reconnect/exchange.md#结论) $C$。写 $a_t=X_t/t^3$。本页不需要 W。

固定 $3/2<\rho<3$。假设 $s$ 是宽二荷纪录，$b_l\le C_0(s/l)^\rho b_s$ 于 $l\le s$。再用[向外条件](../slow/strip.md#向外的条件)
$$
               g_t\le C_0 g_s(s/t)^{1+\delta}\qquad(t\ge s),
                      \qquad 0<\delta<1 .
$$
置 $c=b_s/g_s$。在相距 $D\gg s$ 的两处 $x,y$ 各取小胞。真点窗 $P_x=\delta_x/\sqrt{g_s}$，普通本地窗 $F_x$ 高度至多 $C/(s^3\sqrt{g_s})$，支在 $Q_{Cs}(x)$，均非负。$y$ 亦然。设 $V(P_x,F_x)$、$V(P_y,F_y)$ 各有固定正底，$V(F,G)=\langle z_F\bar z_G\rangle$。令
$$
              O_x=z_{P_x}^2\bar z_{F_x}/c,\qquad
                           w(D)=(s/D)^{1+\delta/2}.
$$
对于 $J_y=P_y$ 或 $F_y$，有
$$
 \boxed{\qquad
   |\langle O_x\bar z_{J_y}\rangle|
       +|\langle O_x\bar O_y\rangle|
       +\frac{\langle z_{P_x}^2\bar z_{P_y}^{\,2}\rangle}{c^2}
                              \ \lesssim\ w(D) .
 \qquad}                                                           \tag{1}
$$
两净一荷直接用各自六面反射范数只给 $O(s/D)$，这里的小增益使同一插入在一条轴上的远平移费用可和。没有要求 $D$ 及中间半径也是纪录。

## 把荷比送至远处

取 $0<\eta<\min(\delta/4,3-\rho)$，以下只在本页用平滑上界
$$
                B_t=\max_{l\le t}(l/t)^{3-\eta}b_l .
$$
因为 $s$ 的纪录条件对较大指数也成立，$B_s\lesssim b_s$。对 $t\ge s$，
$$
          a_t\lesssim g_s(s/t)^{1+\delta},\qquad
          B_t\lesssim c\,a_t(t/s)^\eta .                            \tag{2}
$$
首式将 $s$ 以内的盒和与其外二进壳分开，使用 $X_s\asymp s^3 g_s$ 及向外条件。为证次式，可将最大值改为二进候选，损失固定常数。由 $l\le s$ 来的贡献至多 $C b_s(s/t)^{3-\eta}$。若最大值在 $l>s$ 取得，该 $l$ 是指数 $3-\eta$ 的宽纪录，故由[荷比比较 (1)](../twoplane/regular.md#结论)
$$
                     b_l/g_l\lesssim B_s/g_s\lesssim c .
$$
用 $l^3g_l\lesssim X_l\le X_t$ 即得 (2)。这里不从 $g_t$ 的上界推出 $X_t\lesssim t^3g_t$。

## 沿半径逐步换一枚普通腿

本节 $x,y$ 均为未定标的点。写
$$
         p_x(F)=V(x,F),\quad H_x(F,G)=\langle z_x^2\bar z_F\bar z_G\rangle,
           \qquad h_x(F,G)=\frac{H_x(F,G)}{p_x(F)p_x(G)}.
$$
令 $U_t$ 为 $Q_t(x)$ 上的均匀概率，$V_t$ 为 $Q_t(y)$ 上的均匀概率。于是 $p_x(U_t)\asymp a_t$。由[一访换端 (3)](../traceaxis/active.md#换端时的两项)，$\sqrt{h_x}$ 满足系数一的三角式。先用[体积窗的一访上界 (3)](../replica/collar.md#不在内尺度要求纪录)得
$$
       h_x(F_x,U_s)\lesssim c,\qquad
       h_x(U_t,U_{t'})\lesssim B_t/a_t
                            \quad(t\le t'\le 2t).
$$
这里 $a_t,a_{t'}$ 固定倍率可比。在 $s$ 至 $D$ 的逐次倍增列用平方根三角及 (2)，求几何和得
$$
       h_x(F_x,U_D)\lesssim_\eta c (D/s)^\eta .                    \tag{3}
$$
再对 $u$ 是距 $x$ 在 $[D/2,2D]$ 中的真点，$H_x(U_D,u)\lesssim B_D a_D$，$p_x(u)\lesssim a_D$，所以
$$
        H_x(F_x,u)\lesssim c (D/s)^\eta p_x(F_x)a_D .              \tag{4}
$$
直接用未除 $p_x(u)$ 的换端式即可，不需远处真点二点下界。换 $x,F_x$ 为 $y,F_y$ 同理。代回定标并对远点加权，得 (1) 首项。末项由 $K(x-y)\le b_D^2$ 和 (2) 直接得到。

## 两个净一荷同时换端

记 $J(F,G)=C(2x-2y+G-F)$，$U=U_D,\ V=V_D$。在 $J(F,G)$ 和 $x-U$ 中冻结一枚共同 $+x$，从 $-F$ 用[标号根式交换 (1)](../reconnect/exchange.md#结论)，得
$$
 \begin{aligned}
   \sqrt{J(F,G)p_x(U)}
       \le{}&\sqrt{J(U,G)p_x(F)}
                +\sqrt{H_y(x,G)H_x(F,U)}\\
             &+\sqrt{K(x-y) C(x+G-F-U)} .                         \tag{5}
 \end{aligned}
$$
最后一项是 $-F$ 与 $+G$ 同时移到另一张表，不能丢掉。先对 $F=F_x,G=F_y$ 用 (5)，再交换两中心对 $J(U,F_y)$ 同样处理。各步均考察
$$
               j(F,G)=J(F,G)/(p_x(F)p_y(G)).
$$
下面说明每次平方根三角的后两项除以 $\sqrt{p_x(U)p_x(F)p_y(G)}$ 后至多为 $C c (D/s)^\eta\sqrt{a_D}$。第二项由 (3)、(4) 即可，若 $G=V$ 则用 $H_y(x,V)\lesssim B_D a_D$。第三项用普通配对
$$
       C(x+G-F-U)
               \lesssim p_x(F)V(G,U)+p_x(U)V(G,F).
$$
此行 $V(\cdot,\cdot)$ 表普通二点。对这里的两种 $G$，有
$$
           V(G,U)\lesssim p_y(G),\qquad
              V(G,F_x)\lesssim p_y(G)p_x(F_x)/a_D .
$$
事实上 $p_y(F_y)\asymp\sqrt{g_s}$、$p_y(V)\asymp a_D$，$V(F_y,U)\lesssim a_D/\sqrt{g_s}$，$V(V,U)\lesssim a_D$，$V(F_y,F_x)\lesssim a_D/g_s$。所以第三项归一后至多为 $C B_D/\sqrt{a_D}$，满足所需上界。最后[两处二荷和两窗 (2)](../replica/collar.md#不在内尺度要求纪录)给 $J(U,V)\lesssim B_D^2 a_D$。这就证明
$$
                  j(F_x,F_y)\lesssim c^2(D/s)^{2\eta}a_D .
$$
还原两真点的单位并除以 $c^2$ 得 (1) 中项。

## 两个伙伴可以另选

设有相互远隔的同级小胞，$w_{ii}=1$，$w_{ij}=w(|x_i-x_j|_\infty)$ 于 $i\ne j$。每个胞均有上述的 $P_i,F_i$。以下 $A_a,B_b$ 是相应胞中的任一种普通腿。若 $a=i$ 要求 $A_a$ 为本地体积窗，$b=j$ 对 $B_b$ 要求相同。对 $i\ne j$ 有
$$
 \begin{aligned}
   \langle z_{P_i}^2\bar z_{A_a}\bar z_{A_l}\rangle
       &\lesssim c\, w_{ia} w_{il},\\
   \langle z_{P_i}^2\bar z_{P_j}^2\bar z_{A_a}z_{B_b}\rangle
       &\lesssim c^2
            ( w_{ij} w_{ia} w_{jb}+w_{ij}^2 w_{ab}).                \tag{6}
 \end{aligned}
$$
第一式中 $A_l$ 同样在 $l=i$ 时为体积窗。第二式在 $a=b$ 时要求 $A_a,B_b$ 不同时为真点。第一式由 (1) 首项及 [一访换端 (3)](../traceaxis/active.md#换端时的两项)，以 $F_i$ 作中间腿。若是未预定的本地体积窗，可先让 $F_i$ 罩住它。第二式用 (5) 的定标版本，将 $A_a$ 换为 $F_i$，再将 $B_b$ 换为 $F_j$。第一项付普通二点因子，第二项用第一式，第三项的普通四点付 $C(w_{ab}+w_{ia}w_{ib})$。在第二次换端后用 (1) 中项。额外若有 $w_{ij}^2 w_{ia} w_{ib}$，因 $w_{ij}w_{ib}\lesssim w_{jb}$ 可归入首项。这里相距固定倍数内的体积窗配对均由普通盒和上控。
