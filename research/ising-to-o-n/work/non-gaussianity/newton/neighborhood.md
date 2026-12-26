# 真实标记附近仍有末图响应的损失

**研究推导，待复核。** 用[整行响应](response.md)的三维零场最近邻铁磁球面模型、[偶周期磁化率端点](../../continuity/endpoint.md)的周期热力学极限与全部记号。先在任一 $1<\rho<3$ 二荷纪录处比较，不用 W。记
$$
     \theta_R=b_R/g_R,\qquad B_l=\max_{1\le h\le l}(h/l)^3 b_h .
$$

## 保留局部二荷

设 $1\le l\le cR$，$c$ 充分小。给出以下两个充分条件，满足其中任何一个即可。

* 任意固定有限 $N\ge3$，$(1+l)^2\theta_R\le c_1$。
* $N=3,4$，$\theta_R\le c_1 g_{2l}$。

这里 $c_1$ 是充分小的固定正数。对每个 $\epsilon>0$ 有
$$
       \boxed{\qquad d_R\gtrsim_\epsilon
                      R^{-\epsilon}\, b_R/B_l .\qquad}             \tag{1}
$$
若 $3/2<\rho<3$，另有 $d_R\gtrsim_\epsilon (l/R)^{\rho+\epsilon}$。第二个条件使用实际普通二点，允许在 $g_{2l}$ 较大时将位置移得更远。特别可在 $l$ 至多为 $Rg_R^2/b_R$ 的充分小固定倍数时使用，因为有[轴值的尺度比较](../../continuity/prediction.md#逐点的尺度比较)。对于 $N=3,4$，磁上指数二已由[严格幂](../summable/strict.md)排除，本处不要求磁上指数二。

在第一种条件下，[移到附近 (7)](response.md#将记录位置在附近均匀展开)的右侧至多为 $m_j\,\mathbb E T_i/2$。第二种条件下同样有
$$
     \mathbb E\,T_i G_q(j,F)\le\tfrac12 m_j\,\mathbb E T_i
                 \quad(i\in I,\ |i-j|_\infty\le l).               \tag{2}
$$
事实上对每个非负窗 $F$ 和 $H_{ij}=\langle z_i z_j\bar z_F^2\rangle$，
$$
                      (G_{ij}H_{ij})_{ij}\succeq0 .
$$
用[逐项积的双角证明](../reconnect/product.md#有限图上的结论)，把两根相同的根腿换成任意两点 $u,v$。固定两份长度的无序对并令 $\varepsilon$ 为交换符号，根处的公共乘子变成 $r_u r_v$，仍是 $\varepsilon$ 的非负系数多项式。角函数变成
$$
       \sum_j f_j r_j q_j
             \exp\{\mathrm i(\phi_u+\phi_v-2\phi_j)\},
$$
这里 $f_j$ 是实检验向量，$r_j,q_j$ 按所引页表示两份平面长度，$r_j q_j$ 不含交换符号。另一份角仍给相同函数的共轭。其余角积分及余块的符号计算不变，故每一位置对的矩阵半正定。乘 $F_u F_v$ 求和即得所需版本。于是
$$
             G_{ij} H_{ij}\lesssim\sqrt{H_{ii}H_{jj}}
                                      \lesssim b_R .
$$
由[最大坐标上的反射 (5)](../onset/radial.md#最大坐标上的反射)，$G_{ij}\gtrsim g_{2l}$。代入[三荷比较 (3)](response.md#一次标记的严格损失)及该页 (5) 即得 (2)。

故把 $Y$ 改为 $Y^{(l)}$ 后，[事后选窗 (1)](response.md#有限图)左边仍有固定正下界，$d_R D_l\gtrsim1$。用[两次真访问 (4)](../returnpath/triangle.md#一条内边的两次真访问)合计该页 (8) 的近对时，可在每个二进档 $h$ 保留 $C_\epsilon R^\epsilon b_R B_h$，由于 $h^3 B_h\le C l^3 B_l$ 于 $h\le2l$，对数损失并入任给的小幂。这就有 (1)。另一项用[按尺度比的二阶代价 (9)](response.md#将记录位置在附近均匀展开)。

## 先作空间平均仍需大能量

现在设 $x=2$，$\rho,\eta,\gamma,\xi$ 如[相对能量](energy.md)。若沿所选列 $\theta_R\to0$，取
$$
          L=\lfloor c_2/\sqrt{\theta_R}\rfloor,\qquad
          U^{(L)}=\operatorname{Unif}(Q_L)*G_q(\cdot,F).
$$
则在[该页 (1)](energy.md#一张确定窗与一条普通桥)第一式中可以把 $U$ 换成 $U^{(L)}$。也就是说，单条桥路径上的原子在磁窗的响应中可以先平均到格距趋于无穷的一片区域，再由末图场给出相同的相对 Dirichlet 能量下界。若 $p<2$，因为 $g_R=R^{-1-o(1)}$，有 $L\ge R^{(2-p)/2-o(1)}$。

为证，只须把该页 (4) 改在 $Y^{(L)}$ 上，用 (2) 代替精确根处的 $N/(N+4)$。令 $l=\lceil R d_R^\gamma\rceil$。由 (1) 后的尺度比下界及 $\gamma(\rho+\eta)<1$ 有 $L/l\to0$。在该页 (5) 用 $Y^{(L)}*\operatorname{Unif}(Q_l)$。其 $B,\mathbb E\Lambda^2$ 仍有常数上界，平方和由卷积收缩至多是 $Y^{(l)}$ 平方和，支撑不越出稍大的内盒。于是带号窗仍可用 $a=Y^{(l)}-Y$，有 $a\cdot U^{(L)}\ge c_0$ 于固定正概率的事件。这里原图误差为 $a\cdot(\operatorname{Unif}(Q_L)*m)$，由初图能量的平移不变性和凸性，其模仍为 $o(1)$。再用该页 (7) 即得所述推广。此处只有每次都用同一个固定正比例小盒 $J$，没有将不同末图的梯度拼接。
