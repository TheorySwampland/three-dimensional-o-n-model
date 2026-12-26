# 抽去指定条数的贯穿后，角压强损失有指数矩

**研究推导，待复核。** 单份 XY 的实际贯穿可直接由相对角配分求导选出。应用[不同开路的逐次抽取](distinct.md)后，剩余图在任何固定的非对向转角下仍保留原角压强，扣除量按已抽的条数有一致指数矩。这里不假设开路的空间位置或长度。

## 有限图公式

如[不同开路](distinct.md#有限图)取两组非负标签 $u,v$，$h=u+v$。令 $F(c)$ 是相对角余弦为 $c$ 的配分，$F_p(c)$ 表所有顶点乘振幅 $p$ 后相同的量。实际读数和场都含振幅。置
$$
         H(c)=\log\frac{F(1)}{F(c)},\qquad
         T=\frac{F'(1)}{F(1)}=K_h(u,v)
$$
及余图对应量 $H_p,T_p$。

取 $k\ge1$，$F^{(k)}(1)>0$。在原图实色配对表上有序标出 $k$ 条互异贯穿，按所有这样的选择计数后归一。按标号依次用 Beta 积分抽去它们，记最终振幅为 $p$，此律下期望用 $\mathbb E_k$。$k=1$ 即真实的 $\mu_{uv,h}/T$。对 $-1\le c\le1$ 有
$$
 \boxed{\qquad
       \mathbb E_k e^{H(c)-H_p(c)}
          =\frac{F^{(k)}(c)}{F(c)}
                          \frac{F(1)}{F^{(k)}(1)} .
 \qquad}                                                            \tag{1}
$$
差 $H(c)-H_p(c)$ 逐表非负，由[相位单调性](../../lee/phase/rayleigh.md#任意偏移的比较)。确实实色展开中跨端的每条路给一份 $c$，同端给一，故 $F(c)/F(1)=\mathbb E c^N$，其中 $N$ 为实际贯穿数。求导选出 $k$ 条后，被选的路不再带角因子，其余路仍按各自端标签计。抽路后的余表正是 $F_p(c)/F_p(1)$。所以 $F^{(k)}(c)/F^{(k)}(1)=\mathbb E_k[F_p(c)/F_p(1)]$，得到 (1)。固定有限图上配对总边数有全部固定指数矩，故求导在所用范围内合法。

## 指数尾与均值

由[角配分零点](../../lee/phase/angle.md#相对转角的零点)，$-1<c\le1$ 时有
$$
            \mathbb E_k e^{H(c)-H_p(c)}
                                  \le \left(\frac2{1+c}\right)^k .   \tag{2}
$$
在有限截断上，$F^{(k)}(c)/F(c)$ 等于参数
$p_j/(1-p_j+p_j c)$ 的 $k$ 阶初等对称函数乘 $k!$，$0<p_j\le1/2$。每个参数至多为它在 $c=1$ 的值乘 $2/(1+c)$。角配分及导数取截断极限即得 (2)。因此例如在直角上，任意 $t>0$ 有
$$
              \Pr_k\{H(0)-H_p(0)\ge k\log2+t\}\le e^{-t}.
$$
在 (2) 送 $c\uparrow1$，除去常数项再除以 $1-c$，由 Fatou 得
$$
                       \mathbb E_k(T-T_p)\le k/2 .
$$
还可保留均值的准确值。按[同一抽取](distinct.md#有限图)再标一条贯穿，
$$
    \mathbb E_k T_p
          =\frac{F^{(k+1)}(1)}{F^{(k)}(1)}
          =\frac{\mathbb E (N)_{k+1}}{\mathbb E (N)_k}.
$$
特别地写 $Q$ 为一份物理有向流的第二标签净荷。由 $F(\cos t)/F(1)=\mathbb E e^{\mathrm i t Q}$ 及 $F(\cos t)/F(1)=\mathbb E (\cos t)^N$，有
$\kappa_4(Q)=3\operatorname{Var}N-2T$。结合[双流净荷的非负四阶量](../amplitude/share.md#净荷的四阶量)，
$$
 \boxed{\qquad
    \mathbb E_1(T-T_p)=1-\frac{\operatorname{Var}N}{T}
             =\frac13-\frac{\kappa_4(Q)}{3T}\le\frac13 .
 \qquad}                                                            \tag{3}
$$

## 用在无界纪录

对任何 $0<\delta<2$ 及 $r>0$，用 $c=-1+\delta$ 及[全角二次夹逼](../../walsh/finite/opposite.md#两端全角范围)，
$$
        \Pr_k\{H_p(c)<(2-\delta)T-k\log(2/\delta)-r\}
                                                        \le e^{-r}.
$$
因 $H_p(c)\le\pi^2 T_p/2$，这对余图给指数例外概率的固定比例下界，即使 $k$ 是 $T$ 的一个充分小的固定倍数。若只需 $T_p/T\to1$ 依概率成立，$k=o(T)$ 时用均值界即可。以上 $k$ 条路共同按下降阶乘偏置，不同于每次都单独把当前开路律归一。
