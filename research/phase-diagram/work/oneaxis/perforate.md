# 只在远处加场及允许删除的位置

**研究推导，待复核。** 在[齐次场反向斜率](reverse.md)中可把实场支撑固定在中心子盒，再从其中删掉任意一部分。删除预算由终点场下的真实逐点磁化给出。特别可以让整个有场区域随盒长逃向无穷。该结论允许先取普通自由盒的局部极限，随后才在这一份零场态上加有限支撑的场。

## 图与场

三维最近邻铁磁，$N\ge3$，$m_*(\beta)=0$。记 $Q_R=[-R,R]^3$。对每个充分大的 $L$，取以下一种零场律 $\mu$。

* 一张有限零场球面铁磁图，在 $Q_L$ 内及触及该盒的边上为普通格边，盒外任意。允许整图就是 $Q_L$，此时最外层可取自由边界。
* 上述有限图沿内盒增大时的一份局部弱极限，此时 $\mu$ 可以与 $L$ 无关。

固定空轴 $X$ 和垂直于它的一根轴 $Y$。设存在固定点 $x$、固定有限支撑的 $b_i\perp X$ 和 $\varepsilon>0$ 使
$$
             |\mu_b(X_x^2)-\pi_b(X_x^2)|\ge 4\varepsilon,             \tag{1}
$$
下标 $b$ 表乘有限权 $\exp\sum_i b_i\cdot s_i$ 再归一，$\pi$ 是唯一平移不变零场态。由[对角识别](../response/diagonal.md)，任意上述极限若异于 $\pi$，对每个预选 $X$ 都可选取这种固定数据，也可在收敛到它的有限图上使用同一组数据，适当减小 $\varepsilon$ 即可。

给定确定表 $0\le a_i\le1$，在 $Q_L$ 外取零。写 $m_i^a(h)$、$T^a_{ij}(h)$、$P^a_{ij}(h)$ 为在 $\mu$ 上乘
$\exp(h\sum_i a_iY_i)$ 再归一后的 $Y_i$ 均值、$X_iX_j$ 均值及 $Y_i,Y_j$ 的协方差。全表 $\mathbf1_{Q_L}$ 以 $f$ 表示。取
$$
    h_*=A(\log L/L)^{3/2},\qquad
                 H(a)=h_*\sum_{i\in Q_L}(1-a_i)m_i^f(h_*),
$$
$A$ 为充分大的固定常数。

## 删除预算

有只依赖固定数据的小常数 $\varepsilon_0>0$，使每张满足 $H(a)\le\varepsilon_0$ 的表都满足
$$
 \boxed{\qquad
      \int_0^{h_*}m_i^a(h)\frac{dh}{h}\ge c_i>0,\qquad
      m_i^a(h_*)\le C_\theta h_*^\theta
                        \quad(0<\theta<7/135)
         \qquad}                                                    \tag{2}
$$
对每个固定 $i$ 都成立。表可随图和 $L$ 选择。若修改只在 $Q_{\lfloor L/2\rfloor}$ 内，则以下条件已足够，
$$
           \sum_i(f_i-a_i)\le \frac{c}{h_* M(h_*)},                 \tag{3}
$$
其中 $M(h)$ 是平移不变参考态的正场磁化。特别可任意删去 $L^p$ 个内部点，$p<71/45$，包括整块 $Q_{\lfloor L^\zeta\rfloor}$，$\zeta<71/135$。若允许修改直达外层，则 $\sum_i(f_i-a_i)\le\varepsilon_0/h_*$ 仍然足够。这里不要求改动的位置独立、均匀或远离 $x$。

记 $Z_a$ 为相对 $\mu$ 的正场归一化因子。由凸性及零场铁磁正展开，
$$
  0\le\log\frac{Z_f(h_*)}{Z_a(h_*)}\le H(a),\qquad
  m_i^a(h_*)\le e^{H(a)}m_i^f(h_*),\qquad
  T^a_{ij}(h_*)\le e^{H(a)}T^f_{ij}(h_*).                           \tag{4}
$$
后两式的理由是**未归一**分子各自在每个非负场变量上不减。对所有场权作指数展开，给定每个实坐标的绝对值，所有符号分别为零场铁磁 Ising，故每个坐标单项式均值非负。有限支撑的极限同样成立。这里没有使用归一化后磁化随场单调。由[子盒内部的正场隔离 (2)](distant.md#固定一段内部)，$Q_{\lfloor L/2\rfloor}$ 上
$m_i^f(h_*)\le M(h_*)+O(L^{-5})$。该估计容许外界另有任意非负 $Y$ 场，只要截面邻场有统一界，故也允许外部无场。由单点横向方差下界和 Ward 恒等式有 $M(h_*)\gtrsim h_*$。于是 (4) 给出 (3) 的充分性和 (2) 的第二条。

另由 $P_{ij}$ 被 $T_{ij}$ 逐项绝对值支配及 Ward，
$$
          |h\,\partial_h m_i^a(h)|\le m_i^a(h) .
$$
可先在有限图证明，场支有限时传极限。取 $a=f$ 后，$m_i^f$ 在 $[h_*/2,h_*]$ 至多为终点值的两倍。对 $0<t<h_*$ 一般也有 $t m_i^f(t)\le h_*m_i^f(h_*)$，于是整段内
$\log[Z_f(t)/Z_a(t)]\le H(a)$，(4) 的两个核比较同样保持。

终点两种场对应的全图相对熵满足
$$
    D(\mu_{h_*a}\Vert \mu_{h_*f})
           =\log[Z_f(h_*)/Z_a(h_*)]
                    -h_*\sum_i(1-a_i)m_i^a(h_*)\le H(a).
$$
故再乘固定的 $b$ 权后，任一有界读数的均值差至多
$C_b\sqrt{H(a)}$，由 Pinsker 不等式和权的有界正上下界即可。对全表终点用[强壁比较 (6)](reverse.md#一段正场已足以隔离外壁)，有
$\mu_{h_*f,b}(X_x^2)=\pi_b(X_x^2)+o(1)$。此处正场只须在 $Q_L$ 内施加。事实上沿用该节的两张图，壁上各点外接作用仍有统一上界，壁比较和平方根误差不涉及盒外的点数，见[局部版本](distant.md#固定一段内部)。先对有限图使用，再固定 $L$ 取局部极限。

因此 $\varepsilon_0$ 充分小时，沿 $h a$ 从零到终点的 $X_x^2$ 均值在 $b$ 重权后仍有至少 $2\varepsilon$ 的改变量。由[平方根场比较](../sign/julia.md)，
$$
  \left|\frac{d}{dh}\sqrt{\mu_{ha,b}(X_x^2)}\right|
     \le \sum_j a_j\mu_{ha,b}(X_x X_j)
     \le e^{2\sum|b_j|}\,\frac{m_x^a(h)}{h}.
$$
末步先固定与 $X$ 正交的所有坐标，使用空轴符号二点非负，再用全图同时转动的 Ward 公式。取极限时可按有限图先作场差比较。由 (1) 得 (2) 在 $x$ 的积分下界。相邻点横向二点的固定倍比较保持，故对全部固定 $i$ 成立。

## 每一份保留表上的反向斜率

取下表中任意严格小于上端点的 $\gamma>0$，以及 $0<\theta<7/135$，
$$
     \begin{array}{c|cc}
          &N\ge3&N\ge4\\ \hline
       \gamma\text{ 的上端点}& 7/90& 7/71
     \end{array}
$$
置 $h_b=c_\gamma L^{-3+\gamma}\log^{-\gamma}(2L)$。若
$\delta(3/2-\gamma)<3\theta/2$ 且 $\delta>0$，则对每个固定 $i$，
$$
       \boxed{\quad
        \int_{h_b}^{h_*}\mathbf1_{\{
            h\sum_{j\in Q_L} a_j P^a_{ij}(h)
                         \le-\delta m_i^a(h)\}}\,\frac{dh}{h}
                         \ge c_\delta\log L .
                \quad}                                             \tag{5}
$$
若整图就是 $Q_L$，或图在 $Q_{4L+1}$ 内包含普通格点及相应边，两列的范围都可用。中间若容许外部在紧贴 $Q_L$ 处任意变化，则使用第一列。

只需说明下端点。$\sum_i a_i m_i^a(h)$ 随 $h$ 不减，且在 $h=h_b$ 至多为 $2\sum_{i\in Q_L}m_i^f(2h_b)$，由凸性以 $\log Z_a(2h_b)-\log Z_a(h_b)$ 作上界，再用 $Z_a\le Z_f$ 即得。对后者施用[子盒总量 (1)](distant.md#子盒磁化上界)。在 $N\ge4$ 时还可用[整柱及内块的实场估计](shell.md#真实内块)得到第二列。对嵌在更大普通图内的全表，在该文 (1) 比较零场下的局部增压，场只需支于 $Q_L$，使用棋盘压强及凸性，取强度 $(\log(2L)/L)^{2/(1+\alpha)}$ 的割线，$\gamma<2\alpha/(1+\alpha)$、$\alpha<7/135$。于是 $0<h\le h_b$ 时有
$h\sum_i a_i m_i^a(h)\le1/2$。按[有限图恒等式 (3)](reverse.md#齐次场的有限图恒等式)，
$$
                h\,\partial_h m_i^a
            \ge m_i^a\Big(1-h\sum_j a_jm_j^a\Big)\ge m_i^a/2 .
$$
从而 (2) 给某个 $h_p\in[h_b,h_*]$ 满足
$m_i^a(h_p)\ge c_i'/\log L$。再按[反向斜率的时长](reverse.md#反向斜率的时长)积分即得 (5)。

尤其对任一异常的普通自由盒局部极限 $\eta$，取 $\mu=\eta$，可在每个充分大的 $L$ 上只给
$Q_L\setminus Q_{\lfloor L^\zeta\rfloor}$ 加场，$0<\zeta<71/135$。此时 (2)、(5) 都是在同一份态上比较有限支撑的实重权。这里用到零场铁磁有限图的可逼近性，并未把任意 Gibbs 态当成这种极限。
