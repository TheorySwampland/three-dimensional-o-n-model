# 条件角曲率的双侧集中和温度导数

研究推导，待复核。沿用[任意场腿相位](phasefield.md)，先取零场有限铁磁球面图及非负实场 $u_iX_i$，$N\ge2$。对给定实表 $a$，令
$$
     Q=\tfrac12\sum_{i,j} W_{ij}(a_i-a_j)^2,\qquad
     R=\tfrac12\sum_{i,j} W_{ij}(a_i-a_j)^4,\qquad
     C_4=\left.\frac{d^4}{dt^4}\log Z(-\mathrm i t a)\right|_{t=0}.
$$
条件在平面外自旋表 $z$ 上，$Q_z,C_{4,z}$ 分别是相应圆周图的二阶、四阶角流累积量。$z$ 始终按带给定实场的原模型抽样。若无额外平面外实场，给定平面半径表即可作同样的计算。

## 给定平面外坐标后

有
$$
   \boxed{\quad 0\le 3\operatorname{Var} Q_z
                   \le C_4=\mathbb E C_{4,z}
                            +3\operatorname{Var} Q_z\le R .
          \quad}                                                      \tag{1}
$$
并且 $Q=\mathbb E Q_z$。对任意实 $t$，
$$
 \boxed{\begin{aligned}
    \log\mathbb E e^{\,t^2(Q_z-Q)/2}
      &\le\tfrac12\sum_{i,j}W_{ij}
               [\cosh(t d_{ij})-1-(t d_{ij})^2/2],\\
    \log\mathbb E e^{-t^2(Q_z-Q)/2}
      &\le\tfrac12\sum_{i,j}W_{ij}
               [\cos(t d_{ij})-1+(t d_{ij})^2/2]
             \le t^4 R/24,\qquad d_{ij}=a_i-a_j .
 \end{aligned}}                                                       \tag{2}
$$
特别对 $R>0,\ v>0$ 有 $\Pr(Q_z\le Q-v)\le e^{-3v^2/(2R)}$。若 $a$ 只取零一两值，则 $R=Q$，上尾也有
$\Pr(Q_z\ge Q+v)\le\exp[-c\min(v^2/Q,v)]$。

证明在条件图上应用[整数流的二次夹逼](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)，再对无条件配分比用[虚角上界与实角下界 (1)](phasefield.md#结论)，即得 (2)。条件一次、三次项为零，二阶平均及四阶方差公式由展开得到。条件第四累积量非负，同向虚角上界比较第四次系数即得 (1)。下尾优化 $t^2$，上尾将 $t^2$ 限制在零一间。

## 普通键变温

把各普通边强度写成 $\beta J_e$，固定 $u$ 与 $a$。记
$$
 \begin{aligned}
  E&=\sum_{e=ij} J_e s_i\cdot s_j,\qquad
  B_e=\langle X_i X_j+Y_iY_j\rangle ,\\
  D_a&=\sum_{e=ij} J_e B_e (a_i-a_j)^2,\qquad
  U=\operatorname{Var}E .
 \end{aligned}
$$
以下为每点一个场腿的情形，未加场顶点的 $a_i$ 可任取。每个 $B_e\ge0$，由条件角图展开。对原图的实际温度导数有
$$
 \boxed{\begin{aligned}
  |\partial_\beta Q|^2
      &\le C_4\left[U+\beta^{-1}\sum_e J_e B_e\right],\\
    \partial_\beta Q
      &\ge \frac{Q^2}{\beta^2 D_a}
                         -\sqrt{C_4 U/3}.
 \end{aligned}}                                                       \tag{3}
$$
若分母 $D_a$ 为零则 $Q=0$，第一项按零读。$N=2$ 时最后一个误差可删去。一般分量的负项只用真实普通键的能量方差，正向可见一份同场曲率的平方。两式均可用 $R$ 代替 $C_4$。

确实，固定 $z$ 后平面半径为 $r_i=\sqrt{1-|z_i|^2}$，条件角图有场 $u_i r_i$，边强 $\beta J_e r_i r_j$。由共同转动，把场腿相位移到内部键的 $a_i-a_j$ 上，场边不动。令 $N_e$ 为条件角图中普通边 $e$ 的有向副本总数，$B_{e,z}$ 为其给定 $z$ 时的平面点积平均。由[逐边导数 (4)–(6)](../../../ising-to-o-n/work/continuity/cumulant.md#增边导数)，
$$
 \begin{aligned}
  0\le\frac{Q_z^2}{\beta\sum_{e=ij} J_e B_{e,z}(a_i-a_j)^2}
                   &\le \beta\partial_\beta Q_z,\\
   |\beta\partial_\beta Q_z|^2
                   &\le C_{4,z}\operatorname{Var}_z\sum_e N_e .
 \end{aligned}
$$
在第一行只对普通边作 Cauchy，因为角位移已经在这些边上。条件求导时视 $z$ 不动，归一化配分中的平面外作用消去。又
$$
    \operatorname{Var}_z\sum_e N_e
        =\beta^2 \operatorname{Var}(E\mid z)+\beta\sum_e J_e B_{e,z}
$$
由两次对数导数得到。实际导数为
$$
         \partial_\beta Q=\mathbb E\,\partial_\beta Q_z
                       +\operatorname{Cov}(Q_z,\mathbb E[E\mid z]).
$$
对条件第一行平均并用 Cauchy，分子给 $Q^2$。对协方差用 (1) 即得 (3) 次行。求模平方时，分别用 $\mathbb E C_{4,z}$ 与 $3\operatorname{Var} Q_z$ 作为两项的 Cauchy 权重，和是 $C_4$。余下方差按全方差合并，得 (3) 首行。

## 三维最近邻的刚度

取单位边权、齐次场 $hX$，令 $p(\beta,h)$ 为未扣零场的体压强，
$$
  \rho(h)=\tfrac{h^2}2\sum_x x_1^2 T_h(x),\qquad
   R(h)=\tfrac{h^2}2\sum_x x_1^4 T_h(x),\qquad
   B=\langle X_0 X_{e_1}+Y_0 Y_{e_1}\rangle_h .
$$
在每个正场，
$$
   \boxed{\begin{aligned}
       |\partial_\beta \rho(h)|^2
                         &\le R(h)\,[p_{\beta\beta}(\beta,h)+3 B/\beta],\\
       \partial_\beta\rho(h)
                         &\ge \frac{\rho(h)^2}{\beta^2 B}
                             -\sqrt{R(h)p_{\beta\beta}(\beta,h)/3}.
   \end{aligned}}                                                     \tag{4}
$$

在偶周期格上取 $a_i$ 为第一坐标到周期原点的最短距离。每条第一方向正键的差为 $\pm1$，其余为零，因此 $D_a/V=B$。对任一固定位移 $x$，场表差的二次和四次方对起点平均分别趋于 $x_1^2,x_1^4$，且分别由此上界控制。将 (3) 除去相应体积幂次，先在固定正场送体极限即可，使用[正场一致尾界](../../../ising-to-o-n/work/ising-ii/positive.md#加权旋转)。说明导数方面，$\partial_\beta T_h$ 为加一枚最近邻能量腿的三点连接量之和，$p_{\beta\beta}$ 用能量两点。固定正场时有界局部读数的连接量对点组直径指数可和，见[紧支源的极限](surface.md#紧支源和齐次参考)所用的共同观测集估计。直径至少控制 $|x|$ 及能量腿到原点的距离，故所需多项式加权和也可传递。

(4) 还未给出 $\partial_\beta\log\rho(h)$ 负部的可积控制。特别 $h\downarrow0$ 时四次矩可以增长，不能据此直接排除有序集的有限右端。
