# 温度微分与单窗四阶亏损

任意零场有限铁磁单位球面图，$2\le N<\infty$。沿用[四点刚性](rigidity.md)的 $G,U,D$，固定 $f\ge0$，写
$$
 V=G_{ff},\qquad h_i=G_{fi},\qquad
 r_i=U(ff|fi),\qquad d=d(f)=\sum_i f_i r_i .
$$
这里 $d=-\kappa_4(X(f))/3$ 未除以方差平方。令 $J(t)$ 为可微的铁磁边强曲线，无自环。点对只计一次，$H_{ij}=|\dot J_{ij}|$，对称延拓且对角为零。

## 局部界

对所有边 $ij$ 有
$$
 \boxed{
 \left|\partial_{J_{ij}} V-2h_i h_j-(N-2)U(fi|fj)\right|
 \le 2N\sqrt{G_{ij}}\min\{\sqrt{r_i h_j},\sqrt{r_j h_i}\},
 \qquad 0\le U(fi|fj)\le h_i h_j .
 }                                                                    \tag{1}
$$
确实，旋转不变性和四腿正配对给出
$$
 \partial_{J_{ij}}V
 =2W_{fi|fj}-N U(ff|ij)
 =2h_i h_j+(N-2)U(fi|fj)-N D(fi;fj).
$$
由 $D(ij;ff)=2U(fi|fj)\ge0$ 与 $W_{fi|fj}\ge0$ 得第二部分。用 $D(fi;\cdot,\cdot)$ 半正定，
$$
 |D(fi;fj)|^2\le D(fi;ff)D(fi;jj)
 =4r_i U(fj|ij)\le4r_i h_j G_{ij}.
$$
换 $i,j$ 后同样成立。

特别地，$H$ 可以稠密。积分前逐边求和，有
$$
 \left|\dot V\right|
 \le \frac N2 h^{\mathsf T}Hh
       +N\sum_i\sqrt{r_i}\sum_j H_{ij}\sqrt{h_j G_{ij}} .
 \tag{2}
$$
在 $f_i>0$ 的集合上，最后的和还可用 $\sqrt d$ 乘
$\left[\sum_i f_i^{-1}(\sum_j H_{ij}\sqrt{h_jG_{ij}})^2\right]^{1/2}$
控制。若扰动边两端都落在这个集合内，该式即控制整个误差项。

## 有界加权度及温度

若 $f$ 是含 $n$ 点的窗的指标，并且扰动边都在窗内，令 $L=\max_i\sum_j H_{ij}$。则
$$
 \boxed{\qquad
 |\dot V|\le C_N L\sqrt{d V},\qquad
 \frac d{V^2}\ge \frac{|\dot V|^2}{C_N^2 L^2 V^3}.
 \qquad}                                                               \tag{3}
$$
第二式假设 $L>0$。事实上 $G_{ij}\le1/N$。由 Cauchy–Schwarz，
$$
 \sum_{i\ {\rm 窗内}}
 \left(\sum_j H_{ij}\sqrt{h_jG_{ij}}\right)^2
 \le L^2 V/N .
$$
另一方面，由[三条同窗腿下界](rigidity.md#三条同窗腿的增强)，
$$
 h^{\mathsf T}Hh
 \le L\sum_{i\ {\rm 窗内}}h_i^2
 \le L\left(\sum_{i\ {\rm 窗内}}h_i^3\right)^{1/2}\sqrt V
 \le L\sqrt{\frac{N+2}{2N}}\sqrt{dV}.
$$
代入 (2) 即得。

对 $n$ 点周期图的全部边取 $J_{ij}=\beta b_{ij}$，$\max_i\sum_j b_{ij}\le L$，以整图为窗。令 $\chi=V/n$ 为单分量的点均磁化率，$\delta=d/V^2$。得到
$$
 \boxed{\qquad
 |\partial_\beta\chi|\le C_N L\,\chi^{3/2}\sqrt{n\delta},\qquad
 \delta\ge c_N\frac{\chi}{n}
       \left(1+\frac{|\partial_\beta\log\chi|^2}{L^2\chi^2}\right).
 \qquad}                                                               \tag{4}
$$
第二式合并了 (3) 与三条同窗腿下界。周期性只用于识别 $\chi$，并非微分估计的假设。若在逆温区间 $I=[\beta_0,\beta_1]$ 比较端点，
$$
 \left|\chi(\beta_1)^{-1/2}-\chi(\beta_0)^{-1/2}\right|
 \le C_N L \sqrt n\int_I\sqrt{\delta(\beta)}\,d\beta .
$$
以上结论都不要求沿逆温变化时磁化率单调。它们没有给出体积一致的 $|\partial_\beta\chi|\le C\chi^2$，也没有估计只测小窗而同时改变整张无限图边强的导数。

## 非负秩一扰动的精确系数

另有一个不依赖 $n$ 的版本，但只用于秩一扰动。取 $S_f=\sum_i f_i s_i$，在单层按 $\exp(t|S_f|^2/2)$ 倾斜，$t\ge0$。用当前扰动后的量，有
$$
 V'=V^2-\frac{N+2}2 d,\qquad
 h_i'=Vh_i-\frac{N+2}2 r_i .
 \tag{5}
$$
这是对 $V$ 及 $h_i$ 的直接四矩求导。对角自旋平方给常数，不影响微分。特别 $0\le V'\le V^2$，前一式的非负性来自 $V'=\operatorname{Var}(|S_f|^2)/(2N)$。结合 $r_i\ge 2N h_i^3/(N+2)$，任意点满足
$$
 h_i'\le Vh_i-Nh_i^3 .
$$
若 $h_i(0)>0$，在 $0\le t<1/V(0)$ 上积分，得到
$$
 h_i(t)\le
 \frac{h_i(0)}{1-tV(0)}
 \left(1+\frac{2Nt h_i(0)^2}{1-tV(0)}\right)^{-1/2}.
 \tag{6}
$$
确实，$V\le V(0)/(1-tV(0))$，乘 $h_i$ 以 $1-tV(0)$ 后作逆平方微分即可。若 $h_i(0)=0$，由微分上界和非负性知 $h_i(t)$ 也为零。
