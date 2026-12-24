# 正场普通链的时间与二荷供体的温度代价

研究推导，待复核。固定 $\beta_\chi\le\beta\le\beta_c$，三维最近邻 XY 取自由极限。用 $z=X+\mathrm iY$，$c_h(P)=\langle z^P\rangle_h$，$G,g,k,H$ 取[零场的记号](duration.md)。其余符号为
$$
 \begin{aligned}
     F_h(x)&=c_h(x-o),\qquad M=\langle X_o\rangle_h,\qquad Q=\langle\cos 2\theta_o\rangle_h,\\
     S(x)&=\langle Y_x X_oY_o\rangle_h,\qquad D_h=Q/(hM),\qquad
     X_l=\sum_{|x|\le l}G(x),\\
     r&=\min\{l\ge1:g(l)\le M^2\},\qquad
              \Delta= F_h(e_1)-g(1) .
 \end{aligned}
$$
这里 $h>0$ 为齐次纵场，$|x|=|x|_\infty$。$h\downarrow0$ 时 $M\to0$，故 $r\to\infty$。下列估计只取充分小的 $h$。

## 结论

有
$$
 \boxed{\begin{aligned}
     &Q\ge c_\eta h M\sup_{1\le l\le r}l^{3-\eta}\sqrt{k(l)}
                      &&(0<\eta<1),\\
     &\Delta\ge c\frac{h M^7 r^4}{Q X_r}.
 \end{aligned}}                                                     \tag{1}
$$
第二式还可与[原混合场估计](../../../ising-to-o-n/work/xy-threshold/field.md#结论)取大，增益因子为 $hM^3 r^3/Q$。第一式的 $\eta$ 在二荷纪录半径上可以去掉，见下文。第二式中的常数在闭温带上一致。若 $\beta_\chi<\beta_c$，固定 $[a,b]\subset(\beta_\chi,\beta_c)$，又有
$$
 \boxed{\qquad
      \int_a^b\frac{M_\beta(h)^6 r_\beta(h)^4}
             {Q_\beta(h) X_{r_\beta(h)}(\beta)}\,d\beta
                   \le C_{a,b}\log(2/h).
 \qquad}                                                          \tag{2}
$$
这些下界控制的是实际二次谐波。作为量级说明，若某个开温区上处处有 $g(l)=l^{-p+o(1)},\ M(h)=h^{1/\delta+o(1)},\ Q(h)=M(h)^{q+o(1)}$，且 $1\le p\le3/2$ 与 $q$ 在区间上固定，$0<\delta<\infty$ 可随温度变，则 $q\le4-2/p$，无需预设二荷轴向幂次。确实 $X_r=r^{3-p+o(1)}$，$r=M^{-2/p+o(1)}$，故 (2) 的被积函数是 $M^{4-2/p-q+o(1)}$。若 $q>4-2/p$，用 $\log(2/h)$ 除过再用 Fatou 即矛盾。对 $p=1$，$Q$ 相对 $M^2$ 因而不能有统一的幂次亏损，仍允许零融合的小量。未据此排除开温区。

## 保留一根鬼点腿

在 $z_o^2\bar z_x$ 上分开两种实谐波，有
$$
     c_h(2o-x)=4S(x)+c_h(2o+x),\qquad
     0\le c_h(2o+x)\le M Q,\qquad h\sum_x S(x)=Q .                 \tag{3}
$$
第一式为三角公式。对 $c_h(2o+x)$，先抽从 $x$ 去场腿的路，同号 $z$ 腿之间不能沿普通边直连。余图 $o$ 处二荷均值及两个半径因子用 Ginibre 不超过 $Q$，见[同号外腿](ward.md#一条通至正场的路径)。末式在 $X_oY_o$ 上共同转角得出。$S(x)\ge0$ 由实配对，且至多 $M\langle Y_oY_x\rangle_h$，可由抽出 $Y$ 路后用余图的 $X_o$ 均值得到。故可传全格，固定场时用[横向开路的吸收](../../../ising-to-o-n/work/large-charge/absorption.md)控制尾部。

这还给 $D_h$ 的时间解释。取有限图，在 $\langle X_i\rangle_h$ 配对中读 $i$ 到一枚场腿的路径并归一，以 $L$ 记含终点的总时间。则
$$
        \mathbb E_i L = \frac2{\langle X_i\rangle_h}
                           \sum_v\langle Y_i X_vY_v\rangle_h .
$$
在 $v$ 的一次时间标记处切开，标记前改成 $Y$ 色，标记后仍取 $X$ 色。两段分别从 $i$ 至 $v$ 和从 $v$ 至场腿，权就是所示三点。切开多一对半边、固定颜色，故增添 $1/2$，两个时间的 Jacobian 为一。反向拼接唯一。具体积分见[切开公式](segment.md#任意余图上的时间矩)。固定场时有上述一致指数尾，故全格平均时间为 $2D_h$。因 $h>0$ 的横向色核在 $h\downarrow0$ 时趋于 $G/2$，单分量磁化率的归一约定与[零场平均时间](duration.md)相符。

给普通图接同一个鬼点 $g_*$，等同于各点齐次场 $h$。$c_h(2o-x)=c(2o-x-g_*)$ 随普通端从外侧向原点一侧反射而不减。具体在[移动单个普通端](../../../ising-to-o-n/work/large-charge/shellcost.md#把固定端的访问换成同窗访问)中把第二根腿取在共同镜面上的鬼点，新增场边也关于反射配对。于是按 (3) 在 $|y|_1\le|x|$ 求和得到
$$
      c_h(2o-x)\le M Q+\frac{C Q}{h(1+|x|)^3}.
$$
用[同号交换三角式 (3)](../../../ising-to-o-n/work/large-charge/collisionlimit.md#两条格点比较)在鬼点作第三枚普通端，可得任意 $a,b$ 的逐点上界
$$
 \boxed{\quad
 H_{ab}(o)\le c_h(2o-a-b)\le
    F_h(a)\left(Q+\frac{C D_h}{(1+|b|)^3}\right)
     +F_h(b)\left(Q+\frac{C D_h}{(1+|a|)^3}\right).
 \quad}                                                           \tag{4}
$$
第一步只用 Ginibre。该式允许 $a=b$，无需二荷正规壳。

## 普通二点降到磁化平方以前

置 $R_h=\lceil(h M)^{-1/3}\rceil$。由[增压长度上的二点比较 (3)](../../../ising-to-o-n/work/xy-threshold/donor.md#在增压长度上必有放大)的证明，$X_{R_h}/R_h^3\le C M^2$，从而 $r\le C R_h$。这里仅用盒内场下界、轴向尺度下降和 $h R_h^3\asymp1/M$，故无需开温区。这些常数可在闭温带一致选取。特别
$$
                        h M r^3\le C .                             \tag{5}
$$

固定 $0<\eta<1$，取不超过 $r$ 的任意二进 $l$，使 $l^{3-\eta}\sqrt{k(l)}$ 在自身以内的二进半径上创纪录。则 $g(l)\ge c M^2$，最后一个尺度可用单步乘积下界。取 $a=l e_1,b=l e_2$。由[有限桥在合格壳的三点下界 (1)](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md#结论)，取其中 $\lambda=3/2-\eta$，有
$$
             H_{ab}(o)\ge c_\eta g(l) \sqrt{k(l)} .
$$
另一方面，$F_h(a)=F_h(b)\le g(l)+M^2\le Cg(l)$，故 (4)、(5) 给出
$$
                    l^3\sqrt{k(l)}\le C_\eta D_h .
$$
每个半径向内取纪录，并用单调性处理非二进半径，即得 (1) 首式。

## 增压的边导数

使用[近邻两端接收同号双荷 (6)](../../../ising-to-o-n/work/xy-threshold/donor.md#近邻两端接收的同号双荷)的记号，将其 $Q_\beta(h)$ 改名为 $V$，避免与本页二荷均值相混。其结论为
$$
  \Delta\ge c\frac{r M^8}{X_r V},\qquad
  0<V\le \frac1{r^3 X_r}\sum_{x,y\in E} G(x-y)c_h(x+y-o-e_1).
$$
所用平行线上的点集 $E$ 含于半径 $C r$ 的盒内，在其上 $G(x),G(x-e_1)\le M^2$。还可要求 $|x|\ge c r$，因为所用直线满足 $|z|_1\le r/2$，在轴向坐标未到 $r/2$ 前有 $G(te_1+z)\ge g(t+|z|_1)> M^2$。这套有限图 Gram 比较、平行线及望远镜不涉及后续温度积分，仍适用于闭温带。

由[有界移荷](../../../ising-to-o-n/work/embedding/energy.md#有界电荷的局部换位)，可把 $e_1$ 一腿移到 $o$，故 (4)、(5) 给
$$
      c_h(x+y-o-e_1)\le C c_h(2o-x-y)
          \le C M^2 (Q+D_h/r^3)\le C M^2 D_h/r^3 .
$$
因 $\sum_{x,y\in E}G(x-y)\le C r^3 X_r$，有 $V\le C M^2 D_h/r^3$。代入便得 (1) 的第二式。

用 $P_s(h)$ 表示各向同性场从零增到 $h$ 的每点增压，$h M_s/2\le P_s\le h M_s$。由[压强预算](../../../ising-to-o-n/work/lee/pressure.md#压强预算)，$\partial_s P_s=3\Delta_s$ 几乎处处，$P_s$ 绝对连续。因此
$$
       \int_a^b \frac{\Delta_s}{h M_s}\,ds
           \le \tfrac13\log(P_b/P_a)\le C\log(2/h).
$$
这由 (1) 给出 (2)。
