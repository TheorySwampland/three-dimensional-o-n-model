# 一个完整远窗使同向插入的幂超过命中门槛

**原格推导，待复核。** 沿用[同向磁腿的插入](packet.md)及 W、H。$x$ 可为任意弱端，$y$ 则取位于完整区域中的一枚普通远窗 $Y$。具体取 $Y$ 为 $6s e_1+Q_{\lfloor s/8\rfloor}$ 上的均匀概率。$x$ 可在这一带内外任意位置。只在完整空间要求最近邻原耦合。

## 结论

给定
$$
   \tau-1 < p < 2\gamma-(D_2-q),\qquad q=2\Delta,\quad \tau=3-D_2 .
$$
区间非空，因为 $2-q<1<2\gamma$。可选择固定的 $m,B,\eta,A$，对所有充分大的 $K$ 作如下构造。保留 $Q_{L(K)s}$ 完整，$L(K)$ 是有限常数，允许依赖 $K$。对 $s$ 充分大，能为每座 $J$ 选择[插入条件 (1)](packet.md#几何和读数)的 $U,V,k$，使
$$
 \boxed{\qquad
    \frac{b_r}{g_r \Gamma_s}\sum_J |10J| R_J
                       \le C K^{-p} H_0 .
 \qquad}                                                            \tag{1}
$$
特别可以直接用于全格普通桥。由[插入估计 (2)](packet.md#结论)，
$$
      \frac1{\Gamma_s}\sum_J
         \int T_{10J}\mathbf1_{\{\widehat F_{k,J}\ge F_{k,J}/2\}}\,d\mu
                     \le C K^{-p} H_0 .                             \tag{2}
$$
这里在每座小盒都只检查自己的一组固定磁矩。常数 $C$ 对 $K$ 一致，$m$ 在 $K$ 以前固定。若 $x$ 在 $Q_{10s}$ 外，还可用[同页 (3)](packet.md#结论)，其中 $\Lambda(r)$ 的系数至多 $C K^{\tau-1-p}$。这只是一步，下一层的两端可能都处于削弱区。

## 同时选阶数和稍宽的窗

固定 $A$ 严格介于 $p+D_2-q$ 与 $2\gamma$ 之间。取 $\eta,\epsilon>0$ 充分小，使得
$$
 \begin{split}
   &\eta\Delta<A<2\gamma(1-\eta)-\eta\Delta,\\
   &p<A-2\epsilon-\eta\Delta-(D_2-q).
 \end{split}                                                       \tag{3}
$$
记 $d=\lfloor sK^{-\eta}\rfloor$。先在完整全格上操作。对每一个 $J$，令 $U_j,V_j$ 分别为
$$
            Q_{4^j d}(\xi_J),\qquad
            6s e_1+Q_{\lfloor s/8\rfloor+4^j d}
$$
上的均匀概率。用 $F^\infty_{l,j}=C_\infty(lU_j-lV_j)$ 和 $f^\infty_{l,j}=F^\infty_{l,j}/(a_d a_s)^l$。下文只用固定有限个 $j,l$，使 $4^j d\le s/8$。

对任意固定 $j,l$，以及[硬接线谐波指数](../smoothing/ladder.md)的任一 $0<\sigma_l<\lambda_l$，有
$$
                f^\infty_{l,j}\lesssim_{l,j,\sigma_l}
                                       K^{-\eta\sigma_l}.
$$
确实在 $\partial Q_{\lfloor s/2\rfloor}(\xi_J)$ 先预测内窗的 $l$ 次幂，用[共同转角 (2)](../wire.md#两张角表的共同转角)付 $\le C_{l,j}(d/s)^{\sigma_l}$。余下两窗的绝对矩由 Cauchy 与复 Wick 估到 $C_{l,j}(a_da_s)^l$。共同转角的有限图式以及 $\lambda_l/l\to\infty$ 在此只用 H 的柱曲率。

故可固定 $m$ 使 $\eta\sigma_m>Am+1$，再固定整数 $D>Am/\epsilon+2$。在 $0\le l\le m,\ 0\le j\le D$ 上最大化
$$
                     K^{Al-\epsilon j} f^\infty_{l,j} .
$$
最大值至少一。$K$ 充分大时不能在 $l=m$ 或 $j=D$，也不能在 $l=0$，因 $f^\infty_{1,0}\gtrsim K^{-\eta\Delta}$。在最大位置 $(k,j)$ 有
$$
 \begin{gathered}
 f^\infty_{k,j}\ge K^{-Ak},\qquad
 f^\infty_{k-1,j}\le K^A f^\infty_{k,j},\\
 f^\infty_{k,j+1}\le K^\epsilon f^\infty_{k,j},\qquad
 f^\infty_{k+1,j+1}\le K^{-A+\epsilon} f^\infty_{k,j}.              \tag{4}
 \end{gathered}
$$
取 $U=U_j,\ V=V_j$。这里既要丢一枚探针时不放得太大，也要补一枚时付够损失。

对 $Q_{L(K)s}$ 完整的图，$(k,j)$ 仍按全格选择。当前图的 $F_k$ 满足
$$
                   F_k\ge F^\infty_{k,j}/2 .                       \tag{5}
$$
事实上在全格只保留全部探针都留在完整空间内的部分，削弱外部后各项只会增重，见[保留软端占据](../arm/transfer.md#保留软端占据)的真空比比较。指定一对连接的腿，先读出一条离开完整空间的路，用[六面退出界](../channel/landing.md#两种端点的命中界)付 $C g_{\lfloor L(K)s/4\rfloor}$，其余腿在原图按 Wick 至多付 $C_m g_s^{k-1}$。对固定 $K$ 由 (4) 和正规变化，$L(K)$ 充分大则这点损失至多所需的一半。可以先在大自由穷竭图证明再取全格值。又 $F_{k-1}\le F^\infty_{k-1,j}$，故[插入条件 (1)](packet.md#几何和读数)成立。这里允许 $L(K)$ 很大，只在 (5) 使用。

## 一枚和两枚定点

以下两式统用全格值，暂写 $U=U_j,V=V_j$。对 $a,b\in10J$ 有
$$
 \begin{aligned}
 C_\infty(a+kU-kV-Y)
               &\le C_m F^\infty_{k+1,j+1},\\
 C_\infty(a+b+(k-1)U-kV-Y)
               &\le C_m K^\epsilon F^\infty_{k+1,j+1}.             \tag{6}
 \end{aligned}
$$
$Y$ 在负端中可以换成 $V$。第一式把全组同时平移，令 $a$ 均匀落在 $Q_{4^jd}(\xi_J)$。给出平移量时，其余腿的分布都由稍大一档的均匀概率乘固定常数上盖。这里只需 $10r\le d$。由平移不变性及磁矩的非负性即得。相同证明适用于 $k$ 阶的一枚定点。

为证第二式，将左边乘 $F^\infty_{k,j}$，两份中的标签独立。以第一份减第二份，在[差向开迹](../../large-charge/dipole.md#输入和交换)中从 $b$ 出发。

* 到第二份的正腿 $u$ 时，两份交换 $b,u$，两边分别为 $k+1,k$ 阶，各有一枚定点。
* 到第一份的负腿 $v$ 时，$b,v$ 同时移到第二份。两边分别为 $k,k+1$ 阶，也各有一枚定点。

每个输出里所有随机位置只用一次，故求和后两份仍可分开。重合定点也以两个标签操作。两项均由 $C_m F^\infty_{k,j+1} F^\infty_{k+1,j+1}$ 上盖。再用 (4) 除回即可。这个步骤允许两枚同号定点任意靠近，没有把 $a,b$ 当成在较大档内独立均匀。

## 保留一根任意弱腿

给定 $a,b\in10J$，计算 $C(a+b-x-Y+P_k)$。按实际配偶中去往 $x$ 的普通腿分类，先读这一条。余项的全部标签都在完整空间里，可放大到全格。若是 $a,b$ 中之一去往 $x$，余项用 (6) 第一式。若是 $U$ 的一枚正腿，余项用第二式。实际弱端始终量在原图。结合 (4)–(6) 得
$$
  R_J\le C K^{-A+2\epsilon} a_d a_s
           \big[G(x,\operatorname{unif}(10J))+G(x,U)\big].          \tag{7}
$$
$U$ 随盒心及所选宽度而变，但由 $U_i\le C/d^3$ 及 $J$ 的有界重数，$\sum_J |10J|U_i\le C$，只计距 $i$ 不超过 $4^D d$ 的盒心即可。

还有
$$
       \operatorname{Av}_{w\in Q_{10s}} G(x,w)
                    \lesssim G(x,Y)\lesssim H_0 .                  \tag{8}
$$
第一步是[完整内窗至弱端](../arm/transfer.md#真实外端)的逐点下界，允许 $x$ 在窗内，见[两枚端点](../wire/pair.md#两枚端点可在窗内或取场点)。第二步取 $Q_s$ 中距 $x$ 至少 $s/4$ 的点 $i$，这些点数至少 $c s^3$。由[未动管的一访 (1)](../arm/onepanel.md#只有一端和观察点之间需要保留完整管)得 $C(2i-x-Y)\gtrsim b_s G(x,Y)$，在这些 $i$ 求和即得。$x$ 自带的振幅可同乘。

用 (7)、(8) 估计 (1) 左边，至多
$$
       C K^{-A+2\epsilon}\,
         \frac{b_r/g_r}{b_s/g_s}\,\frac{a_d}{a_s}\,H_0 .
$$
固定 $K$ 先令 $s$ 足够大，后两个比例之积至多
$2 K^{D_2-q+\eta\Delta}$。由 (3) 即得 (1)。

若把 $Y$ 换为另一枚可能任意弱的点，在 (7) 先读去往 $x$ 的一腿后，余项仍带弱端，不能直接用 (6)。保留该端真实读数的相对上界以及使 (5) 只用固定完整比例，是在此法中迭代所需的两处改进。
