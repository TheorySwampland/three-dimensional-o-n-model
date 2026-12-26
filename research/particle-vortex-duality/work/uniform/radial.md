# 弱四次势下的径向块指数矩

**研究推导，待复核。** 偏大半径在原实积分中控制，偏小半径先对紧角作正 Fourier 展开。两份测度共用同一径向边缘。这样可把 $r_i^2-v^2$ 的尺度压到 $1/\sqrt\lambda$，即使 $\lambda$ 只取优选半径平方的倒数阶。

## 结论

取[普通规则格模型](regular.md)，允许将 $T=*d$ 的部分列关掉成为 $T'$。完整标量跳跃仍为 $\tfrac12|\varphi_y-e^{ib_l}\varphi_x|^2$，面权为
$$
   \exp\{-\tfrac12(Y,A^{-1}Y)\},\qquad
       Y=n+T'b/(2\pi),\qquad A\succ0,
$$
真空含全部周期。$v\ge v_0,\lambda v^2\ge L_0$，下界常数取得足够大。对任意站集 $S$，有
$$
         \boxed{\quad
           E_0\exp\left(a\lambda\sum_{i\in S}(r_i^2-v^2)^2\right)
                              \le e^{C|S|} .
          \quad}                                                   \tag{1}
$$
$a,C>0$ 与体积、$S$、$\lambda,v,A,T'$ 均无关。若用真空分母的外荷积分 $[q;\cdot]$，同一界成立。因而整块有
$$
  [q;\sum_{i\in S}(r_i^2-v^2)^2>C_1(|S|+x)/\lambda]\le e^{-x}.
                                                               \tag{2}
$$

## 两个单站上尾

记 $s_i=r_i^2$，径向先验为常数倍的 $ds_i$。令 $u_i=(s_i-v^2)_+$，$w_i=(v^2-s_i)_+$。邻接按重数计，度数 $d=6$。在原正测度中给定其它半径、所有角及整数表，$s_i\ge v^2$ 时条件密度 $f_i$ 满足
$$
  \begin{aligned}
     \partial_{s_i}\log f_i
       &=-2\lambda u_i-\tfrac d2+
                     \tfrac12\sum_{j\sim i}(r_j/r_i)\cos b_{ij}\\
       &\le -2\lambda u_i+\frac1{4v^2}\sum_{j\sim i}u_j .
  \end{aligned}                                                    \tag{3}
$$
用了 $r_j/r_i\le1+u_j/(2v^2)$。

对另一方向，把整数高斯在散度 Fourier 反演后作 Poisson 求和，再积紧角。固定对偶角与整向量时，链因子成为 $I_{k_l}(r_ir_j)$，$k_l$ 是由 $T'^\mathsf T$ 作用在整向量得到的整数，因为 $\partial T'=0$。其余因子均非负且与半径无关。带荷只增加模一相位，故非负径向测试的带荷值以真空上控。这里允许任意正定 $A$，Poisson 求和只把对偶高斯换成矩阵 $A$。

在此正表示中，固定其它半径和对偶变量。需要对 $0<r_i\le v$ 控制
$$
       \frac{r_j}{r_i}\frac{I_{k_l}'(r_i r_j)}{I_{k_l}(r_i r_j)}
           \ge 1-\frac{w_j}{v^2}-\frac{C_0}{v^2}.                 \tag{4}
$$
由[单链双角平方](radius.md#有限图上逐点的尾界)，$I_{k}/I_0$ 随参数不减，故左边以 $k=0$ 的值下控。$I_1(x)/(x I_0(x))$ 不增，因以 $x^2/4$ 展开的分子、分母系数比为 $1/(2(n+1))$，两两合并求导后的项即可。于是下界可用 $(r_j/v)I_1(vr_j)/I_0(vr_j)$。单链矩估计 $I_1(x)/I_0(x)\ge1-C_0/x$ 由 $1-\cos b\asymp b^2$ 和高斯积分给出。再用 $r_j/v\ge1-w_j/v^2$ 即得 (4)。零半径用极限或忽略零测集。

因此以 $w_i=v^2-s_i\ge0$ 为变量的对偶条件密度 $\tilde f_i$ 满足
$$
   \partial_{w_i}\log\tilde f_i
      \le -2\lambda w_i+\frac1{2v^2}\sum_{j\sim i}w_j
                                      +\frac{C_0 d}{2v^2} .        \tag{5}
$$
这一步保留了跳跃项与对角质量之间的抵消。

## 从条件偏差到整块

令 $P$ 为邻接矩阵乘 $1/(4\lambda v^2)$，$a_* = C_0 d/(4\lambda v^2)$。对 $z=u,w$ 先后定义
$$
                D_i(z)=(z_i-(Pz)_i-a_*)_+ .
$$
由 (3) 或 (5)，给定相应的其余变量，在 $z_i>(Pz)_i+a_*$ 后，超出的量的密度与 $e^{-\lambda y^2}$ 之比不增。因而条件在超出时，该量随机不超过正半高斯，截断上端也无妨。于是
$$
        E\big(e^{\lambda D_i(z)^2/2}\mid\text{其余变量}\big)\le\sqrt2 .
                                                               \tag{6}
$$
若同时留下互不相邻的一组站，则给定其余变量后这些站条件独立，且各自的 $(Pz)_i$ 已固定。在两份表示中这都成立。按至多 $d+1$ 色的站着色，以 Hölder 合并各色，得到对任一组 $0\le t_i\le1$，
$$
             E_0 e^{a_1\lambda\sum t_i D_i(z)^2}
                         \le e^{C_1\sum t_i}.
                                                               \tag{7}
$$
这里分别在两份表示中计算，其左端只依赖半径；每色的分数次幂用 Jensen 估计。

取 $L_0$ 使 $P$ 的行列和均至多 $1/2$。$K=(I-P)^{-1}$ 逐项非负，行列和至多二，且 $z\le K(D(z)+a_*)$ 逐点成立。由 Cauchy–Schwarz，
$$
         \sum_{i\in S}z_i^2
               \le C\left(a_*^2|S|+\sum_j t_j D_j(z)^2\right),
           \qquad t_j=\tfrac12\sum_{i\in S}K_{ij}\le1 .
$$
$\sum_j t_j\le |S|$，$\lambda a_*^2\le C/(\lambda v^4)\le C$。代入 (7)，在共同径向边缘上以 Cauchy–Schwarz 合并 $z=u,w$ 即得 (1)。这也给[消角密度](projected.md#典型集上的对数权)中出现的半径总误差一个不依赖最大单站值的处理方法。
