# 固定热密度产生的二次起压

**研究定理，推导待复核。** 原 GG，$m(s)=h_*(s)$ 为[恒源平台半宽](../current/width.md#结论)。本页固定一枚满足
$$
 \begin{aligned}
        P(t+x)&=P(t)+r x+\tfrac12 C x^2+o(x^2),\\
        m(t+x)&=m-d_0 x+o(|x|),\qquad m=m(t)>0
 \end{aligned}                                                       \tag{1}
$$
的质量 $t$，$C<\infty$。因[热压强的强凸性](../current/strict.md#结论)，$C>0$。这两条展开在正平台区内几乎处处成立，第二条只用 $m$ 随质量不增。

## 结论

若原恒源磁密度在 $m$ 处有非零右起跳，则 $d_0>0$，且[真实固定热密度](dualheat.md#真实热密度约束)的磁压强和磁代价有
$$
     \boxed{\begin{aligned}
       \mathcal G(r,(m+h)n)&=\frac C{2d_0^2}h^2+o(h^2),\\
       \mathcal A(r,bn)&=m b+\frac{d_0^2}{2C}b^2+o(b^2),
     \end{aligned}}                                                  \tag{2}
$$
$|n|=1$，$h,b\downarrow0$。特别，固定热密度以后，起压右侧所有磁斜率均为 $C h/d_0^2+o(h)$。这加强[起跳消失](rounded.md#结论)，没有要求非零起跳随质量持续。

更一般地，(2) 对所有满足 (1)、$d_0>0$ 及
$$
             A(t,bn)=m b+o(b^2)\qquad(b\downarrow0)                \tag{3}
$$
的质量都成立。这里 (3) 等价于 $G(t,(m+h)n)/h^2\to\infty$，允许起压时没有跳跃。确实二者扣去支持线后的函数在非负轴上互为共轭。若 (3) 成立，对 $G$ 试任意固定正倍数的 $h$ 为密度即可。反向在给定小密度时用 $G(t,(m+h)n)\ge K h^2$ 对充分小 $h\ge0$ 成立，再送 $K\to\infty$。共轭只须考虑小 $h$，因为 $m$ 是平台右端。

热磁同时移动时还有以下局部一致的极限。令 $\epsilon\downarrow0$，$\rho,v\in\mathbb R,\ y\ge0$，则
$$
   \boxed{\begin{aligned}
       \epsilon^{-2}\mathcal G(r+\epsilon\rho,(m+\epsilon v)n)
            &\longrightarrow \frac1{2C}(\rho+C v/d_0)_+^2,\\
       \epsilon^{-2}\big[\mathcal A(r+\epsilon\rho,\epsilon y n)
                                                 -m\epsilon y\big]
            &\longrightarrow \frac{d_0^2}{2C}y^2
                                              -\frac{d_0}{C}\rho y .
   \end{aligned}}                                                    \tag{4}
$$
固定热密度、磁源同时取上行参数时，给出的热拉格朗日乘子 $s$ 及磁斜率 $b$ 满足
$$
           \frac{s-t}{\epsilon}\to\min(\rho/C,-v/d_0),\qquad
                \frac b\epsilon\to\frac1{d_0}(\rho+C v/d_0)_+ .
                                                                    \tag{5}
$$
这些是凸变分意义的斜率和乘子，包括同一极值点的全部选择。

## 低磁密度的热斜率

若有非零起跳 $b_*>0$，则 $A(t,bn)=mb$ 在 $[0,b_*]$ 取等，从而 (3) 成立。又由[非零热增量 (4)](strictflux.md#对两种磁费用的约束)，$d_0\ge c b_*^{p_0-1}>0$。

现按一般条件证明 (4)。对给定小 $b>0$，$q(s,b)=P(s)-A(s,b n)$ 是凸函数，取 $r_b\in\partial_s q(t,b)$。由凸支撑及 $A(t+x,bn)\ge m(t+x)b$，
$$
       (r_b-r)x\le\tfrac12 C x^2 +d_0 b x
                              +o(x^2)+o(b|x|)+o(b^2).
$$
取 $x=\pm\delta b$，先送 $b$ 至零，再送 $\delta$ 至零，得到一致于所有选择的
$$
                     r_b=r+d_0 b+o(b).                             \tag{6}
$$
在有跳跃处，[共存线的热斜率 (4)](coexistence.md#起压边界)已经给出精确等式。这里 (6) 还允许磁代价严格高于其支持线。

## 先在质量上极小化

写 $r_\epsilon=r+\epsilon\rho$ 和 $h_\epsilon=m+\epsilon v$。由[热密度约束公式 (1)](dualheat.md)，
$$
       \mathcal G(r_\epsilon,h_\epsilon n)
          =\min_s
           \{P(s)-s r_\epsilon+P^*(r_\epsilon)+G(s,h_\epsilon n)\}.
                                                                    \tag{7}
$$
不含 $G$ 的部分在 $s=t+\epsilon z$ 为
$$
                \tfrac12 C\epsilon^2(z-\rho/C)^2+o(\epsilon^2).
$$
确实 $P^*$ 的极大点由局部强凸性落在 $t+O(\epsilon)$，在该段上直接以 (1) 的二次展开取最大即可。固定有界的参数列，任何极限中 $v+d_0 z<0$ 的试值均在平台内，$G=0$。因此 (7) 右侧至多为 $O(\epsilon^2)$，每个极小点也必为 $s=t+\epsilon z$ 且 $z$ 一致有界。

对这样的极小点，试一枚密度 $b=\epsilon M$，$M>0$ 任意固定。从 $q(s,b)$ 在 $t$ 的支撑式得
$$
 \begin{aligned}
        \mathcal G(r_\epsilon,h_\epsilon n)
            &\ge h_\epsilon b+P(t)-A(t,bn)
                      +\epsilon z r_b-s r_\epsilon+P^*(r_\epsilon)\\
            &=\epsilon^2\left[M(v+d_0z)+\frac{\rho^2}{2C}-z\rho\right]
                                                    +o_M(\epsilon^2),
 \end{aligned}
$$
其中用了 (3)、(6)。送 $\epsilon$ 至零，再令 $M$ 任意大，知每个极限必有 $v+d_0z\le0$。因此除以 $\epsilon^2$ 后的极小值被夹在
$$
                     \min_{v+d_0z\le0}\frac C2(z-\rho/C)^2
$$
的两侧。这个半轴投影问题有唯一极小点，给 (4) 第一式和 (5) 第一式。所有论证可沿任意有界收敛参数列进行，故为局部一致。磁斜率用凸差商及极限对 $v$ 处处可微，得到 (5) 余式。

最后取磁共轭。减掉 $m\epsilon y$ 并除以 $\epsilon^2$ 后，目标为 $v y$ 减去 (4) 第一行左侧。对给定有界的 $\rho,y$，只需用一段固定有界的 $v$。确实平台右端
$$
         m(\tau(r_\epsilon))=m-\epsilon d_0\rho/C+o(\epsilon)
$$
位于所述尺度内，再低的源对 $y\ge0$ 不增加目标。向上取足够大的固定 $v$，由 (5) 第二式，其斜率超过 $y$ 的给定上界。故极大值限在固定紧区间，计算二次共轭即得 (4) 第二式。取 $\rho=0$ 得到 (2)。
