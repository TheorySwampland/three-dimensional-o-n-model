# 任意组角差的弱 Fourier 扰动与温度区间

研究推导，待复核。取有限铁磁 XY 图，每条边固定一个方向，$d_e\theta=\theta_i-\theta_j$，键强 $J_e\ge0$。图不须连通，可以包括任意多份独立复制和不取角积分的零角鬼点。基准权为 $\exp\sum_e J_e\cos d_e\theta$，用 $c_J(A)$ 表示任意整数荷表 $A$ 的归一 Fourier 矩。对每个有限有标号边表 $E$，允许将基准权乘一因子 $P_E((d_e\theta)_{e\in E})$。不同表可有重复或重叠，表内每条边列一次。各因子实、非负，设
$$
        P_E(t)=\sum_{n\in\mathbb Z^E}p_{E,n}e^{\mathrm i n\cdot t},
                  \qquad p_{E,0}>0 .
$$
用 $c_{J,P}$ 表示这种改动后的归一矩。

## 比较

给每个表分配正数 $s_{E,e}$，$e\in E$，记 $\delta_e=\sum_{E\ni e}s_{E,e}$。用第一类修正 Bessel 函数设
$$
      b_s(n)=\sup_{k\in\mathbb Z}
           \frac{I_k(s)}{\sqrt{I_{k+n}(s) I_{k-n}(s)}} .
$$
取 $s>0$，有 $b_s(0)=1$ 且
$$
      1\le b_s(n)\le e^{s^2/4} 2^{|n|}|n|!\max(1,2/s)^{|n|}.
$$
下界只须取 $k=0$。上界用 Bessel 级数将 $I_k(s)$ 夹在 $(s/2)^{|k|}/|k|!$ 及其 $e^{s^2/4}$ 倍之间。对于 $k\ge n\ge0$，$\sqrt{(k+n)!(k-n)!}/k!$ 随 $k$ 不增，起点至多 $2^n$。对于 $0\le k<n$，$\sqrt{(n+k)!(n-k)!}\le\sqrt{(2n)!}\le2^n n!$。其余符号同理。

若每个表都满足
$$
      \sum_{n\ne0}|p_{E,n}|\prod_{e\in E} b_{s_{E,e}}(n_e)
                              \le p_{E,0},                          \tag{1}
$$
则对所有 $A$ 同时有
$$
                   \boxed{\quad |c_{J,P}(A)|\le c_{J+\delta}(A).\quad} \tag{2}
$$
若 $p_{E,n}$ 都非负，还有
$$
                           c_J(A)\le c_{J,P}(A)                      \tag{3}
$$
且 (3) 不要求 (1)。这些比较不含图大小、表数、表中不同边的空间距离及 $A$ 的腿数。例如在一列任意选定的边表上各乘
$$
                     1+t_E\cos\Big(\sum_{e\in E}n_e d_e\theta-\phi_E\Big).
$$
若每表 $\sum|n_e|\le m$，每边至多出现在 $D$ 个表中，则 $0\le t_E\le c_{m,D}\delta^m$ 时可在 (2) 右侧对全部键统一加任意指定的 $0<\delta\le1$。各 $\phi_E$ 可任意，在全为零时还可用 (3)。

## 正定核的计算

对一个表先将各角差看作独立变量，用 $s_e=s_{E,e}$。在该表的两个环面变量 $x,y$ 上有正半定核
$$
             K(x,y)=\exp\Big(\sum_{e\in E}s_e\cos(x_e-y_e)\Big)
                                                P_E(x+y).          \tag{4}
$$
事实上去掉 $P_E$ 后 Fourier 阵为正对角 $D(k)=\prod_{e\in E}I_{k_e}(s_e)$。乘上第 $n$ 项时，矩阵元在行 $k+n$ 列 $k-n$ 处为 $p_{E,n}D(k)$。在任一有限支撑向量上，此项二次型的模至多为
$$
      |p_{E,n}|\prod_{e\in E} b_{s_e}(n_e)
                        \sum_j D(j)|v_j|^2 ,
$$
只须把两个位置各自的 $\sqrt D$ 提出再用 Cauchy。矩阵 Hermite，(1) 保证对角项支配其余全部项。绝对收敛使这种正性也适用于角空间的连续核。

比较改图与 $J+\delta$ 图。取两份独立角，强图用 $\alpha-\gamma$，改图用 $\alpha+\gamma$，独立均匀先验按此换元不变。两图相乘时基准键贡献
$$
                      e^{2J_e\cos d_e\alpha\cos d_e\gamma},
$$
这是正半定核，其余恰为 (4) 的乘积，将 $x,y$ 各自拉回到相应各边角差。表内即使有闭路约束，正性也不变。逐点乘积仍正半定。对任意实数 $\phi$，两种读数之差为
$$
 \cos(A\cdot(\alpha-\gamma))-\cos(A\cdot(\alpha+\gamma)-\phi)
   =2\sin(A\cdot\alpha-\phi/2)\sin(A\cdot\gamma-\phi/2).
$$
故对联合权积分非负，优化 $\phi$ 得 (2)。条件 (1) 也保证实际角差支撑上的改图配分严格正。若有非零项，$b_s(n)>1$ 对 $n\ne0$ 可由 $I_0(s)>I_n(s)$ 看出，所以 $P_E$ 实际有正下界。

对 (3) 把改图放在 $\alpha-\gamma$ 一侧，基准图放在 $\alpha+\gamma$ 一侧。新增的各 $P_E(d\alpha-d\gamma)$ 本身就是正半定核，取 $\phi=0$ 即可。在此各 Fourier 系数非负，不论角差约束如何，零项总给正配分。

## 中间温带的闭合性

假设三维最近邻 XY 上有 $\beta_\chi\le\beta<\beta+\delta<\beta_c$，并把上面的任意因子加入 $\beta$ 图，逐边总预算至多 $\delta$。可用自由盒或普通周期盒，因子数随盒增长，可以每个盒另选表及因子。若各表只含普通边，(2) 对任意固定窗极限给出
$$
                 |c_{\beta,P}(x-y)|\le G_{\beta+\delta}(x-y).
$$
若系数都非负，(3) 左侧给 $G_\beta$ 下界，故这样的极限仍有无穷磁化率，且无点积长程序。即使固定多层，跨层表的支撑任意，右侧对各层的电荷表还可分别计算，取各层强图矩之积。

例如两层独立起步，取 $w_i=z_i^{(1)}\bar z_i^{(2)}$，对每条边各乘 $1+t\operatorname{Re}(w_i\bar w_j)$。只需 $0<t\le c\min(1,\delta)^2$，便有
$$
  G_\beta(x-y)^2\le\langle w_x\bar w_y\rangle_{\beta,P}
                                   \le G_{\beta+\delta}(x-y)^2.
$$
这给重叠磁化率发散和无长程序。三层起步并用 $w_i=z_i^{(1)}z_i^{(2)}z_i^{(3)}$ 时，取 $t\le c\min(1,\delta)^3$，上界为三次方，磁化率反而有限。[三份磁场的高斯尾](third.md#结论)也保留，只须把任一有限个系数的和取偶数矩，逐项用 (2) 和绝对值系数，再用独立图估计。对单层 $z^q$ 及固定 $q\ge3$ 同样成立。

这里没有证明两层模型中的 $w$ 本身是通常的最近邻 XY。特别是一个 $w$ 源包含两份普通单位荷，穿过一个截面时两根普通路径可以在不同的边上通过。直接对 $G_\beta^2$ 重复原来单根开迹的逆磁化率估计，在这一步尚有缺口。条件 (1) 也不允许把有限的 Fourier 多项式自动换成任意小的指数高谐波势。
