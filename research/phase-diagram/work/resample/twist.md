# 有限转角的方向依赖及开迹对旋度的下界

研究推导，待复核。三维偶周期盒，有限 $N\ge3$，$\beta$ 在正紧区间，场为 $h u$，$u$ 是单位向量，$0<h\le1$。记 $T_i=u\cdot s_i$，$Y_i$ 是任一横向分量，$e=ij$ 为近邻键，
$$
       b=\langle T_iT_j-Y_iY_j\rangle,\qquad
       \lambda=\beta b.
$$
固定一个内平面 $P$，令 $p=|\Pi_P u|^2$。只在 $e$ 上把一端转过角 $\varphi$，记
$$
     R(p,\varphi)=
       \left\langle\exp\{\beta s_i\cdot(R_{P,\varphi}-I)s_j\}\right\rangle .
$$
平面、场方向只通过 $p$ 起作用。本文把[两种微小转动的差 (3)](../disorder/slice.md#两个转动的差)扩展到整圈转角，并且给出严格局部下界。

## 结论

常数只依赖 $N$ 和逆温紧区间。对每个 $0\le p\le1$，
$$
 \boxed{\qquad
  c p\lambda(1-\cos\varphi)\le R(0,\varphi)-R(p,\varphi)
                   \le C p\lambda(1-\cos\varphi).
 \qquad}                                                            \tag{1}
$$
还有非负系数 $C_r(\varphi)$ 使
$$
 \begin{aligned}
 R(p,\varphi)&=R(0,\varphi)+
                \sum_{r\ge1}(-p)^r C_r(\varphi),\\
 0\le C_r(\varphi)&\le
       \frac{(\lambda\,\operatorname{dist}(\varphi,2\pi\mathbb Z))^r}{r!}.
 \end{aligned}                                                       \tag{2}
$$
故 $C_1\asymp\lambda(1-\cos\varphi)$，且当 $b$ 充分小时，整个 $0\le p\le1$ 上 $-\partial_p R\asymp\lambda(1-\cos\varphi)$。各阶系数的证明还适用于任意有限多条有转角的键，只须把右边括号改为 $\sum_e\lambda\,\operatorname{dist}(\varphi_e,2\pi\mathbb Z)$。

以[单平面跳](jump.md)定义
$$
         A(p)=\int(1-R(p,\varphi))\,dJ_\beta(\varphi).
$$
若 $s_i\cdot s_j$ 的均值记为 $v$，则
$$
 \boxed{\quad
 A(0)=\beta(v-L_N(\beta))-\frac2N D+O(\lambda^2),
 \qquad D=\int C_1(\varphi)\,dJ_\beta(\varphi)\asymp\lambda .
 \quad}                                                             \tag{3}
$$
事实上对均匀的 $P$ 平均 $A(p)$，由[单边球谐](jump.md#单边球谐)得 $\beta(v-L_N(\beta))$，而 $\mathbb E_P p=2/N$。用 (2) 对 $r\ge2$ 求和再积分，误差如上。这里 $p=0$ 时读取的是完全横向的扭转。

以下结论对定向零场纯态也成立，按正场先取体极限再撤场。[Barez 定理 1–2](https://hexagonmath.org/pdf/2612.07648v1#page=1)只在平移不变态上用于这种选向，未假定一般零场态的平移不变性。因 $0\le b\le m_*^2$ 且 $b\ge (N+2)m_*^4/(6\beta)$，见[闭环张量 (2)](../../../ising-to-o-n/work/phase-diagram/loop.md#无色闭环)，任意固定非平凡转角都能辨认有序纯态中场轴完全横向与有平面投影的差别。趋向任一候选失序点时，(2) 的高阶余量相对首项趋零。

## 开迹的分配

在实配对展开中将场腿之间的各条开迹记为 $\gamma$，各任取定向。在 $e$ 上的总通过数为 $k_e(\gamma)$，净通过数为 $w_e(\gamma)$。给定全部开迹，余下是[投影剩余图](circulation.md#一条迹与余图)，其中 $m_i$ 是所有开迹在 $i$ 的访问数之和。含两条场腿直接配成的零长迹。此时余图不带场。令 $Q_m(\varphi)$ 为余图在该键扭转后的配分比。由[剩余图的扭转界 (3)](circulation.md#一条迹与余图)，$e^{-4\beta/N}\le Q_m\le1$。沿开迹收缩两端的场向量得
$$
       R(p,\varphi)=
             \mathbb E\left[ Q_m(\varphi)
                  \prod_{\gamma}\big(1-p(1-\cos(w_e(\gamma)\varphi))\big)
                       \right].                                    \tag{4}
$$
对于多条键，同时转动同一个平面，换成各自的线积分即可，且余图配分比仍在 $(0,1]$。非负性来自真实球面积分，上界可用给定平面外分量后的圆周展开。

记 $\zeta_i=T_i+\mathrm i Y_i$。任取有编号的物理键 $e_l=i_lj_l$，允许重复。用不同的开迹分别标出每条键上的一次通过，得到
$$
  \mathbb E\sum_{\gamma_1,\ldots,\gamma_r}^{\ne}
                      \prod_{l=1}^r k_{e_l}(\gamma_l)
      =\beta^r\left\langle\prod_{l=1}^r\zeta_{i_l}\zeta_{j_l}\right\rangle
      \le\lambda^r.                                                 \tag{5}
$$
取走标过的边副本后，每根新腿必须连到场腿，复零向量的自内积为零，故右侧正好只计这些图。反接每个原副本的两根新腿所得开迹互不相同。阶乘给每条边一个 $\beta$。末步是[同号源的逐枚压低](../thermal/dissipation.md#正性与单点等式)，其证明先在有限正场图使用。具体地，逐个插入后两枚时，前面各对已在场的比率至多是未插前面各对的相应比率，故一对的代价至多 $\langle\zeta_i\zeta_j\rangle=b$。

从 (4) 展开，利用 $1-\cos t\le |t|$、$|w_e|\le k_e$ 和 (5) 得 (2)，也给交换级数的绝对收敛。多边情形对每个开迹用 $\sum_e k_e(\gamma)\operatorname{dist}(\varphi_e,2\pi\mathbb Z)$ 即可。

## 一次真通过

对任一物理点 $v$，记 $m_v(\gamma)$ 为一次开迹的访问数。若在配对图中标出一条开迹，只把这条迹留下，则其权在固定两个场腿位置后正比于
$$
   \left(\prod_{f\ {\rm 按步}}\beta\right)
   \prod_i D_N(m_i(\gamma))^{-1}
                \frac{Z_h(m(\gamma))}{Z_h(0)} .
$$
这里余下所有场腿和迹都已重新求和，故 $Z_h$ 表示带原场的投影图。具体求和时有一个 $h^2/2$ 因子，给所选开迹取两个方向的和。于是[反复访问界和小方环插回](circulation.md#反复访问的一致局部尾)的证明逐字适用，只须保留带场的单点作用。特别，给每一对场腿位置时，$m_v$ 的任意固定次矩都受访问概率的常数倍控制，距离二以内的访问概率互为常数倍。故
$$
                 \mathbb E\sum_{\gamma}w_e(\gamma)^2\le C\lambda .
                                                                         \tag{6}
$$
确实 $w_e^2\le m_i(\gamma)^2$，而该次矩受访问概率控制，访问概率又受 $\mathbb E k_e(\gamma)$ 控制，最后用 (5)。

并且
$$
    \Pr\left\{\text{恰有一条开迹通过 }e\text{，且只过一次}\right\}
                              \ge c\lambda .                        \tag{7}
$$
为见此，在上述标出一条开迹的计算中，限于该迹经过 $i$ 且包含 $e$ 的指定小方环上四点的访问数都不超过固定 $K$。由局部尾界，取 $K$ 足够大后保留的权至少是 $\mathbb E\sum_\gamma k_e(\gamma)$ 的固定比例。把该迹每次经过 $e$ 都换成小方环其余三边的绕行，再在首次经过 $i$ 后插入小方环一次，得到恰通过 $e$ 一次的迹。权至少保留固定比例，因总共只改有界步，四点最终访问数仍有界。逆像数也有界，删去首次到达 $i$ 后的指定四步，再从方环上有界多个三步段中选出曾改变的部分即可。最后在余下的带场投影图上，令 $e$ 不带任何边副本，代价至多 $e^\beta$，由删边配分比即得。所得图只可能有惟一一条带该标记的开迹。由 (5) 得 (7)。

(4) 中每个因子在 $[-1,1]$。故一减去乘积非负，且至多为各 $p(1-\cos(w_e\varphi))$ 之和。又 $1-\cos(w\varphi)\le w^2(1-\cos\varphi)$。上界用 (6)，下界只保留 (7) 的事件，即证 (1)。

## 旋度控制

对任意实反对称物理边表 $f$，以 $\operatorname{curl}_Q f$ 表示沿格点小方环 $Q$ 一周的有向和，每个小方环只计一次。沿用[两种转动的差](../disorder/slice.md#两个转动的差)的记号，$X$ 为场轴，$Y,Z$ 为两根横轴。有
$$
 \boxed{\quad
 P_{XY}(f)-P_{ZY}(f)=
        \mathbb E\sum_{\gamma}\left|\int_\gamma f\right|^2
                  \ \ge\ c\lambda\sum_Q|\operatorname{curl}_Q f|^2 .
 \quad}                                                             \tag{8}
$$
等式先在有限盒对两个转向求负二阶导数。对下界，再用只标一条开迹的权。把小方环分成有界多类，使同类小方环顶点不交。给每个小方环指定一个起点。对一类中的各 $Q$，看被标开迹首次到达指定起点后是否立刻走完 $Q$ 的一周，允许两个方向。由局部尾界和插回一趟小方环，这种事件的总标记权至少是 $c\lambda$。确实对访问起点且四点访问数有界的部分直接插回，像与逆像权可比，且首次到达不变。

反转这四步保持权与是否出现该段不变，也不改变同类其它小方环的相关事件。各段不重叠，故在由这些反转产生的有限轨道内，走向独立等概率。取边积分平方，轨道均值至少为所有出现的小方环的旋度平方之和。再平均、对各类相加并除以类数，即得 (8)。对无限格定向极限，可先限 $f$ 为有限支撑，按左侧的局部自旋读数取极限。

(8) 只控制有旋度的部分。对梯度表，开迹积分还会在起终点抵消，不从 (8) 得出低频的一致正下界。
