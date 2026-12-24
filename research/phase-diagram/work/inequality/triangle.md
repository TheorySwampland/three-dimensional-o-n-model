# 所有分量的对称共端点比较

研究推导，待复核。这里不要求共端点外的图形有特殊结构。结论是两种共端点读数的和有定量正号。对 $N=3,4$，单独每项均非负见[两块角变换](polar.md)。下面适用于所有整数 $N\ge2$。

## 有限图

在任意有限零场球面铁磁图中取不同点 $a,b$，另一点 $x$ 任意。记
$$
    c=s_a\cdot s_b,\qquad g=\langle c\rangle,\quad
    v=\operatorname{Var} c,\qquad G_{ij}=\langle s_i\cdot s_j\rangle.
$$
去掉 $ab$ 直边，保留 $a,b$ 的两自旋后所得未归一化角核记为 $K(c)$。令 $B=K'(-1)/K(-1)$，则
$$
 0\le B\le \frac1{N-1}
               \left(\sum_{i\ne a,b}J_{ai}\right)
               \left(\sum_{i\ne a,b}J_{bi}\right).                    \tag{1}
$$
确实在两端反向时，固定第一轴为 $s_a$，将两端分别朝同一横轴 $Y$ 取一次角导数。一阶为零，内积的混合导数为一，故 $B=\sum J_{ai}J_{bj}\langle Y_iY_j\rangle$。横轴的符号是给定其它量后的零场铁磁 Ising；绕首轴的对称性和 Cauchy 给每项至多 $1/(N-1)$。

对任一有界非减实函数 $F$，令 $U_\pm=\operatorname{Cov}(F(c),(s_a\pm s_b)\cdot s_x)$。则
$$
 \boxed{\begin{aligned}
 \frac1{1+2B}\frac{\operatorname{Cov}(F(c),c)}{1+g}(G_{ax}+G_{bx})
  &\ \le\ U_+\ \le\
                \frac{\operatorname{Cov}(F(c),c)}{1+g}(G_{ax}+G_{bx}),\\
            |U_-|&\ \le\sqrt{1+2B}\ U_+ .
 \end{aligned}}                                                     \tag{2}
$$
$F(c)=c$ 时分子中的协方差就是 $v$。特别地，令 $r=\sqrt{1+2B}$，只要非负的 $p,q$ 满足 $r|p-q|\le p+q$，就有
$$
  \operatorname{Cov}(F(c),(p s_a+q s_b)\cdot s_x)\ge0 .
$$
任意不负的 $x$ 权可直接求和。若在 $c$ 上另乘任意正的有界权再归一，(2) 仍成立，须用新律下的 $g,G$，$B$ 保持原定义。

## 角核的证明

给定两端 $s_a=e_X,s_b=y e_X+\sqrt{1-y^2}\,e_Y$，记 $z=y+\mathrm i\sqrt{1-y^2}$。由[条件均值的正极点分解](ratio.md#条件均值的正极点分解)，$s_x$ 在这个平面内的复条件均值是下列函数的非负线性组合的一致极限，
$$
                   1,\qquad z,\qquad \frac{z+t}{1+t^2+2ty}
                               \quad(t>0).
$$
取有限近似时，末项必有一枚对应的角核因子 $1+t^2+2ty$，且 $t\ne1$。对任一项，将 $(s_a\pm s_b)\cdot s_x$ 的条件均值记为 $H_\pm(y)$。对第三种函数有
$$
 H_+(y)=\frac{(1+t)(1+y)}{1+t^2+2ty},\qquad
 H_-(y)=\frac{(t-1)(1-y)}{1+t^2+2ty}.
$$
常数与 $z$ 由首尾极限得到，允许整体正倍数。每一枚极点有
$$
                    \frac{2t}{(1-t)^2}\le B_n,
$$
因为有限近似角核在 $-1$ 的对数导数 $B_n$ 是这些非负数之和。$B_n\to B$ 可由复变量 $r=1/z$ 在 $-1$ 附近的一致逼近取二阶导数得到，$y=(r+1/r)/2$ 在此处一阶导数为零，二阶非零。

因此
$$
 \frac{|H_-'|}{H_+'}=\frac{1+t}{|1-t|}\le\sqrt{1+2 B_n} .
$$
又 $H_+(y)/(1+y)$ 非增，而其最大值与最小值之比至多 $1+2B_n$。前者由单调似然比给出 (2) 的上界。为说明下界，对 $z_1<z_2$ 有
$$
 \frac{H_+(z_2)-H_+(z_1)}{z_2-z_1}
   =\frac{(1+t)(1-t)^2}
           {(1+t^2+2t z_2)(1+t^2+2t z_1)}.
$$
此式若只逐点估计会再付一份 $1+2B_n$。改为去掉一枚因子。令 $\nu_0$ 为从 $c$ 的律 $\nu$ 去掉该因子再归一，$m=\mathbb E_0 c$，设 $D=1+t^2+2tm$。则
$$
 \operatorname{Cov}_{\nu}(F,H_+)
        =\frac{(1+t)(1-t)^2}{D^2}\operatorname{Cov}_{\nu_0}(F,c),
       \qquad
 \mathbb E_\nu H_+=\frac{(1+t)(1+m)}D .
$$
更直接地，在两样本协方差公式中对每个较小值 $z_1$ 用
$$
 \frac{H_+(z_2)-H_+(z_1)}{z_2-z_1}
    \ge \frac1{1+2 B_n}\frac{H_+(z_1)}{1+z_1}.
$$
两个样本为独立 $\nu$，按 $(F(z_2)-F(z_1))(z_2-z_1)$ 加权并限制 $z_1<z_2$。较小值 $z_1$ 的新律由 $\nu$ 乘一个非增函数得到，因为积分掉 $z_2$ 后权随 $z_1$ 非增。于是 $H_+(z_1)/(1+z_1)$ 在新律的均值至少是 $\mathbb E_\nu H_+/(1+g)$，后者按 $1+z_1$ 增权。若加权总质量零则结论平凡。这就给出 (2) 的下界。事实上这里对有限近似的每个极点可直接使用真实边缘 $\nu$，无须去因子公式。对单项求和并取一致极限即得 (2)。

## 传递图的磁化率

对 $k$ 正则、点边传递的图，统一边强 $\beta$，$d=N-1$，$\chi=\sum_x G_{ax}$。在最近邻 $a,b$ 上取 $g,v,B$。则
$$
 \boxed{\quad
    \frac{v}{(1+g)(1+2B)}
       \ \le\ 1-g-\frac d{k\beta}\left(1-\frac1\chi\right)
       \ \le\ \frac{v}{1+g} .\quad}                                \tag{3}
$$
确实对 $S=\sum_x s_x$，在 $a$ 点用[球面分部](bethe.md#全图收缩)得到
$$
  d(\chi-1)=\beta\sum_{b\sim a}
                    \big(\chi-\langle C_{ab}\,s_a\cdot S\rangle\big).
$$
在所有 $a$ 上求和后，每条无向边正好得到两端之和。利用边传递及 (2) 得 (3)，不要求有固定一条有向边的反演对称。

还可把 (3) 下界换成显式的正数
$$
     \frac{(1-g)^2}{(N-g)(1+2(k-1)^2\beta^2/d)},
$$
这里用[任意两端方差下界](matrix.md#任意一对端点的尖锐参数区间)和 (1)。上界亦可换成 $(1-g) Q(u^{-1}(g))/(d+Q(u^{-1}(g)))$，用[同均值的方差比较](ratio.md#单球面)。因此即使在 $\chi$ 发散的序列上，也有 $1-g>d/(k\beta)$ 的定量余量。它尚不控制 $g$ 的温度导数或磁化率的重入。

若试图在普通自由中心的[远星判据](../../../ising-to-o-n/work/switch/spoke.md)中同时从 $a,b$ 两端给远处加场，(2) 直接给出导数非负。但给定 $c$ 后，远处的场强变成原强度乘以 $\sqrt{2+2c}$。远处配分本身会重新偏置 $c$ 的分布，故不能直接得到该文固定单端的极限。
