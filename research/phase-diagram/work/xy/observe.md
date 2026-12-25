# 稀疏位置上读取一个振幅后，所有条件磁二点的同时控制

研究推导，待复核。下文只读一个轴的平方加上独立高斯噪声。给定记录后单点势处处可以异号。先把一次旋转分部积分用在关于记录坐标递增的测试上，再用一个递减截断控制分部后的一色，另一色用负关联控制异常事件。所得结论不假定带任意正负单点二次项的图满足四点上界。

## 有限图上的结论

在任意有限零场铁磁 XY 图中，写 $X_i=\cos\theta_i,Y_i=\sin\theta_i$，$G_{ab}=\langle X_a X_b+Y_a Y_b\rangle$。任选有限点集 $V$，可以远小于全图。对 $i\in V$ 取 $0\le e_i\le 1$，只给出下列记录
$$
       W_i=e_i U_i+Z_i,\qquad U_i=X_i^2-Y_i^2 ,
$$
其中 $Z_i$ 是独立于自旋的独立标准实高斯。令
$$
    L_{ab}=\mathbb E[X_a X_b\mid W],\qquad
    M_{ab}=\mathbb E[Y_a Y_b\mid W]\qquad(a,b\in V).
$$
两者都非负。给定 $C_0,A\ge1$ 和 $R\ge3$，取任意对称表 $H$，满足
$$
      |V|\le R^A,\qquad R^{-A}\le H_{ab}\le C_0,\qquad
                         G_{ab}\le H_{ab}.
$$
设
$$
       \sigma_{ab}^2=\sum_{i\in V}e_i^2 H_{ai}^2 H_{bi}^2,\qquad
       s=\max_{a,b\in V}\sigma_{ab}/H_{ab}.
$$
对每个 $m\ge1$，有仅依赖 $m,A,C_0$ 的 $c>0,C<\infty$，使
$$
 \boxed{\quad
     s\log R\le c
       \quad\Longrightarrow\quad
   \Pr\big\{\exists\,a,b\in V:\ \max(L_{ab},M_{ab})> C H_{ab}\big\}
                       \le R^{-m}.
       \quad}                                                        \tag{1}
$$
在相同条件下，常数可以再调整为使每一对分别满足
$$
 \boxed{\quad
       \Pr\left\{|L_{ab}-G_{ab}/2|+|M_{ab}-G_{ab}/2|
                       > C \sigma_{ab}\sqrt{\log R}+R^{-m}\right\}
               \le R^{-m}.
       \quad}                                                        \tag{2}
$$
这里不需要知道实际有多少边离开 $V$。所有常数不变地适用于有限图自由极限中的有限组记录。

## 旋转与次序

写 $t_i=X_i^2$。给定所有 $t$ 后两组符号是独立的铁磁 Ising，边强分别是 $J_{ij}\sqrt{t_i t_j}$ 和 $J_{ij}\sqrt{(1-t_i)(1-t_j)}$。因此
$$
    B_{ij}(t)=\mathbb E[X_iX_j\mid t],\qquad
    D_{ij}(t)=\mathbb E[Y_iY_j\mid t]
$$
分别是非负递增及非负递减函数。振幅有 FKG 格条件，见[单轴上的比较](line.md#序与单点边缘)，给定全部 $W$ 后只乘上逐点正因子，仍有格条件。因此 $L_{ab}$ 是 $W$ 的逐坐标递增函数，$M_{ab}$ 逐坐标递减。用对记录的协方差微分式还得
$$
                  |\partial_i L_{ab}|+|\partial_i M_{ab}|
                                                \le 4 e_i .
$$
原记录律正关联，因为它是正关联的 $t$ 和独立噪声的递增像。取 $W$ 变为 $-W$ 即交换两色。

对任意有界 Lipschitz 函数 $F$，同时转动所有角，对 $(X_aY_b+Y_a X_b)F(W)$ 求导。得到
$$
     \mathbb E[(L_{ab}-M_{ab})F]
                 =2\sum_{i\in V}e_i\mathbb E[T_{ab,i}\partial_i F],
 \qquad T_{ab,i}=\mathbb E[(X_aY_b+Y_a X_b)X_iY_i\mid W] .
                                                                    \tag{3}
$$
因密度光滑，可先对 $F$ 平滑再送极限。由给定 $t$ 后的符号独立和给定 $W$ 后的 FKG，
$$
       0\le T_{ab,i}\le L_{ai}M_{bi}+M_{ai}L_{bi}.                  \tag{4}
$$
确实第一项在给定 $t$ 后为 $B_{ai}D_{bi}$，两因子随 $t$ 的序相反。即使 $i$ 是外腿之一或 $a=b$ 也如此。以下还要用，若 $0\le F\le1$、$\mathbb E F\le p$，对任意确定的向量 $w$，
$$
       \mathbb E[w\cdot\nabla F(W)]
           =\mathbb E[F(W)w\cdot Z]
           \le C\|w\|_2 p\sqrt{\log(2/p)} .                         \tag{5}
$$
只对独立高斯分部，最后按一维高斯尾截断。允许把 $p$ 取到一。

## 极大化一个高阶尾概率

记 $l_{ab}=L_{ab}/H_{ab},\,n_{ab}=M_{ab}/H_{ab}$ 和 $K_1=\max l_{ab},\,K_2=\max n_{ab}$。只需对充分大的 $R$ 证明 (1)。取 $B\ge m+10A+10$，$\rho=R^{-B}$，并把全部 $e_i$ 同乘 $u\in[0,1]$。以下估计对这种缩放一致，$\sigma,s$ 仍取缩放前的值。固定大常数 $K$，假设在某个 $u$ 有
$$
                         \Pr(K_1>K)=\Pr(K_2>K)=\rho .              \tag{6}
$$
取 $q=\lceil C_{A,B}\log R\rceil$，常数取充分大。选一对 $a,b$ 及一个 $\lambda>0$，令 $p=\Pr(l_{ab}>\lambda)$，使 $\lambda^q p$ 不小于所有点对和所有正阈值的相应量的上确界的一半。由 (6)，
$$
          \lambda^q p\ge K^q\rho/(2|V|^2),\qquad
             \lambda\ge K/2 .
$$
由于 $\lambda\le R^A$，有 $\log(2/p)\le C_{A,B}(\log R)^2$。由极大化，
$$
   \Pr\{l_{ab}>(1-1/q)\lambda\}\le 8p,\qquad
       \Pr\{K_1>2\lambda\}\le 2^{1-q}|V|^2p\le p/4.                 \tag{7}
$$

取 $f$ 在 $(1-1/q)\lambda$ 以下为零，在 $\lambda$ 以上为一，中间线性。取 $g$ 在 $2\lambda$ 以下为一，在 $3\lambda$ 以上为零，中间线性。置
$$
                        F=f(l_{ab})g(K_1).
$$
这里的 $F$ 本身不要求递增。因为 $g(K_1)$ 递减，逐坐标有
$\partial_i F\le g(K_1)\partial_i f(l_{ab})$。由 (7) 及正关联（$n_{ab}$ 递减，$f(l_{ab})$ 递增），
$$
       \mathbb E[(l_{ab}-n_{ab})F]
                    \ge 3\lambda p/4-4p\ge \lambda p/2               \tag{8}
$$
只需固定 $K\ge 40$。

用 (3) 除以 $H_{ab}$。在 $K_2\le K$、$g(K_1)>0$ 上，(4) 给
$$
           e_i T_{ab,i}/H_{ab}\le 6\lambda K w_i,
       \qquad w_i=e_i H_{ai}H_{bi}/H_{ab}.
$$
舍去 $\partial_i g$ 项后，留下的导数均非负，故可用此确定性表替换，再将 $g$ 和事件限制一并放开。在异常部分 $K_2>K$ 上，只有 $l_{ab}>(1-1/q)\lambda$ 时还能有正贡献。两事件次序相反，因此交的概率至多 $8p\rho$。这一部分直接用 $T_{ab,i}\le2$、$H_{ab}^{-1}\le R^A$ 和 $|\partial_i f(l_{ab})|\le 4q R^A/\lambda$。合并后用 (5)，得
$$
      \lambda p/2
           \le 12\lambda K\,\mathbb E[w\cdot\nabla f(l_{ab})]
                             + C q R^{3A}p\rho
           \le C_{A,B}\lambda K s p\log R+C q R^{3A}p\rho .
$$
这与所选小常数矛盾。由此 (6) 不可能成立。这里 $\rho$ 即使比 $p$ 大很多也不妨碍吸收。

最后，$u=0$ 时全部比值至多 $1/2$。固定 $u$，每个 $l_{ab}$ 是记录的实解析函数，来自紧角空间中正权的积分比。若恒为常数，该常数至多 $1/2$。否则在 $K$ 处无原子，因为记录律有密度。故 $\Pr(K_1>K)$ 关于 $u$ 连续，不能超过 $\rho$。这给出 (1) 及其任意指定大的幂次。

## 剩下的一个小量

在 (1) 中先用 $B$ 远大于 $m+A$。固定一对，令 $D=L_{ab}-M_{ab}$，它递增。对 $z>0$，在 (3) 取 $F=f(D)$，其中 $f$ 在 $z$ 以下为零，在 $2z$ 以上为一，中间线性。则
$$
     z\,\Pr(D>2z)
         \le C\sigma_{ab} p_z\sqrt{\log(2/p_z)}
                                  + C R^{A-B}/z,\qquad
                    p_z=\Pr(D>z).                                  \tag{9}
$$
事实上这次在两色均正常时直接用 (4)、(5)，异常部分用 $\|\partial_i F\|_\infty\le 4/z$。为得到同一阈值的尾界，在 $z_0=C_1\sigma_{ab}\sqrt{\log R}+R^{-m-4}$ 和 $2z_0$ 间均分 $k=\lceil C_2(m+1)\log R\rceil$ 段。对每一小段的左右端 $a',b'$ 用同样的阈值函数替换，得到
$$
       z_0 p_{b'}\le C\sigma_{ab}p_{a'}\sqrt{\log(2/p_{a'})}
                                     + C k R^{A-B}/z_0 .
$$
当 $p_{a'}\ge R^{-m-5}$ 时，选 $C_1,B$ 充分大，右端至多 $z_0 p_{a'}/2$。故 $p_{2z_0}\le R^{-m-5}$。另一侧同理。

令 $d$ 为 $L_{ab}$ 的一个中位数，因交换对称也为 $M_{ab}$ 的中位数。$\{L_{ab}>d+2z_0\}$ 与 $\{M_{ab}\le d\}$ 同为递增事件，交的概率不小于第一事件的一半。故 $\Pr(L_{ab}>d+2z_0)\le2R^{-m-5}$，下侧同理。再用 $0\le L_{ab}\le1$ 得 $|d-G_{ab}/2|\le2z_0+4R^{-m-5}$，证得 (2)，只须稍增大一开始用的 $m$。对一列有限图取自由极限时，固定 $V$ 上的条件均值是有界连续权的积分比，在记录的每个紧集上一致收敛。故两条结论仍成立。

## 面与带权稀疏集

取三维最近邻 $0<\beta\le\beta_c$，让 $1<p<3/2$ 满足[严格幂](endpoint.md#结论)。可取
$$
             H_{ab}=C(1+|a-b|)^{-p}
$$
并在 (1) 右侧的常数中吸收 $C$。这里 $R$ 只须控制所用点的个数及直径到固定多项式。由三角不等式，
$$
        s^2\lesssim\sup_z\sum_{i\in V}
                        e_i^2(1+|i-z|)^{-2p}.                      \tag{10}
$$
因此在任意平面内，只要 $e_i\le c/\log R$ 就可以用上述同时界，且记录后的两色真实二点在该面上有一致有界的逐行平方和。允许在测点中另加任意多项式个不读数的外点，令其 $e_i=0$ 即可。对面外的 $a,b$ 皆离面至少 $L$ 时，
$$
                \sigma_{ab}\lesssim H_{ab} L^{1-p}\max_i e_i.
$$

另一个选取是任一普通单臂在 $Q_R$ 内的实际时间 $T_i$，这份普通臂与将要记录的自旋独立。令 $\delta>(3-2p)/(2p)$，$e_i=T_i^{1/2}(\log R)^{-1-\delta}$，则对几乎每份普通臂，在所有充分大 $R$，(10) 的右端是 $o((\log R)^{-2})$，见[轨迹的矩估计 (3)](../erosion/ray.md#一个只看轨迹的矩估计)。只需在 $z\in Q_{2R}$ 估计，此窗口外距离比较即可。

上述结果不把观测位置本身的各向同性降耦合作为条件事件。特别没有从普通臂上的弱记录稳定性推出取走该臂以后的单臂响应仍然严格正。

## 一端在无穷远

在 $\beta_\chi\le\beta\le\beta_c$，同样的观测还给出单源密度界。对 $a\in V$，记 $\eta_a^X,\eta_a^Y$ 为[单轴上的两个单源](line.md)，在这些律下也独立抛出同一组高斯噪声。以 $P$ 为真空的记录律，记
$$
            Z_a^X=\frac{d(\eta_a^X)_W}{dP},\qquad
            Z_a^Y=\frac{d(\eta_a^Y)_W}{dP}.
$$
令 $H$ 取上节的幂次表，$R$ 控制点数和直径到固定多项式。若
$$
             B_*=\sup_{z}\sum_{i\in V} e_i^2(1+|z-i|)^{-2p}
                                          \le c(\log R)^{-2},
$$
则任取 $m>0$，调整 $c,C$，对每个 $a\in V$ 有
$$
  \boxed{\quad
   \Pr_P\!\left\{\max_{\alpha=X,Y}|Z_a^\alpha-1|
       > C\sqrt{(\log R)\sum_{i\in V}e_i^2(1+|a-i|)^{-2p}}+R^{-m}\right\}
                                      \le R^{-m}.
       \quad}                                                        \tag{11}
$$
特别对与根距离至少 $L$ 的平面方片，若各处 $e_i\le c/\log R$，则在 (11) 外的正常事件上，密度误差至多 $C L^{1-p}/\sqrt{\log R}+R^{-m}$。允许方片与根隔开的距离小于它的边长。

说明送远腿时的所需一致性。取很远但固定的 $b\notin V$，写 $g=G(0,b)$。给定 $V$ 上任意外角后，按[任意边界角比较 (2)](../../../ising-to-o-n/work/continuity/order.md#正边界态的极端性与四单位电荷)，在 $b$ 的自旋均值模至多是把 $V$ 钉在零角后的纵磁化。先在有限自由图上，钉点后的内部只多了邻点处总和至多 $6\beta |V|$ 的非负场。沿这些场从零增加，用[纵向截断的上界](../../../ising-to-o-n/work/lee/response.md#正场与分离源)，得到
$$
      |\mathbb E[s_b\mid s_V]|
         \le \tfrac\beta2\sum_{i\in V}\sum_{j\sim i,\,j\notin V}G(j,b)
         \le C_\beta |V|g .
$$
末步只需对每个固定 $V$ 用[固定平移比](../../../ising-to-o-n/work/xy-threshold/separation.md#二点的固定平移和好壳)，$b$ 足够远。上述上界在自由极限继续成立，因为可先对任意 $s_V$ 的有界连续测试积分。

在有限组点对中附加全部 $(a,b)$，不给 $b$ 任何观测，不必加入 $(b,b)$ 这一对。在这些新点对上取 $H_{ab}=2g$。它可以小于 $R^{-A}$，但 $L_{ab}/H_{ab},M_{ab}/H_{ab}$ 及其一阶偏导仍至多为 $C_\beta |V|$ 的固定倍。前者用刚才的条件均值，后者用协方差公式以及给定振幅后符号二点非负。此外 $T_{ab,i}/H_{ab}$ 用 (4) 也有同一上界。故 (6) 至 (8) 的证明中，用这些多项式上界替代 $R^A$ 即可。新添点对的 $\sigma_{ab}/H_{ab}$ 就是 $(\sum_i e_i^2 H_{ai}^2)^{1/2}$。(9) 以后在这些点对上对除过 $H_{ab}$ 的量证明，末尾从尾概率回到中位数时仍只用多项式上界。

最后 $2L_{ab}/G(a,b)$ 正是有限双腿第一色记录的密度。令 $b$ 趋远，密度逐记录收敛，这是对振幅上的连续有界函数
$\exp\{\sum_i e_i W_i U_i-\sum_i e_i^2 U_i^2/2\}$
应用单源极限。由 $G(a,b)/g\to1$ 得 (11)。上述多项式上界也传给 $Z_a^\alpha$，故调大 $m$ 后，(11) 的同一误差上界适用于密度减一的任意固定正阶矩范数。
