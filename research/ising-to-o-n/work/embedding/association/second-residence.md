# 二荷背景向反方向换腿的一访泡图

三维最近邻零场铁磁 XY 的普通自由立方盒极限，固定 $\beta_\chi\le\beta\le\beta_m$。沿用[异根的普通臂损失](three-shell.md)的 $c(P),G,A$，其中 $o$ 表示原点或原点的一枚正单位荷。特别
$$
 c(P)=\langle z^P\rangle,\qquad G(i)=c(o-i),\qquad
 a_P=\lim_{|x|\to\infty}c(P-x)/G(x)\quad(\text{总荷一}),\qquad
 A(i)=a_{2o-i}.
$$
考虑两枚远负荷 $y,z$，仅要求 $\min(|y|,|z|)\to\infty$，允许二者重合。取任一逐点聚点
$$
      b(i)=\lim \frac{c(3o-i-y-z)}{c(2o-y-z)} .
$$
分母上保留的是两枚正荷，$b(i)$ 是由 $2o$ 变为 $3o-i$ 的质量比。以下不要求二荷背景有唯一极限。

## 结论

每个这样的聚点满足
$$
 \boxed{\qquad 0<b(i)\le A(i),\qquad
  \sum_i A(i)b(i)=\infty,\qquad \sum_i G(i)b(i)=\infty .\qquad}       \tag{1}
$$
其中第一个和在全体聚点上**一致发散**，即
$\lim_{L\to\infty}\inf_b\sum_{Q_L}A b=\infty$。不把下确界移到和式里面。

更一般地，令 $D(i,j)=a_{3o-i-j}$，只要非负函数 $b\le A$ 满足三角式
$$
 \boxed{\qquad
       |b(i) A(j)- b(j) A(i)|\le D(i,j)
                           \le b(i) A(j)+ b(j) A(i),
       \qquad}                                                        \tag{2}
$$
就有上述发散。因而也允许对二荷背景取概率混合。若沿某列 $N\to\infty$ 有
$$
              \sum_{Q_N}A b=o\left(\sum_{Q_N}A^2\right),              \tag{3}
$$
则 $b$ 对每个坐标的绝对值不增，并能由普通系数恢复。

## 一次交换

对有限图的中性背景 $P$ 写 $K^P_{uv}=c(P+u-v)/c(P)$。由[背景三角乘积](../../switch/background.md#定理)，
$K^{P+o-z}_{oi}\le K^P_{oi}$，只需对新背景从 $z$ 经 $o$ 到 $i$。取 $P=o-y$，送远即得 $b\le A$，正下界对每个固定 $i$ 来自[有界步移荷](../energy.md#有界电荷的局部换位)。

在自由大盒中取下列四个乘积，
$$
 \begin{aligned}
       W&=c(3o-i-j-x)c(2o-y-z),\\
       W_i&=c(2o-j-x)c(3o-i-y-z),\\
       W_j&=c(2o-i-x)c(3o-j-y-z),\\
       W_x&=c(2o-i-j)c(3o-x-y-z).
 \end{aligned}
$$
其中任何一项至多为其余三项的和。事实上用[差向配对换迹](../../switch/identity.md#定向数)，$W$ 的差向荷表是 $o+y+z-i-j-x$，从 $o$ 出发的开迹必止于三枚负端之一。翻转这条迹，和向不动，即得相应的 $W_i,W_j,W_x$ 中的一个子事件。对 $W_i$，差向是 $i+y+z-o-j-x$，从 $i$ 出发再作同一操作即可，其余同理。标号在相同位置亦保留，允许零长度开迹。以上均可先取自由极限。

除以 $c(2o-y-z)G(x)$，先在给定子列上送 $y,z$ 远，再送 $x$ 远。前三项依次趋于 $D(i,j),\, b(i)A(j),\,b(j)A(i)$。末项在第一步后是
$$
                      c(2o-i-j)\, b(x)/G(x),
$$
由 $b\le A$ 及[普通臂的零融合](../../xy-threshold/zero.md)趋于零。这给出 (2)。

## 相对小的背景由一荷读数恢复

写 $V_N=\sum_{Q_N}A^2$，由[普通臂平方和](arm-square.md)知 $V_N\to\infty$。在 (3) 的情形直接由 (2) 得
$$
        b(i)=\lim_N V_N^{-1}\sum_{j\in Q_N} A(j)D(i,j) .              \tag{4}
$$
确实差值的绝对值至多为 $A(i)\sum_{Q_N}A b/V_N$。以下只对满足 (3) 的序列取限。

对任意固定坐标镜面 $\vartheta$，允许整面及半整面，令 $p_N=A\mathbf1_{Q_N}$。在 (4) 中可把 $p_N$ 换成 $(p_N+p_N\circ\vartheta)/2$。事实上 $D(i,j)\le2 A(i)A(j)$，且
$$
          \sum_j A(j)|p_N(j)-p_N(\vartheta j)|=o(V_N).
$$
这是因为 $A$ 有格子对称性及[固定平移比](../../xy-threshold/dormant/cone.md#结论)。两盒对称差在固定宽度的外沿层，那里 $A^2$ 的总量至多为 $C V_N/N$，按各坐标线用 $A$ 随绝对坐标不增即可。两盒内部先略去一个固定大盒，再用一致的固定平移比，最后该固定盒相对 $V_N$ 可忽略。

若 $i$ 与 $o$ 在同侧，则
$$
            D(i,j)+D(i,\vartheta j)
                   \ \ge\ D(\vartheta i,j)+D(\vartheta i,\vartheta j).
                                                                         \tag{5}
$$
为核对折叠时只有同号的积分，用[正场的一荷公式](../../xy-threshold/separation.md#正场的一端)，把 $D(i,j)$ 写成齐次正场中 $\langle z_o^3\bar z_i\bar z_j\rangle_h/M(h)$ 的零场极限。在镜面对称图中把自旋角写为 $a_l\pm u_l$，同侧取正号，面上 $u_l=0$。选 $j$ 或其镜像中在同侧的一枚作代表 $j'$。两差之和在同时反号全部 $u$ 后平均，留下
$$
        4\cos(3a_o-a_i-a_{j'})\,
                    \sin(3u_o)\sin u_i\cos u_{j'} .
$$
按[同侧反射](../../infrared/reflection.md#折叠)展开，齐次场的成对项是 $2h\cos a_l\cos u_l$。每项 $a$ 积分由非负 Fourier 系数非负，$u$ 积分中的 $\cos u_{j'}$ 看成一条连到角零鬼点的边，余下由[三组链的比较 (3)](../../infrared/reflection.md#三组未配对链)非负。重合标签仍可使用。若 $i=o$，比较净荷 $2o$ 与 $4o$ 由同一配对中留下 $o$ 与鬼点间的二项系数给出。若 $o$ 在面上，两边相等。先取热力学极限，再取正场降到零，即得 (5)。

把 (5) 用到 (4) 中对称化后的权，得到 $b(i)\ge b(\vartheta i)$。过 $o$ 的坐标面给相等，故对绝对坐标逐项不增。此处未要求用来定义 $b$ 的远端 $y,z$ 服从任意镜面对称。

## 由异根耗尽得到发散

若 $\sum A b<\infty$，则 (3) 自动成立，故 $b$ 有上面的各轴单调性。由[异根普通臂的耗尽 (1)](three-shell.md#不同根的一次损失)及一荷系数的共同平移不变性，对每个 $u$ 都有
$$
           c_\beta\le \sum_{w\in\mathbb Z^3}D(-w,u-w).
$$
取 $u=n e_1$，$n\to\infty$。当 $|w_1|\le|n-w_1|$ 时，(2) 的右边至多为 $2A(-w)b(-w)$。每个固定 $w$ 的项趋零，因为 $0\le b\le A\le G$ 都在无穷远消失。于是这部分的和趋零。其余部分改用 $v=u-w$ 作变量，完全相同。这就矛盾。满足 $0\le b\le A$ 和 (2) 的全体函数是逐点拓扑下的紧集，每个有限盒和连续且随盒增加，故发散一致。
