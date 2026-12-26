# 在更小的图上读取远墙根闭迹留下的缺口

**研究推导，待复核。** 沿用[自由半空间的差](../drift/tube.md)的三维最近邻自由 XY、$\beta_\chi$，假设 $Y_R=R^{o(1)}$。固定任意大 $M$，只取 $1\le r=|x-y|\le t\le R^M$。仍以 $\preceq$ 表示允许 $R^{o(1)}$ 损失。取坐标顺序和符号使 $y-x=(r,w',l)$，$r\ge w'\ge l\ge0$，写 $w=\max(1,w')$。$Q_{xy}$ 是同图指定配对的两条 $x\to y$ 桥，质量 $K(x-y)/2$。记
$$
         F(t)=Q_{xy}\{\text{至少一条路离开 }x+Q_t\}.
$$
以下首先得到
$$
         \boxed{\qquad
                   F(t)\preceq t^{-1} r^{-3/2} w^{-1/2}.
                \qquad}                                             \tag{1}
$$
与[需要的触面估计 (6)](../drift/tube.md#对接触步号的充分条件)相比，(1) 仍有 $(t/r)^{1/2}$。后文将这半幂归到更小图的占据上界或一项自由二荷差。

## 截断远墙且先缩图

取法向 $e_2,e_3,e_1-e_3$ 及其反向，作与 $x$ 的法向高度差为 $\lfloor t/4\rfloor$ 的格点面，仅保留它在 $x+Q_t$ 内的部分，记为 $S$。对 $t\ge64r$，六个这样的 $S$ 之触及质量可上盖 $F(t)$。在全图上以势 $v=\lambda \mathbf1_S$ 运行[实际时间根闭迹删除](../../non-gaussianity/interior/damping.md)至时刻一，平方半径末态为 $q$。

对 $q$ 写
$$
       K^q(x,y)=q_x q_y
          \langle z_x^2\bar z_y^2\rangle_{J_{ij}\sqrt{q_i q_j}} .
$$
用该文 (1) 先取 $Q_{xy}$，再取任一点 $z$ 的根闭迹，得
$$
  2 Q_{xy}(\text{两路均避开 }S)=\lim_{\lambda\to\infty}\mathbb E K^q(x,y),
 \qquad
 \lim_{\lambda\to\infty}(1-\mathbb E q_z)
              =\mu_{zz}\{\text{触及 }S\}.                          \tag{2}
$$
每次到达的实际时间几乎必为正。先在有限图作这些计算。固定诱导图 $D$ 含 $x,y$，$N_z$ 是两路在 $z$ 的总出现数，计首尾。由 Ginibre 和[指定步列的权 (3)](../../large-charge/twotrail.md#一条和两条开迹的权)，
$$
           K^q(x,y)\ge K^{q\mathbf1_D}(x,y)
                     \ge 2\int\prod_{z\in D}q_z^{N_z}\,dQ^D_{xy}.
$$
确实逐条步与外腿合起来给出图中的幂积，保留全部步列时的真空比只增不减。对固定相对余量 $a$，各边附乘 $\sqrt{a_i a_j}\le1$ 所得的配分比，关于原边强偏导的符号正由 Ginibre 给出。于是
$$
  2Q_{xy}(\text{触及 }S)
    \le K(x-y)-K^D(x,y)
        +2 \sum_{z\in D} \mu_{zz}\{\text{触及 }S\}
                \int N_z\,dQ^D_{xy}.                              \tag{3}
$$

先固定有限 $D$，取其外全格穷竭，用[路径的紧性](../drift/image.md#不损失的方向)和[多条同图桥的极限](../drift/triangle.md#两处时间切口)。以下 $D=D_s$ 取与 $S$ 平行的板，法向 $n$，定义为 $|n\cdot(z-x)|\le 4s$，其中 $16r\le s\le t/128$。对 $z\in D_s$，$\operatorname{dist}(z,S)\gtrsim t+|z-x|$，此处用到 $S$ 已截断。对以 $z$ 为心的内盒作六面并界及[二阶球谐 (4)](../../continuity/real-wick.md#反射图和二阶球谐)，得任给 $\epsilon>0$，
$$
       \mu_{zz}\{\text{触及 }S\}
                   \lesssim_\epsilon (t+|z-x|)^{-3/2+\epsilon}.
                                                                    \tag{4}
$$

可将 (3) 中 $D$ 放大到 $D_s$。单臂边缘受单桥控制，故由[到达数的一阶矩 (6)](../../large-charge/twotrail.md#单点次数与访问概率)及两腿 Wick，
$$
   \int N_z\, dQ^D_{xy}
          \lesssim G(x-z)G(y-z)
          \lesssim (1+|z-x|)^{-2}, \qquad |z-x|\ge2r.
$$
乘 (4) 后尾和可控，$|z-x|\ge R^{M'}$ 的代价为 $O_\epsilon(R^{-M'(1/2-\epsilon)})$，$M'$ 可任意大。固定 $z$ 的矩收敛可用[管道矩 (1)](../drift/tube.md#长矩形和细管道的占据)的二次情形。

## 有限深递推

$u\le s$ 时有
$$
    Q^{D_s}_{xy}(\text{离开 }x+Q_u)\le F(u).                         \tag{5}
$$
因为所有留在 $x+Q_u$ 的步列在小图上只增重，而两路总质量只减小。固定任意大 $A$。在下列 $\preceq$ 式中，事件 $B$ 上的占据次数一阶矩可按其无条件 $p$ 阶矩的 $p$ 次根乘以 $Q^{D_s}_{xy}(B)+R^{-A}$ 支付。确实由 Hölder 只需再乘 $R^{A/p}$，先按要求的任意小幂次取 $p$ 充分大即可。

在二进壳 $E_u=\{u\le |z-x|<2u\}$ 上，$r\le u\le s$ 时用边长 $O(u)$ 的三维盒，$u>s$ 时按板厚分成 $O(s)$ 张平面、每张用边长 $O(u)$ 的二维盒。取 $N_E=\sum_{z\in E}N_z$。于是由管道矩、(5) 及 Minkowski，
$$
  \int N_{E_u}\,dQ^{D_s}_{xy}
       \ \preceq\
   \begin{cases}
      u^{3/2}(F(u/2)+R^{-A}), & r\le u\le s,\\
      s u^{1/2}(F(s/2)+R^{-A}),& u>s .
   \end{cases}                                                      \tag{6}
$$
在 $|z-x|<2r$ 内改用 $r^{3/2}(K(x-y)+R^{-A})$。

合并 (3)、(4)、(6) 及[板上二荷差 (3)](../drift/tube.md#墙与两条切线)，先选足够大 $A,M'$，得
$$
 F(t)\preceq \frac{s^{-3/2}}{r\sqrt w}
            +t^{-3/2}r^{-3/2}
            +\sum_{2r\le u\le s}(u/t)^{3/2}F(u/2)
            +(s/t)F(s/2).                                          \tag{7}
$$
和仅过二进尺度。最后一项用到 $\sum_{u>s}s\sqrt u(t+u)^{-3/2}\lesssim s/t$。

任取 $\delta>0$，试 $s=\lfloor tR^{-\delta}\rfloor$，$t<64r R^\delta$ 时直接用 $F(t)\le K(x-y)/2\preceq r^{-3}$。乘 (7) 以 $t r^{3/2}\sqrt w$，前两项及直接界至多 $O(R^{3\delta/2+o(1)})$，递推中的每个小尺度量也作相同归一化，其系数至多 $R^{o(1)}$。每次尺度至少缩小 $R^\delta$ 倍，故最多 $1+M/\delta$ 层，固定 $\delta$ 时叶数仍为 $R^{o(1)}$。末了令 $\delta\downarrow0$ 得 (1)。

## 半幂所需

只要有任意诱导柱 $D_s$，含 $x+Q_s$ 且在上述薄板内，长轴任意、横宽 $O(s)$，并且
$$
       K(x-y)-K^{D_s}(x,y)\preceq s^{-3/2}/(r\sqrt w),
                                                                    \tag{8}
$$
则 (7) 中最后一项改为 $(s/t)^{3/2}F(s/2)$。确实 (6) 第二行中的 $s u^{1/2}$ 直接以三维管道矩换为 $s^{3/2}$。同样只须 (6) 第二行的这项改进在原薄板上成立。两种情形下乘 (7) 以 $t^{3/2}r\sqrt w$ 即得[真触面量级](../drift/tube.md#对接触步号的充分条件)。此处只求六个截断面的和，故直接得到离开大盒的界，足供后面的二访求和。若柱是 $x$ 为心、半径 $Cs$ 的立方盒，可对六个面一次取并，(8) 中能取 $\sqrt r$ 代替 $\sqrt w$ 时即得[三段成圈 (6)](../drift/triangle.md#足以控制任意两个交点间步数的一项)。
