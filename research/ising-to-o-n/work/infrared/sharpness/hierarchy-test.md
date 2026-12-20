# 多个层次块的任意内部有符号测试

取 $N=d+1\ge3$，有限零场单位球面铁磁图，指定两个不同点 $p,q$。在任意两端背景网络外，并联若干相互独立的内图。每张内图有一个非负窗口 $U$，只通过
$$
                    (\alpha\sigma_p+\beta\sigma_q)\cdot S_U,
                \qquad S_U=\sum U_i\sigma_i,\quad \alpha,\beta\ge0
$$
接触两端。每个内图和它的指定窗口按[层次构造](../../dimer-hit/cubic/hierarchy.md#构造与结论)取得。从带正权的单点开始，可以对独立直和的各个窗口作正缩放再合并，也可以对当前指定窗口加 $t|S_U|^2/2$，其中 $t\ge0$。允许有限多次操作和固定点数的极限。不同内图可有不同构造及不同接入强度。

**结论。** 对任意实列 $w$，支撑允许在 $p,q$ 和各张内图的**任意内部点**上，均有
$$
     \operatorname{Cov}(C_{pq}, |S_w|^2)
           \le\frac2N G_{pw}G_{qw}.
$$
这里 $C_{ij}=\sigma_i\cdot\sigma_j$，$G_{ij}=\mathbb E C_{ij}$。若测试在每个内图内仅取其指定窗口的实倍数，[整块的比较](../../dimer-hit/cubic/hierarchy.md#以整块为中间读数)有更强的增广系数。本页给出的普通系数允许各个测试权独立变化。

**证明。** 固定两端 $\sigma_p=P,\sigma_q=Q$，记 $x=P\cdot Q$。对单个块置
$$
    L=\alpha P+\beta Q,\qquad z=|L|^2/2,\qquad
    \mathbb E_L S_w=L g_w(z),\qquad V_w(z)=\operatorname{trVar}_L S_w .
$$
本段的 $w$ 仅取于该块。记 $f=g_U,\ h=-f',\ c_w=-g_w'$，撇号对 $z$ 微分。设 $U$ 非零且两强度正。该块给角权的对数导数为 $H=\alpha\beta f$。由[层次模型的迹方差估计 (1)](../../dimer-hit/cubic/hierarchy.md#构造与结论)，
$$
                -\frac{d}{dx}V_w(z)
                       \ge d\,\alpha\beta\,\frac{c_w^2}h .
$$
又 $f-2zh$ 是沿 $L$ 的纵向方差，故 $2zh\le f$。写条件均值为 $A(x)P+B(x)Q$，则
$$
             \left|\frac{dA}{dx}P+\frac{dB}{dx}Q\right|^2
                         =2z(\alpha\beta)^2 c_w^2 .
$$
上述三式正好给出[可并联的导数条件 (2)](parallel-edge.md#条件分布的一个充分条件)。各块相加后再用[全部实际两端核的标量估计](stein-angle.md)，即得结论。背景网络不存在测试时，只在总的 $H$ 中加非负项。零强度可取连续极限，空窗口对应的独立图也可直接略去。

同一证明适用于任意内图与非负窗口，只须沿该窗口的实场满足 $h>0$ 和上面的迹方差估计。此处没有给出一般内图的这一输入。
