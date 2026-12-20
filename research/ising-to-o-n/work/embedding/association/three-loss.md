# 第二根腿在普通链上的逐点损失与三荷控制

取三维最近邻铁磁 XY 的零场自由态。有限图可取任一有限连通子图，边强度均为 $\beta>0$。记
$$
   G_{xy}=c(x-y),\qquad H_{xy}(i)=c(2i-x-y),\qquad K_{iw}=c(2w-2i).
$$
这里 $c(P)=\langle e^{\mathrm iP\cdot\theta}\rangle$，荷表内位置表示单位荷。无限格取任一 $\beta_\chi\le\beta\le\beta_m$，采用[一荷远端](../../xy-threshold/separation.md)的 $a_P$，写
$$
 A(w-i)=a_{2w-i},\quad t(w-i)=A(w-i)/G_{iw},\quad
                         D(w-i)=a_{3w-2i}.
$$
$D$ 读一个三荷、一个二荷以及一枚反向远腿。以下常数只依赖 $\beta$。

## 结论

记 $G_{i\infty}=1$，且按此规则约定
$$
 H_{x\infty}(i)=A(x-i),\qquad H_{\infty\infty}(i)=0,\qquad
 c(3w-2i-\infty)=D(w-i).
$$
取 $x,y\ne i$，允许 $x=y$，在无限格允许其中任意一个或两个为 $\infty$。有非负的逐点分解
$$
 \boxed{\begin{aligned}
    G_{ix}G_{iy}-\tfrac12 H_{xy}(i)&=\sum_w d_w(x\mid y),\\
    0\le d_w(x\mid y)&\le C_\beta G_{wx}\,c(3w-2i-y).
 \end{aligned}}                                                         \tag{1}
$$
分解中 $x$ 是普通链的目标，$y$ 是随着该链逐步削弱的腿，单项不要求交换对称。更有
$$
 \boxed{\quad
       c(3w-2i-y)\,G_{iw}
             \le K_{iw} H_{iy}(w),\qquad
       D(w-i)\le K_{iw}\,t(w-i).
 \quad}                                                                \tag{2}
$$
特别 $d_w(\infty\mid\infty)$ 是概率分布，任一集合 $S$ 上的质量至多 $C_\beta\sum_{w\in S}K_{iw}t(w-i)$。与[两条独立桥上的 Jensen 界](jensen.md)相较，这里估计的是加法损失。估计单点时，先前走过的全部步和当前额外的两枚荷都在同一张图中计费。

## 按实际时间展开

半径 $p_v=\sqrt{q_v}\in(0,1]$ 把边强度改为 $\beta p_v p_u$，上标 $p$ 表示此图。只改有限多个位置时，置
$$
       F_{uv}(q)=p_u p_v G^p(u,v),\qquad
       F_{u\infty}(q)=p_u\lambda_u(p),\qquad
       \lambda_u(p)=\lim_{b\to\infty}G^p(u,b)/G(0,b).
$$
$F_{uu}=q_u$。沿从 $i$ 出发的普通链，令 $T_v(s)$ 是时刻 $s$ 以前在 $v$ 的实际耗时，$q_v(s)=1-T_v(s)$，当前位置为 $I_s$。只在链实际运行时读 $I_s$。$F_{iy}(q(s))$ 非增，由 Ginibre 和端点因子可知。对 $y=\infty$，在任意固定有限组改动的正半径上仍可逐点微分。事实上先对有限远端求导，端点以外的导数是两点积协方差乘以边强的导数。除以 $G(0,b)$ 后各项用一荷极限，有限支撑改动的参数在任意紧正区间时有一致上界，由 [Ginibre 与定荷移位](../energy.md#有界电荷的局部换位)或逐边 Fourier 展开可得。极限连续也可用[单源](source-tail.md)在有限条边上的生成函数表示。故微积分基本定理可传到极限。

取普通链从 $i$ 至 $x$，带实际时间，用 $\mathbb E_{ix}$ 表示其归一期望。令
$$
  d_w(x\mid y)=G_{ix}\mathbb E_{ix}\!\int
       \mathbf1_{\{I_s=w\}}\partial_{q_w} F_{iy}(q(s))\,ds .
$$
同一点的多次停留都计入。对整条有限链或无限臂求和，链末值期望乘 $G_{ix}$ 都恰为 $H_{xy}(i)/2$。两端有限时用[插入第二根腿](jensen.md#一次削弱的代价)，仅 $y=\infty$ 时用[额外远腿](exact-cost.md#用一次切开插入第二根远腿)，仅 $x=\infty$ 时用[整条后段移根](../../xy-threshold/remaining.md#从时钟到一阶矩)。两个都是 $\infty$ 时链末值是 $p_i\Lambda_i(p)$，由[最后离盒](last-exit.md#结论)几乎必然为零。这里 $p$ 是整条臂的剩余半径。非负积分的 Tonelli 定理给 (1) 第一式。

在时刻 $s$ 切开，前段是以 $w$ 为终点的完整普通链，终点的一份停留仍须保留。后段在前段留下的半径上求和，恰给 $F_{wx}$，见[两次切开的第二种方法](ordered-time.md#一条链上两个时刻的两种切法)。故
$$
       d_w(x\mid y)
        =G_{iw}\,\mathbb E_{iw}
                  \big[F_{wx}(q)\partial_{q_w}F_{iy}(q)\big].             \tag{3}
$$
此时期望内的 $q$ 是整条 $i\to w$ 有限桥的剩余平方半径。对 $x=\infty$，也可先只取确定的有限前段步列及时间，在末点 $w$ 的这次停留内放入切口，按[普通臂的前缀密度](../../xy-threshold/arm.md#条件于任何有限前缀)把切口后的全部续段求和。其质量就是 $p_w\lambda_w(p)$，最后非负求和放开前段。$w=i$ 时用两枚同址外腿的根闭迹解释前段。

## 同图内再放两枚荷

先设 $x,y$ 都有限。$w=i$ 用 (1) 第一式直接得所需界。$w\ne i$ 时，由[点积能量比较](../energy.md#精确比较)，
$$
  \partial_{q_w}F_{iy}
    \le \mathbf1_{\{w=y\}}\frac{p_i}{2p_w}G^p(i,w)
       +\frac{\beta p_i p_y}{4p_w}\sum_{j\sim w} p_j c^p(w+j-i-y).
                                                                            \tag{4}
$$
邻边与原腿有重合也可用。另有 $F_{wx}\le p_w G_{wx}$。第一项乘入 (3) 后至多为
$$
       \tfrac12 G_{wx}\mathbf1_{\{w=y\}}
                         G_{iw}\mathbb E_{iw}\big[p_iG^p(i,w)\big].
$$
第二项中每一邻边所需估计的是
$$
         G_{iw}\mathbb E_{iw}\big[p_i p_y p_j c^p(w+j-i-y)\big].
$$
这两式都缺一枚 $p_w$ 才能直接放入余图。下面说明如何补回。

固定普通桥步列和其余各点时间。若桥在 $w$ 有 $m\ge1$ 次停留，则 $t=1-q_w$ 的密度正比于 $t^{m-1}Z_p$，其中 $Z_p$ 表示按剩余半径取真空配分函数。无穷格可用与未改图的真空比。上面两期望内的因子 $B$ 都随 $q_w$ 不减，且非负。$Z_p$ 也随 $q_w$ 不减。用一维同调性及 $\sqrt{1-t}\ge1-t$，在固定的其余条件下有
$$
                         \mathbb E B\le (m+1)\mathbb E[p_w B].           \tag{5}
$$
确实基准密度 $mt^{m-1}$ 对 $1-t$ 的均值就是 $1/(m+1)$。

将普通桥反读为从 $w$ 至 $i$。对任一带标记的中性荷表 $P=\sum_l\epsilon_l u_l$，$\epsilon_l=\pm1$，单链时间密度给
$$
           G_{iw}\mathbb E_{iw}
             \left[(1+m)\Big(\prod_l p_{u_l}\Big)c^p(P)\right]
                      \le C\,c(w-i+P),                                    \tag{6}
$$
其中 $C$ 仅依赖 $\beta$ 和标签数。事实上在 $w-i+P$ 的有向流中，另标记 $w$ 的一枚正腿和 $i$ 的一枚负腿，要求它们在同一开迹。将这条开迹逐步抽出，留下 $P$，每枚剩余标签在其位置贡献一因子 $p_{u_l}$。这正是[时间密度](../../os/vector/suffix.md#时间密度)按逐点剩余单纯形积分。等价地，设某点本有 $a+b$ 个配对，抽出 $a$ 个，余 $b$ 个。把前 $a$ 份时间分出以后，剩余配对的单纯形体积是 $q^b/b!$；$q^b$ 恰是所有余箭头与余标签在该点的端点因子积。$m$ 至多为 $w$ 含标签的半度，所以即使舍掉开迹连通限制，乘 $1+m$ 的代价也由[有限荷下的重数矩](../../switch/visit/mark.md#余荷固定时的边占用矩)一致控制。此证保留所有同址标签。

对第一项在 (5) 后用 $P=w-i$，只在 $w=y$ 时出现，右侧得到 $C K_{iw}=C c(3w-2i-y)$。第二项用 $P=w+j-i-y$ 得 $C c(2w+j-2i-y)$。再沿 $jw$ 作一次[局部移荷](../energy.md#有界电荷的局部换位)，至多为 $C'c(3w-2i-y)$。这证明 (1) 第二式。

上述比较对有限端先在有限图进行，固定端点再取自由极限。也可在 (3) 直接令 $x=\infty$，因为 $F_{w\infty}\le p_w$。令 $y\to\infty$ 时，(4) 中各 $y$ 相关的读数均先除以 $G(0,y)$。在每个固定 $w$ 及固定桥上可逐项取限，非负期望的 Fatou 引理把同一上界传到极限，无须对 $w$ 的无穷和作上极限交换。

## 三荷与一荷二荷的乘积

在有限图比较 $c(3w-2i-y)G_{iw}$ 与 $K_{iw}H_{iy}(w)$。二者都是两个有向流的乘积，在左侧取第二荷方向为 $w-i$，右侧按次序取 $2w-i-y$ 和 $2w-2i$。和向净荷相同，均为 $4w-3i-y$。差向依次是 $2w-i-y$ 和 $i-y$。按[定向分解与一次访问](../../infrared/sharpness/flow.md#通行点及其矩)，对每个无向重数，前者的定向数不超过后者，二者之比是差向开迹访问 $w$ 的概率。$i=y$ 的同址端点可另外使用标记根闭迹，本页只需 $i\ne y$。这给 (2) 第一式，取自由极限再送 $y$ 远去得第二式。

## 尾部的一个用法

对以 $i$ 为根的普通无限臂，令 $\tau_R$ 为离开 $i+Q_R$ 的最后一步的出发时刻。此后再无盒内的正量停留。因此
$$
 \mathbb E_{i\infty} F_{i\infty}(q(\tau_R))
     \le \sum_{|w-i|>R}d_w(\infty\mid\infty)
     \le C_\beta \sum_{|w-i|>R} D(w-i).                                    \tag{7}
$$
此处不用把 $\tau_R$ 当作停时。第一步只用沿每条路径的剩余损失全部发生在外面，以及最终值为零。右侧未必有限。

(1) 控制的是整段损失中各处的贡献。要把它当作每个二进壳对融合系数的**相对**损耗上界，仍须控制进入该壳时已剩的 $F_{i\infty}$，不能直接把 (1) 除以当地的 $t$。
