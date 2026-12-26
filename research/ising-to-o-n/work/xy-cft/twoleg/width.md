# 任意分离距离下的同号团宽度比较

**原格推导，待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的全格态。只用[非零全格距磁极限 W](../normalization.md)给出的普通二点比较。把[同号单腿的反射](../pole/signal.md#一般阶与单腿反射)同[任意整数背景的大集合](../winding/quorum.md)合用，可把一个确定位置的同号标签换回原宽度上的平均。相对常数不依赖两团的间距与各自直径之比。

## 一根内腿

写 $C(P)=E_\infty z^P$，$Q_t$ 为最大模半径 $t$ 的格盒，$u_t$ 为其均匀概率。在荷和中出现一次概率便独立平均一次相应位置。取 $k\ge1$ 固定，$d,h\ge1$ 为整数，$h\ge C_*d$。设 $X$ 为 $Q_d$ 中任意 $k-1$ 枚正腿，$Y$ 为 $Q_{h/10}(2h e_1)$ 中任意 $k$ 枚负腿的位置和。允许重复。则
$$
       \boxed{\qquad
       C(X+x-Y)\ \le\ C_k\,C(X+u_d-Y)
                    \quad(x\in Q_d).
       \qquad}                                                      \tag{1}
$$
此处 $C_*$ 是充分大的绝对常数。结论还允许将右边的 $u_d$ 换成 $Q_d$ 内任意体积至少 $\alpha d^3$ 的集合上的均匀概率，常数另依赖 $\alpha>0$。

给出反射几何。依次取 $n_1=e_1+e_2,n_2=e_1+e_3,n_3=e_1$。从 $x_0=x$ 出发，每次
$$
        x_i=x_{i-1}+b_i n_i,\qquad
        b_i\in[100^i d,2\cdot100^i d]\cap 2\mathbb Z.
$$
中垂面方程为 $n_i\cdot w=n_i\cdot x_{i-1}+b_i|n_i|^2/2$，是允许的整格面。由于 $|x_{i-1}|_\infty\le d+2d\sum_{j<i}100^j$，全部 $X$ 和 $x_{i-1}$ 在小坐标侧。只要 $C_*$ 足够大，全部 $Y$ 在大坐标侧。按[分散正腿时的折叠](../winding/template.md#冻结其余的正腿)，每次只反射 $x_{i-1}$ 到对侧均使所求矩不减。每一步可另用一列关于该面的对称有限图穷竭。于是
$$
                   C(X+x-Y)\le C(X+w-Y)
$$
对一集合 $A$ 内所有 $w=x_3$ 成立。因三法向线性无关，$A\subset Q_{C_0 d}$、$|A|\ge c_0 d^3$，其中 $C_0,c_0>0$ 为绝对常数。

指定 $y\in Y$，背景 $P=X-Y+y$ 中性且 $C(P)>0$。在 $F=Q_{C_0d}$ 上应用[大集合 (2)、(3)](../winding/quorum.md#结论)，取坏点比例 $\delta$ 足够小，使得
$$
              |A\cap E|\ge|A|/2,\qquad |B\cap E|\ge |B|/2 ,
$$
其中 $B$ 是目标窗，$|B|\ge\alpha d^3$。在全格也可这样用，因为有限集 $F$ 上可先取大自由盒，再取好集 $E$ 不变的子列，背景分母在极限中严格正。对所有 $v\in E$，
$$
 \begin{aligned}
    \frac{C(X+v-Y)}{C(P)}
      &=K^P(v,y)\ \ge\ \frac{c}{|E|}\sum_{w\in E}K^P(w,y)\\
      &\ge \frac{c|A\cap E|}{|E|}\,
                          \frac{C(X+x-Y)}{C(P)} .
 \end{aligned}
$$
这里 $y$ 可在 $F$ 以外任意远。最后只取 $v\in B\cap E$ 求和并除以 $|B|$ 即得 (1)。无需先知道 $x$ 属于好集，也没有把某次选择的 $E$ 固定给其它背景。

## 两团的后果

在 (1) 的几何下可逐根换掉 $X+x$ 的全部正腿，若 $Y$ 也在半径 $D\le h/C_*$ 的窄盒中，再翻转方向换掉全部负腿。特别设
$$
  U_t=\sum_w u_t(w)z_w,\qquad
  N_j(h,t)=\left(E_\infty[U_t^j\,\vartheta_h\bar U_t^j]\right)^{1/2},
$$
其中 $\vartheta_h$ 反射位置的第一坐标到 $2h-w_1$。对任意固定 $b\ge1$，
$$
      N_j(h,t')\asymp_{b,j}N_j(h,t)
         \qquad (t\le t'\le bt,\ h\ge C_*t') .                      \tag{2}
$$
一向只用概率密度比较，反向用 (1) 中的目标窗 $Q_t$。还有不要求宽度可比的一向
$$
                  N_j(h,t)\lesssim_j N_j(h,t')
                  \qquad(1\le t\le t'\le h/C_*).
                                                                    \tag{3}
$$
这次在宽度 $t'$ 用 (1)，目标窗取整个 $Q_{t'}$。估计 (3) 对于两团宽度不同的交叉矩也逐端成立。特别地，任何同号 $j$ 腿只要各自按概率分布在 $Q_t$ 内，即使联合取样且彼此碰撞，其整面反射范数也至多 $C_j N_j(h,t)$。

在 $t\asymp h$ 且 $t\le h/C_*$ 时，$N_j(h,t)\asymp_j a_h^j$，常数可依赖几何。上界为复 Wick。下界可先对 $j$ 枚正腿固定互离的宏观位置，负腿取远侧的宏观分离模板，以[同号团与模板 (2)](../winding/template.md)比较。为说明下界的大小，也可直接用以下归纳。任意 $2j$ 枚互离宏观点、正负各半，删去一正一负 $x,y$ 留下 $P$。由归纳，$C(P)\asymp g_h^{j-1}$，故 $K^P(y,x)\lesssim g_h$，分子用复 Wick。由[乘积下界](../../infrared/charged.md#证明) $K^P(x,y)K^P(y,x)\ge G(x,y)^2\gtrsim g_h^2$，得到 $C(P+x-y)\gtrsim g_h^j$。两团各自有固定比例的取样互离，取平均即得下界。逐级用 (2) 后可知某个 $B_j<\infty$ 使
$$
              (t/h)^{B_j}\lesssim_j
             \frac{N_j(h,t)}{a_h^j}\lesssim_j1\qquad(1\le t\le h/C_*).
                                                                    \tag{4}
$$
上界也可直接用 Wick。

(1) 的证明要求在全格先反射。它没有把外侧任意删弱的图当作反射正图。应用于两枚任意弱腿时，须先用[分离预测](shell.md)留下全格镜面范数，再处理同一小盒的两枚指定标签。
