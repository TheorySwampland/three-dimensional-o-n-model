# 改变标记的抽样律得到条件拉普拉斯上界

**研究推导，待复核。** $N=2,3$。用[双侧时钟](../sign/stiffness.md)的有限格图、真实零场自旋律 $\mu$、正交坐标 $X,Y$ 和原温 $\beta$ 上的实际符号喷洒。取有限预选起点集，记 $A,A'$ 为时刻 $a,a+s$ 的可达集，$0\le a<a+s\le1$。给定 $A$ 后任选两个非负有限表 $h,f$，只要求 $f$ 支撑在 $A$。写 $Y(h)=\sum_i h_i Y_i$，并记
$$
  Z(h)=\mu e^{Y(h)},\quad
  \mu_h(dS)= Z(h)^{-1}e^{Y(h)}\mu(dS),\quad
  M_f(h)=\mu_h Y(f),\qquad K(f,f)=\mu Y(f)^2 .
$$

## 结论

存在 $0<c\le1$，使
$$
 \boxed{\quad
 \mathbb E\left[\exp\left(-2\sum_{i\in A'}h_i\right)\middle| A\right]
    \le\left(\frac{\mu e^{Y(h)+X(f)}}{Z(h+f)}\right)^{cs^2}
    \le\left(\frac{Z(h)Z(f)}{Z(h+f)}\right)^{cs^2}.
       \quad}                                                       \tag{1}
$$
因此只要 $f\ne0$，
$$
 \boxed{\quad
 \mathbb E\left[\exp\left(-2\sum_{i\in A'}h_i\right)\middle| A\right]
       \le \exp\left\{-\frac{c s^2 M_f(h)^2}{2 K(f,f)}\right\}.
       \quad}                                                       \tag{2}
$$
可以同时给定同一个起点集的更早可达集。对三维零场平移不变参考态的全格图，有限支撑的公式仍成立。若在一般 $N$ 的有限图中先给定活动平面的长度，按[逐表时钟](../sign/curvature.md)也成立。此时所有自旋量均按这一张条件角图计算，场可预乘该处的平面长度，(2) 要求对应的方差正。

## 随附加场一起抽标记

固定 $A$。独立于物理喷洒，由 $\mu_{h+f}$ 抽自旋，给定这份自旋后独立抽
$$
                   L_i\sim{\rm Poisson}(h_i(1+Y_i)).
$$
抽标记时用 $h_i$，原自旋场则是 $h_i+f_i$。可先抽与自旋独立的 $\operatorname{Poisson}(2h_i)$，令非零位置组成 $B$，再以概率 $(1+Y_i)/2$ 独立保留每份计数。此时 $\{i:L_i>0\}\subset B$。记 $p_f(l)$ 为 $L$ 的律，$\nu_l$ 为在零场 $\mu$ 上只乘 $\prod(1+Y_i)^{l_i}$ 再归一的概率。直接消掉 Poisson 指数得
$$
    p_f(l)=p_0(l)\frac{Z(h)}{Z(h+f)}\nu_l e^{Y(f)} .                 \tag{3}
$$

在 $A\cap B=\varnothing$ 时，按[硬钉的扩张](../sign/stiffness.md#曲率及两端扩张)，有
$$
     e^{-I(A,B)}
       \le \frac{\mu^{B}e^{X(f)}}{\mu^{B}e^{Y(f)}}
       \le \frac{\nu_l e^{X(f)}}{\nu_l e^{Y(f)}} ,                  \tag{4}
$$
其中 $\mu^B$ 将 $B$ 全钉成 $Y+$。说明第二步的方向。给定 $B$ 内的全部 $|Y|$ 后，$\nu_l$ 在这些点的 $Y$ 符号场是 $l_i\operatorname{arctanh}|Y_i|$。先把这些场增到正无穷，再将该组 $|Y|$ 升到一。在 $B$ 以外的 $|Y|$ 表上，两步都给递增密度比。第一步只增加同向符号磁化，第二步还削弱补空间边。用[钉扎比较](../resample/pin.md#独立钉扎支配真场)的格条件及 Griffiths、圆周 Ginibre 即得。给定表后展开两个指数，$Y$ 的单项式均值随两步不减，$X$ 的单项式均值随两步不增。后者用补空间零场符号或圆周的非负 Fourier 展开。因 $f$ 不读 $B$，两次比较可以先逐个计算条件期望，再去掉 $B$ 内的固定长度。

给定 $A,B$ 和从 $B$ 到时刻 $a$ 的可达集，未相遇时用[两次时钟 (1)](../sign/stiffness.md#条件不相连概率)。令 $H=\mathbf1_{\{A\cap B=\varnothing\}}\exp[-I(A,B)]$，相交时直接定义为零。因另一端可达集包含 $B$，未达 $B$ 的条件概率至多 $H^{cs^2}$。已经相遇时左侧为零。按 (3)–(4) 平均有
$$
 \begin{aligned}
     \mathbb EH
       &\le \sum_l p_f(l)\frac{\nu_l e^{X(f)}}{\nu_l e^{Y(f)}}\\
       &=\frac{Z(h)}{Z(h+f)}\sum_l p_0(l)\nu_l e^{X(f)}
         =\frac{\mu e^{Y(h)+X(f)}}{Z(h+f)} .
 \end{aligned}
$$
最后一步是 $f=0$ 的标记试验。由凹性 $\mathbb E H^{cs^2}\le(\mathbb E H)^{cs^2}$。先给定物理图，未达独立上包络 $B$ 的概率就是 (1) 左边。合用[两块比较](../doubling/split.md#分量配对与指数矩)得 (1)。

把 $f$ 改为 $t f$，$\log Z(tf)\le t^2K(f,f)/2$，而 $\log Z(h+tf)-\log Z(h)\ge t M_f(h)$。取 $t=M_f(h)/K(f,f)$ 得 (2)。早期资料和从周期到全格的传递用[后选有限目标](../sign/cascade.md#后选目标和条件核)。先固定有理数值的有限表，对所有这样的表和支撑取可数交，再连续逼近即可。有限图内若只给定平面长度表，整个证明在该条件 XY 图上逐式进行。
## 同一窗内的体积

现在取三维、$\beta\in\mathcal D_N$ 且 $m_*(\beta)=0$，仍以 $K,X_r,M_j$ 和 $c_D$ 表示[二进容量](../sign/growth.md#由方块人数求容量)中的量。若 $D$ 为任一二进方块，$D^{+l}=D+Q_l$，$l\ge1$，则对
$$
             0<h\le c_0(l^3X_l)^{-1/2}
$$
有
$$
 \boxed{\qquad
  \mathbb E[e^{-2h |A'\cap D^{+l}|}\mid A]
         \le \exp[-c s^2 h^2 X_l^2 c_D(A)] .
       \qquad}                                                      \tag{5}
$$
事实上给 $D^{+l}$ 加场 $h$。对任意 $x\in D$，只保留 $x+Q_l$ 上的场。分子中一次项有 $h X_l$，其余非负，分母至多 $\exp(C h^2 l^3 X_l)$。补回场后该点磁化不减，见[同向与垂直表](../sign/stiffness.md#曲率及两端扩张)。取 $f$ 为 $D\cap A$ 上的最优概率，$K(f,f)\le C/c_D(A)$，代入 (2) 即得。空集情形直接成立。

特别取 $h=c_0/\sqrt{l^3 X_l}$，
$$
    \Pr\left(
         |A'\cap D^{+l}|<
               c_1s^2\,\frac{X_l^{3/2}}{l^{3/2}}\,c_D(A)
                                     \ \middle|\ A\right)
         \le \exp[-c_2s^2 c_D(A) X_l/l^3] .                        \tag{6}
$$
由 (5) 用 Markov 即得。右侧只在 $s^2 c_D(A)$ 相对 $l^3/X_l$ 足够大时给强尾。所计点用全格连通，没有把路径限制在扩大窗内。
