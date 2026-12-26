# 全温区逐键对数响应的平方和

研究推导，待复核。沿用[角矩实扰动](tilt.md)和[实表的三个平方和](../thresholdshell/contrast.md)，$N\ge2$ 固定，$0\le h\le1$。记
$$
 b_e=\partial_{J_e}\log C\big|_{J\equiv\beta},\qquad
 q_x=\tfrac14\sum_{e\subset x+[0,1]^3} b_e,\qquad
 b^0_e=b_e-\tfrac1{12}\sum_{x:e\subset x+[0,1]^3}q_x .
$$
导数只改一条真实键。令 $L=1+\log(1/C_0)$。在正紧逆温区间有
$$
 \boxed{\begin{aligned}
         &\|b^0\|_2+\|\nabla q\|_2\lesssim_n \sqrt L,
               &&\sum_e |b_e|^{72/13}\lesssim_n L ,\\
         &\|b\|_2\lesssim_n \sqrt{K_h(\beta)L},
               &&\int_I\sqrt{K_h(\beta)}\,d\beta\lesssim |I|^{36/59}.
 \end{aligned}}                                                     \tag{1}
$$
第一行允许指定 $\beta_*$。末项对所有子区间 $I$ 成立，包括固定场的有序、无序两侧及零场。特别若 $C_0$ 随 $\beta$ 可测地换表，只需标签数一致有界，在第二行可将 $\|b\|_2/\sqrt L$ 积分。下面还证明[共同标量项的可和余差 (1)](trace.md#结论)三行可同时取全部 $N\ge2$ 及 $0\le h\le1$。

## 共同的压强模

写 $e(\beta,h)=\partial_\beta p_h(\beta)$。有
$$
     |e(\beta,h)-e(\beta',h)|\lesssim |\beta-\beta'|^{13/59}.
                                                                    \tag{2}
$$
对 $N\ge3$ 用[斜轴的场增量](../anisotropy/oblique.md#斜轴下的一次撤点与二值探针)，对 $N=2$ 用[沿格路分配的磁腿 (2)](../response/fan.md#逐层分配的磁腿与整个温区的撤场)，均有 $M_h-M_{h/2}\lesssim h^{1/23}$。据[温度与场的积分 Cauchy](../thermal/entropy.md#各格轴可有不同耦合)，
$$
     |e(\beta,h)-e(\beta,0)|\lesssim h^{13/69},\qquad
     |e(\beta,h)-e(\beta',h)|\lesssim h^{-2/3}|\beta-\beta'| .
$$
这里只用各向同性。若 $h\ge |\beta-\beta'|^{69/59}$，由第二式即可。否则同时移到该场强再作比较即可。零场一阶导数由压强收敛及梯度的一致极限给出。用 (2) 对 $K_h$ 的二阶差商作[短区间和长区间拆分](../thermal/entropy.md#熵和积分)即给 (1) 最后一项。

## 有号键表

令 $f_x=\frac1{12}\sum_{e\subset x+[0,1]^3}t_e$。按[立方体棋盘](../thresholdshell/contrast.md#加回标量)，用 (2) 替换共同标量的曲率上界，对每个有限实表有
$$
       \log Z(t)\lesssim\sum_e t_e^2+\sum_x |f_x|^{72/59}.
                                                                    \tag{3}
$$
大系数时用有界性即可。按[单向能量的盒和及谱锥步骤](trace.md#标量与单边的上界)，一个 $R$ 盒中模至多一的任意有号键能和的中心二阶矩至多 $C R^{6-13/12}$。事实上取系数共同乘 $\pm R^{-59/24}$ 后 (3) 有界。两盒平均与谱锥的论证不变，各向异键用反射 Cauchy。故相同的 $r^{-13/12}$ 首行与 $r^{-3-1/24}$ 混合余差对全部分量、所有这些场都成立。

对 $b^0,\nabla q$ 的有限线性测试分别只改动 $D_e$ 及 $U(x)-U(x+e_l)$。取[两类实表 (1)](../thresholdshell/contrast.md#实方向上的估计)和[角矩比的导数 (3)](tilt.md#结论)，在所有有限支撑上作二范数对偶，即得 (1) 第一项。第二行首项改取 $g=f$。这些平方和中各个方向都已保留。

最后用[角矩的泊松观测](tilt.md#让观测后的一阶矩保持有界)。有 $\mathbb E_Q k_e-\mathbb E_P k_e=\beta b_e$，且 $\sup_e |b_e|\lesssim_n1$。对 $|u_e|\le c$，先条件于自旋再用 (3)，得
$$
 \log\mathbb E_P\exp\sum_e u_e(k_e-\mathbb E_P k_e)
               \lesssim\sum_e |u_e|^{72/59}.
$$
熵变分不等式的另一项 $D(Q\|P)\le L$。令有限表上 $u_e=\epsilon\operatorname{sgn}(b_e)|b_e|^{59/13}$，$\epsilon$ 充分小，吸收右端即得 (1) 剩余项。

这些估计没有给 $\sum b_e$ 的符号或绝对和。特别是 $q$ 可以在大距离上缓慢变化。排除阈值差仍需要温度方向的实际下界，排除重入需要控制负响应。
