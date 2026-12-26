# 给定全部角时间后的加权点对平均

研究推导，待复核。沿用[端点盒外的时间](exterior.md)，假设三维最近邻零场 XY 有 $\beta_\chi<\beta_c$，取开温带内几乎每个 $\beta$。这里在两个端点都分散时读完整时间，不要求留下未读区。用最大范数，固定 $C_0<\infty$。对距离在 $[R,C_0R]$ 的有序点对取非负权 $\nu_{xy}$，总和一。可以任意远地分散在全格上。假设对给定的 $\lambda>0$ 有
$$
        \max\left\{\sup_x\sum_y\nu_{xy},\quad
                       \sup_y\sum_x\nu_{xy}\right\}\le C_0R^{-\lambda}.
$$
权在看到角时间以前确定，可依赖普通二点，不要求两个端点独立。

## 结论

用[普通严格幂](../xy/endpoint.md#结论)的 $1<p<3/2$。记
$$
    F=\sum_{x,y}\nu_{xy}\frac{G_u(x,y)}{G_\beta(x-y)},\qquad
    \sigma=\min\{\lambda p/3,\,2p-3/2\}.
$$
在参数 $\beta$ 的真空时间律 $P_\beta$ 下 $\mathbb E F=1$。对 $0<\gamma<\sigma/2$ 存在 $\eta>0$，对每个 $D<\infty$，充分大的 $R$ 上有
$$
 \boxed{\qquad
       P_\beta\{F<1-R^{-\gamma}\}\le e^{-R^\eta},\qquad
       P_\beta\{F>1+R^{-\gamma}\}\le R^{-D}.
       \qquad}                                                      \tag{1}
$$
估计一致于给定的权，未在概率内对所有权取上确界。可同时对多项式个预定权或与时间独立的随机权使用。对于下尾，甚至可以同时对 $\exp(R^{\eta/2})$ 份权取并。

例如任取 $m\ge R^\lambda$ 对相距在上述范围内的匹配点对，匹配本身可以不在平面上。给各对相同权得到各自归一后的点积之平均。若两端分别限于边长 $R^\alpha$ 的两个小盒，$0<\alpha<1$，则各对的普通点积一致可比。对于盒中所有点对可取权正比于 $G_\beta(x-y)$，得到给定时间后的两盒总点积除以普通总点积，此时可取 $\lambda=3\alpha$。

## 一条边的费用

先取有限支撑及充分大的自由盒。令 $A_{xy}=G_u^\Lambda(x,y)$，按原公式用 $A$ 代入得 $F^\Lambda$，分母仍用普通全格 $G_\beta$。选有理数 $\gamma<\theta<\sigma-\gamma$，令 $M\le R<2M$ 为二进，$h=M^{-\theta}$。在 $s\in[\beta-h,\beta+h]$ 上取有限盒的时间律 $P_s^\Lambda$，测试函数 $F^\Lambda$ 本身不随 $s$ 改变。定义
$$
    D_e(u)=(1+\tau_e^{-3/2})
        \sum_{(i,j):\{i,j\}=e}\sum_{x,y}\nu_{xy}
                         \frac{A_{xi}(u) A_{yj}(u)}{G_\beta(x-y)} .
$$
如[外区的单边式 (3)](exterior.md#远处每条边的最大改动)，在两个有序表 $v\ge u$ 间，
$$
                    F^\Lambda(v)-F^\Lambda(u)
                       \le C\sum_{e:v_e\ne u_e}D_e(v).              \tag{2}
$$
对任意固定 $q\ge3$，有
$$
        \sup_e \|D_e\|_{L^q(P_s^\Lambda)}
                   \le C_q (\log R)^C R^{-\sigma}.                 \tag{3}
$$
事实上对给定的 $x,y$，若 $e$ 离 $x$ 或 $y$ 不超过 $R/\log^3 R$，按[外区证明](exterior.md#远处每条边的最大改动)，乘积中的较远因子可在任意固定阶范数下用 $C_q(\log R)^C G_\beta(x-y)$ 支付。这用[小温差比较 (2)](exterior.md#任意方向上的小温差)，只需把 $[R,C_0R]$ 分成有界个二进段，温差上界可乘任意固定常数，证明不变。近因子给出 $C_q(1+\operatorname{dist}(x,e))^{-p}$ 或相应 $y$ 项。对 $x$ 边缘 $\nu_1$ 有
$$
       \sum_x \nu_1(x)(1+\operatorname{dist}(x,e))^{-p}
                          \le C R^{-\lambda p/3}.
$$
只须在半径 $R^{\lambda/3}$ 内用点权上界求和，外部用总质量。另一边缘相同。若 $e$ 距两端都更远，两因子都可用 $C_q R^{-p}\log^{3p}R$，分母至少 $c R^{-3/2}$，得 (3)。

还需控制所有边的最大值，不能把盒体积视为 $R$ 的多项式。由普通二点的三次幂可和性及各固定高矩比较，有
$$
            \sum_e \|D_e\|_{L^q(P_s^\Lambda)}^3\le C_q R^{9/2}.
$$
这是只保留 $A_{xi}$，按 $x,y$ 的权作 Jensen，再用 $\sum_i(1+|i-x|)^{-3p}\le C$。故对固定 $\delta>0$ 及任意 $K$，有
$$
          P_s^\Lambda\{\max_e D_e>R^{-\sigma+\delta}\}
                                           \le R^{-K}.             \tag{4}
$$
确实对各边取 $q$ 次 Markov，余下的 $q-3$ 次使用 (3)，再取 $q$ 充分大即可。

## 比较事件的概率

[小温差比较 (2)](exterior.md#任意方向上的小温差)及有限盒穷竭给出，在足够大的盒中，对全部上述 $s$，
$$
               |\mathbb E_{P_s^\Lambda}F^\Lambda-1|
                                             \le R^{-\gamma}/8.
$$
对门槛 $1\pm R^{-\gamma}/4$ 使用[两侧事件的温度导数 (5)](exterior.md#两侧事件的温度导数)。下尾在 $[\beta-h,\beta]$，上尾在 $[\beta,\beta+h]$。给定事件后的 $F^\Lambda$ 均值与原均值相差至少 $R^{-\gamma}/8$。在有序耦合中以 $N$ 记不等边数，(2)、(4) 给
$$
                R^{-\gamma}/8\le C R^{-\sigma+\delta}\mathbb E N
                                                   +O(R^{-10}) .
$$
这里 $F^\Lambda\le C R^{3/2}$，在下尾中 (2) 的大表为原律，直接取 $K$ 充分大。在上尾先反设最左端的事件概率至少 $R^{-D}$，则大表按上尾条件取样，(4) 付出至多 $R^D$，也可用充分大的 $K$。把 $\delta$ 取到 $\sigma-\delta-\gamma>\theta$，将有相应符号的对数概率导数在所选区间积分，即得 (1)。

固定有限支撑先让盒穷竭，用[完整时间的条件点积](../xy/logline.md#全格上的条件角律)得到有限个点对的联合极限。一般可数支撑取有限截断并归一，边缘上界至多付二。整个过程留有门槛常数的余量。因为 $\mathbb E F=1$ 且各项非负，截断极限也在一阶均值下成立。最后如[外区的最大值估计](exterior.md#送到整个外区)，把 $F$ 换成给定任意部分记录后的条件均值，或沿任意逐次读取策略取单侧最大偏差，都有同样结论。
