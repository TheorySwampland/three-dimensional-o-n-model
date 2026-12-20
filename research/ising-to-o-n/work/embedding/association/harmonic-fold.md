# 反射偶极子的同号与反号

有限零场铁磁 XY 图，允许边权不同。令 $\theta$ 表示保持边权的图反射，$S,\theta S$ 是除固定顶点外的两半，穿过两半的边只允许连接镜像两点。三维最近邻自由格的坐标整面、半整面及面对角整面都适用，先取对称有限盒或对称诱导子图再取极限。下文角记作 $\varphi$，写
$$
     c(P)=\langle e^{{\rm i}P\cdot\varphi}\rangle,\qquad
     N(P)=c(P-\theta P),
$$
其中 $P$ 是支在 $S$ 中的整数表。$N(P)$ 是反射空间中相应顶点算子的范数平方。

## 结论

对任意非负整数表 $P,Q$ 有
$$
 \boxed{\quad
     N(P-Q)\ge N(P+Q),\qquad N(P-Q)\ge N(P)N(Q).
 \quad}                                                             \tag{1}
$$
允许支撑相交。对任意共同背景 $T$ 还有
$$
 \boxed{\qquad
       N(T+P+Q)N(T)\le
          2^{\|P\|_1\|Q\|_1}N(T+P)N(T+Q).
 \qquad}                                                            \tag{2}
$$
因此若 $u,v$ 在同侧，$U=u-\theta u,\ V=v-\theta v$，则
$$
        c(mU+lV)\le 2^{ml}c(mU)c(lV),
          \qquad c(mU-lV)\ge c(mU)c(lV)                               \tag{3}
$$
对所有非负整数 $m,l$ 成立。这里还没有反号时的上界。

## 折叠后的系数

作角代换 $\varphi_x=\alpha_x+\delta_x,\ \varphi_{\theta x}=\alpha_x-\delta_x$。新角独立取 Haar，推前仍是独立 Haar。固定点角保持原样。一对同侧镜像边给出
$$
  2J_{xy}\cos(\alpha_x-\alpha_y)\cos(\delta_x-\delta_y)
$$
作为指数中的一项。连接 $x,\theta x$ 与同一固定点 $a$ 的边对给 $2J_{xa}\cos(\alpha_x-\varphi_a)\cos\delta_x$。镜面上的边不含 $\delta$，穿过镜面的单边给 $b_x\cos(2\delta_x)$，$b_x\ge0$。

对边对作 Taylor 展开，固定每对的次数。记分别为 $n_{xy},n_{xa}$，$d_x=\sum_y n_{xy}+\sum_a n_{xa}$。积分 $\alpha$ 和固定点角，系数非负，由所有余弦幂和未展开的镜面边权都有非负 Fourier 系数可知。非零项必有每个 $d_x$ 为偶数。余下的 $\delta$ 权未必逐角非负，但其 Laurent 系数是非负的。用 $z_x=e^{2{\rm i}\delta_x}$，权为
$$
 F(z)= \prod_x z_x^{-d_x/2}
    \prod_{xy}\left(\frac{z_x+z_y}{2}\right)^{n_{xy}}
    \prod_{x,a}\left(\frac{1+z_x}{2}\right)^{n_{xa}}
    \prod_x e^{b_x(z_x+z_x^{-1})/2}.
$$
$f_M=[z^M]F$ 满足 $f_M=f_{-M}$。在 $N(M)$ 的未归一积分中该项恰用 $f_M$，共同的 $\alpha$ 系数与 $M$ 无关。

对这份固定的次数表，有
$$
           f_D f_{D+B+C}\le f_{D+B} f_{D+C}
                                \qquad(B,C\ge0).                     \tag{4}
$$
先给每个 $b_x$ 加同一正小数，使所有整数系数严格正。用
$$
        (1+b_x z_x/(2q))^q(1+b_x z_x^{-1}/(2q))^q
$$
逼近最后的指数因子，乘适当单项式清去负幂。所得实多项式在所有变量同在开上半平面时不为零，因为各因子清去负幂后都是一次实稳定因子的积。对指定的系数下标先逐变量求相应次数的导数。导数仍实稳定或恒零，可由逐变量的根位置及 Hurwitz 定理得到。

为说明相邻系数比较，记该导数为 $P$。对两不同指标 $i,j$，有
$\partial_i P(0)\partial_j P(0)\ge P(0)\partial_i\partial_j P(0)$。事实上只保留这两个变量，把其他变量置零，所得多项式仍稳定或恒零。若 $P(0)>0$，令第二变量为 $w$，则
$\partial_i P(0,w)/P(0,w)$ 在零附近的上半盘取虚部非正的值，因为对第一变量写成各根的对数导数之和，每个根都在闭下半平面。这个实有理函数在零点的导数非正，正是所需不等式。$P(0)=0$ 时用系数非负即可。对相同指标则由单变量实根性有 $(\partial_i P(0))^2\ge P(0)\partial_i^2 P(0)$。还原阶乘，异指标时两侧系数相消，同指标时所得比通常的对数凹更强。乘回单项式只移动下标。令 $q$ 送无穷，由单位环面上一致收敛得到 $f$ 的每对相邻比较。因此正比值 $f_{D+e_i}/f_D$ 随每个坐标不增，逐格相乘得 (4)。最后令加入的正小数趋零。

在 (4) 取 $D=-P-Q,\ B=2P,\ C=2Q$，由反转对称有
$f_{P+Q}^2\le f_{P-Q}^2$。取非负平方根再对次数表求和即得 (1) 第一式。第二式由 Ginibre
$$
                N(P+Q)+N(P-Q)\ge2N(P)N(Q)
$$
立即得到。此处只在每份固定的展开上使用 (4)，不需要断言混合后的全部系数仍有 (4)。

## 同号的乘积上界

在[背景配对 (4)](harmonic-chart.md#背景下的配对)取背景 $T-\theta T$，新增两对 $x,\theta x$ 和 $y,\theta y$，得
$$
 N(T+x+y)N(T)\le N(T+x)N(T+y)
                            + c(T-\theta T+x-\theta y)^2.
$$
因镜面对称，交换 $x,y$ 不影响末项。由反射 Cauchy–Schwarz，该项至多 $N(T+x)N(T+y)$。对 $P$ 和 $Q$ 各自的全部标签作矩形逐格连乘，得 (2)。若有消失的分母，可先用连通、严格正的对称图逼近，必要时加入任意小的镜像边及同侧边，然后再去掉。特别 (2) 不要求 $T$ 与新增两组标签同号。
