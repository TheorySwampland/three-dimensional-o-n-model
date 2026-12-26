# 两条等长路使可见协方差超过直达项及较小的换接项

**研究推导，待复核。** 零总荷的复插入只需一对。两处实场取反向，反例中的可见协方差为正。用不同的入路深度，还可使两种换接项中的较小者趋零。

## 六圈

固定整数 $N\ge3$。取单位球面图，写 $z=s^1+\mathrm i s^2$，$X=s^3$。边组成两路
$$
                   x-i-u-y,\qquad x-v-j-y ,
$$
所有边强均为 $\varepsilon>0$，作用为
$$
        \varepsilon\sum_{a b\text{ 为边}}s_a\cdot s_b+h X_i-h X_j .
$$
可取立方格上的诱导子图，沿 $x,i,u,y,j,v$ 依次为
$000,100,110,111,011,001$。取固定充分小的 $h>0$。以 $\langle\cdot\rangle$ 表该作用下的概率期望，并记
$$
 \nu(F)=\frac{\langle z_x\bar z_y F\rangle}
                 {\langle z_x\bar z_y\rangle},\qquad
 A_{ij}=\nu(z_i\bar z_j),\qquad
 R^+=A_{ij}-L_{ij},\qquad R^-=A_{ji}-L_{ij}.
$$
$L_{ij}$ 指新增两端直接接通、不接到旧的 $x,y$ 标签的普通桥质量，真空仍保留原插入。则
$$
 \boxed{\qquad
    \lim_{\varepsilon\downarrow0}2\operatorname{Cov}_\nu(X_i,X_j)>0,\qquad
    L_{ij}=O(\varepsilon^3),\qquad
    R^+\asymp\varepsilon,\qquad R^-\asymp\varepsilon^{-1}.
       \qquad}                                                     \tag{1}
$$
因此即使只求正向上界，$L_{ij}+\min(R^+,R^-)$ 的任意固定倍数也不够。

## 选路与单点均值

用 $\mathbb E_h$ 表单点按 $e^{hX}$ 倾斜的期望，置
$$
 b=\mathbb E_0 |z|^2=2/N,\qquad a=\mathbb E_h |z|^2,\qquad
 m=\mathbb E_h X,\qquad m_*=\mathbb E_h(X|z|^2)/a .
$$
则 $m-m_*\ne0$。例如在 $h=0$ 求导，得到 $m'(0)=1/N$，
$m_*'(0)=1/(N+2)$，后者用均匀球面的 $\mathbb E_0 (s^1s^3)^2=1/(N(N+2))$。

在 $\varepsilon=0$ 的单点乘积律上展开边的指数，取角平均。每个有向面内格步取因子 $\varepsilon/2$。为了配平 $z_x\bar z_y$，至少要三个面内格步。在最低次只有上述两条路，路上各点各乘 $|z|^2$。故未除去边配分的分母为
$$
                2(\varepsilon/2)^3 a b^3+O(\varepsilon^4).
$$
对任意只看 $X_i,X_j$ 的有界函数作同样展开，极限律是两个乘积律的等权混合。沿上路时两处均值是 $(m_*,-m)$，沿下路时是 $(m,-m_*)$。因此
$$
       \lim_{\varepsilon\downarrow0}
               \operatorname{Cov}_\nu(X_i,X_j)=\tfrac14(m-m_*)^2 .
$$
这份协方差完全来自两种选路之间的均值变动。

## 两种换接

在 $A_{ij}$ 的分子，最低次为 $x$ 接 $j$ 且 $i$ 接 $y$，共四步。反向的 $A_{ji}$ 则只须 $x$ 接 $i$ 且 $j$ 接 $y$，共两步。这两组最短路各自唯一且不共点。因此
$$
 A_{ij}\sim\frac{(\varepsilon/2)^4 a^2 b^4}
                       {2(\varepsilon/2)^3 a b^3}
                 =\frac{\varepsilon a b}4,\qquad
 A_{ji}\sim\frac{(\varepsilon/2)^2 a^2 b^2}
                       {2(\varepsilon/2)^3 a b^3}
                 =\frac{a}{\varepsilon b}.
$$
直达项则同时要有 $i,j$ 间的三步和原 $x,y$ 间的三步。具体可用[实际时间](../traceaxis/active.md#普通链的绝对时间)先抽直达普通路。每条步数 $l\ge3$ 的路付 $(\varepsilon/2)^l$，余图的 $z_x\bar z_y$ 插入在所有余半径上仍为 $O(\varepsilon^3)$，因为角配平的最短距离不变，半径至多一。每次停留的时间积分在去掉余配分后至多一，径向因子也至多一，每点至多有两个下一步可选。求和后再除以原分母，即得 $L_{ij}=O(\varepsilon^3)$。

这证明 (1)。本例中 $\sqrt{R^+R^-}\to a/2>0$，没有否定用两种换接项的几何平均支付选路费用。

## 同路两点连几何平均也不够

再取整数 $l\ge4$，在同一对端点 $x,y$ 之间取两条内部不相交的 $l$ 步路，除此没有其它边。可用立方格中边长 $2,l-2$ 的矩形周界诱导子图，$x,y$ 为对角。两枚探针 $i,j$ 改取**同一条**路上距 $x$ 分别为 $1,l-1$ 的点，实场改为同向 $h X_i+h X_j$。仍固定 $h>0$ 充分小。先固定 $l$，再送边强 $\varepsilon\downarrow0$。记
$$
        r_h=\mathbb E_h |z|^4,\qquad r=\mathbb E_0 |z|^4
                       =\frac{8}{N(N+2)},\qquad
                       \alpha=\frac{a^2}{a^2+b^2}.
$$
则
$$
 \boxed{\begin{aligned}
   \lim_{\varepsilon\downarrow0}\operatorname{Cov}_\nu(X_i,X_j)
                     &=\alpha(1-\alpha)(m-m_*)^2>0,\\
         \lim_{\varepsilon\downarrow0}L_{ij}&=0,\\
        \lim_{\varepsilon\downarrow0}R^+ R^-
                     &=\frac{a^2 r_h^2}{4(a^2+b^2)^2}
                                 \left(\frac{N}{N+2}\right)^{l-3}.
 \end{aligned}}                                                      \tag{2}
$$
因此即使把允许的常数取成只依赖分量数及实场上界的任意有限值，也不能用 $L_{ij}+\sqrt{R^+R^-}$ 乘这个常数控制可见协方差。失效的是从两种定向质量中**先减去共同直达项**的加强。

确实置 $w=\varepsilon/2$，分母等价于
$$
                        w^l b^{l-1}(a^2+b^2).
$$
选中两探针所在的路的极限概率为 $\alpha$，选中时两处均值均为 $m_*$，否则均为 $m$，即得第一行。直达路至少 $l-2$ 步，故 $L_{ij}=O_l(w^{l-2})$。

在换接项中，较大者 $R^-$ 的未归一分子等价于 $w^2 a^2 b^2$，只走 $x$ 到 $i$ 及 $j$ 到 $y$。另一个方向 $R^+$ 则要求 $x$ 接 $j$，$i$ 接 $y$，两条最短路各为 $l-1$ 步，均唯一，且在 $i,j$ 之间全程同向重合。共同的 $l-2$ 条格边各付一次 $1/2!$，每个二重访问点付局部四次矩。固定这份有向边表后，两个配对各占一半。确实在 $i$ 的两个入腿中，交换来自 $x$ 的腿与来自外部标号的腿，就交换两种配对而保持所有权重。故 $R^+$ 的未归一分子等价于
$$
                   \tfrac12 w^{2l-2} 2^{-(l-2)}
                                        b^2 r_h^2 r^{l-3}.
$$
另一条路上单独连接 $x,y$ 且从 $i$ 直达 $j$ 的边表只贡献 $L_{ij}$。相乘除以分母平方，用 $r/(2b^2)=N/(N+2)$ 即得 (2)。在未减去直达项的乘积 $A_{ij}A_{ji}$ 中，最后这份单独连接的边表与 $R^-$ 相乘，极限反而为 $a^4 b^2/(a^2+b^2)^2$，没有指数衰减。
