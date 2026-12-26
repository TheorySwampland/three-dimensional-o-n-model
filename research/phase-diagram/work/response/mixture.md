# 全分量的两组实际可达集不用支付体积对数

**研究推导，待复核。** 三维最近邻有限自由格图或偶周期图，任意固定有限 $N\ge2$，$\beta>0$。按[两组可达集](../sign/stiffness.md)取零场实际 $X$ 号 FK，保留原开边，给格边加速率 $|X_i X_j|$ 的独立时钟。起点集 $D,B$ 预选，给定 $A=C_D^a,E=C_B^a$，$A\cap E=\varnothing$。沿用[任意扩大后的最小角代价](../sign/fringe.md)
$$
      I_\downarrow(A,E)=
           \min_{J\supset A,\ T\supset E,\ J\cap T=\varnothing}
                        I(J,T) .
$$
这里 $I(J,T)$ 是两组分别钉成同组同向时，同向比正交多出的对数配分，含两组间的直接键。

## 结论

取 $0\le a<a+s\le1$。有 $c=c(N,\beta)>0$，
$$
 \boxed{\qquad
    \Pr(C_D^{a+s}\cap C_B^{a+s}=\varnothing\mid A,E)
                    \le \exp[-c s^2 I_\downarrow(A,E)] .
        \qquad}                                                     \tag{1}
$$
允许给定两组内部的早期开闭。若 $2\le N\le4$，可取 $I_\downarrow(A,E)=I(A,E)$。因此[条件拉普拉斯上界 (1)–(2)](tilt.md#结论)现在对四分量也成立，常数不依赖体积。其余分量没有在这里去掉最小值。

## 割边留下的真实表面项

按[两次时钟](../sign/stiffness.md#两次时钟导数)的次序，再给定 $T=C_B^t$ 及 $J=C_D^u$，$a\le u\le t\le a+s$，只读仍分离的情形。置
$$
 U=(J\cup T)^c,\quad P=\{i\in U:i\sim J\},\quad Q=\{i\in U:i\sim T\}.
$$
给定外部自旋，记 $s_i=(X_i,V_i),\ r_i=|X_i|$。余域 $U$ 内的自旋律 $\lambda$ 在普通零场铁磁图上多乘
$$
            \prod_{i\in P\cup Q}\exp(b_i^0\cdot V_i-l_i r_i),
 \qquad
 b_i^0=\beta\sum_{j\notin U:\,j\sim i} V_j,\qquad
 l_i=\sum_{j\notin U:\,j\sim i}(\beta+t_j)r_j                       \tag{2}
$$
再归一，$t_j=u$ 在 $J$ 上，$t_j=t$ 在 $T$ 上。事实上每条割边关到相应时刻，符号作用和闭边因子相乘正是 $e^{-\beta r_i r_j}$，喷洒另给 $e^{-t_jr_i r_j}$。两组内部的可达要求、早期记录不再读余域，见[两端的揭示式 (4)](../sign/stiffness.md#两端现有的开图给出余域比较)。$|b_i^0|,l_i$ 一致有界。$P,Q$ 可重叠。

记 $f_i=\beta\,\#\{j\in J:j\sim i\}$，$g_i=\beta\,\#\{j\in T:j\sim i\}$。余域内部按[两列实场](sector.md)计算 $I(f,g)$，则
$$
                   I(J,T)=\beta n(J,T)+I(f,g)
$$
其中 $n(J,T)$ 为直接相邻边数。下文证明
$$
 \boxed{\qquad
              I(f,g)\le C\sum_{i\in P,j\in Q}
                              \Pr_\lambda(i\leftrightarrow j) .
        \qquad}                                                     \tag{3}
$$
右侧只用余域内未喷洒的真实开边，$i=j$ 时计一。

## 在每处混成实垂直场

用[壁场的混合](../sign/probe.md#洞壁因子的实场表示)，令 $\nu_l$ 为以下正测度。$l=0$ 取零点单位质量；$l>0$ 先取
$$
     \frac{l}{2\sqrt\pi}t^{-3/2}
                   \exp[-l^2/(4t)-t]\,dt
$$
再取 $v=\sqrt{2t}\,\xi$，$\xi$ 是 $N-1$ 维标准高斯。则
$$
                      \int e^{v\cdot V}\,d\nu_l(v)=e^{-lr}.
$$
把每个 $(s_i,v_i)$ 的联合先验取为
$$
        e^{(v_i+b_i^0)\cdot V_i}\,d\sigma(s_i)d\nu_{l_i}(v_i)
$$
归一后的概率 $\lambda_i^0$，$\sigma$ 为球面先验。再放回 $U$ 内普通键并归一，所得联合概率记为 $\mathbb P$。其自旋边缘为 $\lambda$，给定 $v$ 后只有实垂直场。

以下两个单点界均对 $i$ 一致，
$$
   \mathbb E_{\lambda_i^0}|v_i|^{1/2}\le C,\qquad
   \mathbb E_{\lambda_i^0}[r_i^2(1+|v_i|)^{2-\delta}]\le C_\delta
                            \qquad(0<\delta<1).                     \tag{4}
$$
确实去掉有界的 $b_i^0$ 后，给定 $s_i,t$ 的高斯均值为 $2tV_i$，协方差 $2t I$，权中 $e^{-t}$ 换成 $e^{-t r_i^2}$。$t\le1$ 的总质量和这两项矩有界，由混合的总积分及有界高斯矩即可。$t\ge1$ 时，$r_i^a e^{-t r_i^2}$ 的球面积分为 $O(t^{-(1+a)/2})$，$a=0,2$。这是因 $r_i$ 的先验在零附近有界。于是两项只需积 $t^{-3/2}$ 与 $t^{-1-\delta}$。单点归一化常数一致离零。此处第二项若直接取 $\delta=0$ 会留下对数。

## 为任意大垂直场选独立的目标场强

按任一预选顺序，在 $\mathbb P$ 下逐处读取 $W_i=|v_i|$，用独立均匀数在原子内随机化分位数。令 $U_i$ 为 $W_i$ 在给定所有前读值下的上尾分位数。即 $U_i$ 在严格大于 $W_i$ 与大于等于 $W_i$ 的两个条件尾概率之间均匀取值。所有 $U_i$ 相互独立且各自均匀于 $(0,1)$。已引入的原子内随机数也视作记录。给定全部 $v$ 和这些随机数时，自旋条件核不变。

令 $U_i^0$ 用 $\lambda_i^0$ 的边缘上尾和同一枚原子内随机数计算。给定 $i$ 以外的所有成对变量，单点条件密度相对 $\lambda_i^0$ 介于固定的两正数间，因为最多六条普通内键。因此只给定前读值后仍有
$$
                   cU_i^0\le U_i\le C U_i^0,\qquad
                   U_i\le C(1+W_i)^{-1/2}.                         \tag{5}
$$
第二项用 (4)。每个 $U_i^0$ 在自己的单点先验下均匀。

对 $P$ 上每个位置，将其全部垂直场 $b_i^0+v_i$ 记在第一组，$Q\setminus P$ 的垂直场记在第二组。对第一组令 $f_i'=f_i U_i^{-1/16}$，在 $Q\setminus P$ 上令 $g_i'=g_i U_i^{-1/16}$。在 $P\cap Q$ 保持 $g_i'=g_i$，未施场处仍取零。所有这些放大倍数彼此独立，六次矩有统一上界。由[乘积扇区比较 (2)](product.md#乘积扇区内独立改变许多场强)，
$$
                           I(f,g)\le C\,\mathbb E I(f',g').         \tag{6}
$$
这是先对 $v$ 及分位数随机化平均后的比较，无须给定 $v$ 后仍有独立性。

## 积分掉两个端点的费用

在 (6) 右边逐份用[两端开半球式 (2)](sector.md#任意垂直场表)。付有垂直场一组的系数至多为
$$
            L_i=C\big[(U_i^0)^{-1/16}
                                 +(1+W_i)^{2-1/32}\big] ,
$$
由 (5) 和每个非零 $f_i,g_i\in[\beta,6\beta]$ 即得。无垂直场的重叠组只付固定常数。按 (4)，
$$
                      \mathbb E_{\lambda_i^0} L_i r_i^2\le C .        \tag{7}
$$
其中已包括原子内的独立随机数。

给定全部垂直投影，令 $G^r(i,j)$ 为余域自由符号二点。它等于条件 FK 连通概率，$X_i X_j$ 的条件均值为 $r_i r_j G^r(i,j)$。对 $i\ne j$，以 $G^*(i,j)$ 记将两处振幅均设为一后的同一读数。有
$$
   G^r(i,j)\le C r_i r_j G^*(i,j),\qquad
   G^r(i,j)\ge c G^*(i,j)\quad(r_i,r_j\ge1/2).                       \tag{8}
$$
首式展开符号分子，每个端点度数为奇，至少带一个对应振幅。将两振幅抬到一时分母只改变有界倍。第二式可用高温偶图展开，奇点集为 $i,j$ 的边子集在每个端点至多用六边，相关的每个 $\tanh$ 因子均保留固定比例，分母只减。

固定其余成对变量，$i,j$ 的条件律相对两份独立先验的密度有统一的上下界。由 (7)–(8) 得
$$
 \mathbb E[L_i L_j r_i r_j G^r(i,j)]
                    \le C\mathbb E G^*(i,j)
                    \le C'\mathbb E G^r(i,j).
$$
重叠的 $i=j$ 项只需 (7) 一次。因而 (6) 中的每一对费用都由 (3) 右边对应项的固定倍数支付，证明 (3)。

## 再用实际时钟

将 (3) 对给定 $A,E,J,T$ 后的外部资料平均，加上直接键。按[两次时钟导数](../sign/stiffness.md#两次时钟导数)，得到
$$
          M'(u)+C M(u)\ge c I_\downarrow(A,E),\qquad
          M(u)=\mathbb E[n(J,T)\mid A,E,T].
$$
这里割边时钟速率中的两个额外振幅用[给定开闭的单点下界](../sign/stiffness.md#两端现有的开图给出余域比较)补回。两次积分如[任意分量的时钟](../sign/fringe.md#时钟)即得 (1)。对于二、三分量用[硬钉扩张](../sign/stiffness.md#曲率及两端扩张)，四分量用[两块扩张](../sign/block.md#两端角代价)即可去掉最小值。四分量在[标记试验](../sign/block.md#实际标记的后果)中用 (1) 代入，去掉其中的体积对数。
