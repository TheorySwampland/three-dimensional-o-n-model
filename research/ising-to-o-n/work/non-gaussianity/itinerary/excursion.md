# 从任意一侧出发的最后一段

**研究推导，待复核。** 接[单侧场](../scalar/sweep.md)和[留侧更新时间](../scalar/renewal.md)。取 $N\ge3$、W、牛顿平台和可积纪录。$D$ 为开坐标半空间，$U$ 为开对侧，$S$ 为两者的界面。$h$ 为非负非零光滑紧支内窗，$p=G_D h$ 延零，$a=h/(\alpha p)$ 在 $h$ 支撑的邻域用商，其余处为零。$f_\epsilon=h-e_\epsilon+o_{L^1}(1)$ 按[面扫掠](../scalar/sweep.md#将负电荷放在面附近)制作，$p_\epsilon=G*f_\epsilon$ 紧支在 $D$，$e_\epsilon\ge0$ 为移入 $D$ 的平滑面电荷。

纵场为 $tX_{f_\epsilon}$。先热力学与格距，再联合取 $(t,\epsilon)\to(\infty,0)$。在[固定额外桥表](../longitudinal/resolvent.md#给定额外整桥) $\Gamma$ 的末图 $q$ 开新桥，保留任何质量收敛的 $[0,1]$ 表筛选。$g$ 是任意固定非负光滑紧支端窗，特别允许 $g$ 在 $U$。记
$$
   F_v^q(g,l)=\int e^{-L(v)}\,d\mu^q_{gl},
   \qquad
   L_{s,u}(v)=\int_s^u v(I_r)\,dr,\qquad L=L_{0,T_0}.
$$
$T_0$ 是实际定标时长，$I_s$ 是停留位置。写 $\simeq$ 表绝对误差按未筛选的 $d\Pi_\Gamma$ 积分趋零，适用于线性读数。使用联合聚点时，等价地在任意一列筛选后取极限。

## 只由占用确定的分段

对 $g,h$ 桥取时空占用测度的任一联合聚点 $\eta$，时间边缘为 $[0,T_0]$ 上的 Lebesgue 测度。记 $L_{s,u}$ 为区间上的空间边缘。把 $U$ 内的时间边缘记作 $m_U(ds)=\eta(ds,U)$。定义
$$
    b=\sup\operatorname{supp}m_U\quad (m_U=0\text{ 时取 }0),
       \qquad B=L_{b,T_0}(a),\qquad D_0=L_{0,b}(a).
$$
则在极限未归一测度下，对 $z,\rho\ge0$ 及任意非负光滑紧支 $w$ 支于 $U$，
$$
   \boxed{\qquad
     \mathbb E[e^{-z B-\rho D_0-L(w)}]
        =\frac{1}{1+z}\mathbb E[e^{-\rho D_0-L(w)}] .
           \qquad}                                                   \tag{1}
$$
即末段用 $a$ 计时为单位指数，与此前全部 $a$ 时间及整个 $U$ 的空间占用联合独立。把条件放在 $m_U\ne0$ 上亦然。若 $g$ 支于 $U$，对同一份筛选有
$$
   \boxed{\qquad
       \mathbb E e^{-\rho D_0-L(w)}
              =\lim\int F_{\rho a+w}^q(g,e_\epsilon)
                                 \,d\Pi_\Gamma^{\rm 筛选}.
          \qquad}                                                    \tag{2}
$$
这给出进入 $D$ 的最后一段以前的两种读数，与改用面端的**整条**桥相同。$g$ 支于 $U$ 时，在没有额外桥的情形从 $g$ 起至首次触面的格点前缀律与零场一致到全变差趋零，由[首触前缀](../reservoir/prefix.md)和 $G*f_\epsilon$ 在 $U$ 上为零。这份换场结论只传递前缀，未把 (2) 中的面端桥换成零场。

以上从占用划分最后一段，没有预设定标时间趋零的格步偏移也一定会被这份划分发现。$g=h$ 时 $m_U\ne0$ 与真正触面在联合聚点中一致，见[单侧场的触面低尾](../scalar/sweep.md#从时间到格步)，这仍未指定最后一次触面的时刻。

## 面端的衰减

令 $u_n\ge0$ 为 $U$ 中递增的光滑紧支势，在 $U$ 的每个紧集上一致趋于无穷。下文用
$$
        \lim_{n\to\infty}\limsup_{t,\epsilon}\limsup_R
             \int F_{u_n}^q(e_\epsilon,e_\epsilon)
                                  \,d\Pi_\Gamma=0 .                 \tag{3}
$$
在[末点锥 (3)](../scalar/cone.md#末点趋向边界)的证明中，起窗现为同一面窗。其势 $p_{e_\epsilon}$ 一致有界且有一致的 $1/2$ 阶 Hölder 模。确实面电荷有有界面密度及有限总质量。半径 $r\le1$ 的球中质量至多 $C r^2$，平移、非负概率平滑及截断保留此界。积分牛顿核时，位移 $\delta$ 的两倍邻域付 $O(\delta)$，更远用梯度并分壳付 $O(\delta\log(2/\delta))$。在[一侧锥的二阶估计](../scalar/cone.md#两枚时间的上界)中把尺度误差 $O(s)$ 改为 $O(\sqrt s)$ 仍可求和，故空表版 (3) 成立。加 $\Gamma$ 时用该文的[末图比较](../scalar/cone.md#给定额外普通桥)，其中未衰减桥的上界用 $G(e_\epsilon,e_\epsilon)\le C$ 即可。

一枚切口前后用两根横色 $Y,Z$，前势 $V\ge0$、后势 $W\ge u_n$。下式也允许 $g=e_\epsilon$：
$$
   \int d\mu^q_{g,e_\epsilon}
       \int_0^{T_0} e^{-L_{0,s}(V)-L_{s,T_0}(W)}
                                  \phi(I_s)\,ds \ \simeq\ 0          \tag{4}
$$
这里和下一节含 $n$ 的消失式都在原来次序以后再送 $n\to\infty$。$\phi$ 为固定非负光滑紧支窗。注意只能压低切口**以后**，(3) 不能直接用于 (4) 的整路。

在[双轴删圈](../scalar/renewal.md#一次切换的有限势计算)平均中左边恰为
$\mathcal E^q_{V,W}[Y_gD_{YZ}(\phi)Z_{e_\epsilon}]$。末因子平方平均正是 $F_W^q(e_\epsilon,e_\epsilon)$，由 (3) 处理。首因子的平方，放开两种衰减、保留全纵场，在[横色非负配对](../scalar/damped.md#绝对矩的半径)中受
$\langle Y_{B_*}^{2|\Gamma|}Y_g^2 D_{YZ}(\phi)^2\rangle$
乘固定常数上控，$B_*$ 覆盖所有给定端窗。其格距极限一致有界，因横色矩不受纵场影响，$G(e_\epsilon,e_\epsilon)$ 有界且 $\phi$ 固定。两次 Cauchy 即得 (4)。

## 一次切换后只压后段

取 $V$ 任意固定非负光滑紧支，$W=u_n+z a$。在[一次切换式 (4)](../scalar/renewal.md#一次切换的有限势计算)中用
$f_\epsilon+\alpha p_\epsilon W=(1+z)h-e_\epsilon+o_{L^1}(1)$。$p_\epsilon$ 在内紧集上一致趋于 $p$。误差可以用 $L^1$ 小且能量有界的非负光滑窗覆盖，由一次磁窗总质量、时间高矩和 Cauchy 去掉，见[同一面窗的处理](../scalar/renewal.md#去掉对侧的时间)。由 (4) 消去 $e_\epsilon$，得
$$
   \boxed{\quad
      (1+z)\int d\mu^q_{g,h}\int_0^{T_0}
                  e^{-L_{0,s}(V)-L_{s,T_0}(u_n+za)}\phi(I_s)\,ds
                       \ \simeq\ \alpha F_V^q(g,p\phi) .
          \quad}                                                     \tag{5}
$$
$\phi$ 可取任意光滑紧支内窗。式中的前势不需要压低 $U$，整桥也没有留侧条件。两份固定势下的一次切换公式对任意起窗成立，因为它在施加留侧限制以前只用了横色配对和[带势预测平方](../scalar/damped.md#负轴)。

说明占用聚点。无额外表时，远处格步由[固定场的六面上界](../polar/range.md#整条步列和全程时间)控制，格距后常数不依赖实纵场。加表用[末图比较](../scalar/cone.md#给定额外普通桥)。定标时长先限在大盒内，再由紧集时间一阶矩控制。紧集时间的所有固定矩按[绝对矩比较](../scalar/damped.md#绝对矩的半径)有界。因时间边缘在单位长度上的质量至多一，各固定连续势的累计积分在时空测度弱收敛时局部一致收敛。故 (5) 先固定 $n$ 可传到聚点，再让 $n$ 增大，切口后的 $u_n$ 因子降至 $\mathbf1_{\{s\ge b\}}$，等号处无质量。这一步只用实际占用。

令 $\phi=a$、$V=\rho a+w$。在聚点的 (5) 中，$s$ 从 $b$ 起按 $a$ 换时为 $r\in[0,B]$。于是
$$
   (1+z)\mathbb E\!\left[
       e^{-\rho D_0-L(w)}
           \int_0^B e^{-\rho r-z(B-r)}dr\right]
                    =\mathbb E e^{-\rho(D_0+B)-L(w)} .
$$
对 $z\ne\rho$ 积出左边得
$$
    (1+z)\mathbb E e^{-\rho D_0-zB-L(w)}
            =(1+\rho)\mathbb E e^{-\rho(D_0+B)-L(w)}.
$$
再用连续性及 $z=0$ 得 (1)。任意有限个 $U$ 窗取正线性组合，Laplace 唯一性即给独立。

## 把末端移到面

对 $V=\rho a+w$，直接用[负轴方程 (5)](../longitudinal/resolvent.md#给定额外整桥)得到
$$
      (1+\rho)F_V^q(g,h)-F_V^q(g,e_\epsilon)
                                  \simeq \int gp .                  \tag{6}
$$
该式也可取 $g=e_\epsilon$，右端为 $o(1)$。确实原估计对起窗只需有限次横色磁矩、$X_g$ 的中心二阶及与固定张量窗的乘积。面窗能量有界，按磁链、Cauchy 即得一致界。$G(e_\epsilon,f_\epsilon)=\int e_\epsilon p_\epsilon\to0$ 由 $p$ 延零后连续且在面上为零，以及近似单位的一致逼近。误差窗的质量仍可用一致有界的 $G*e_\epsilon$ 控制。若 $g$ 支于 $U$，右端本来为零，故 (1) 取 $z=\rho$ 即得 (2)。

另一个用法是先将 $g=h$ 代入 (6)，再反读并取 $g=e_\epsilon$。由[严格留侧的指数时长](../scalar/lifetime.md#结论)，有
$$
       (1+\rho)^2\int_{\{\text{真实触面}\}}
                  e^{-L(V)}\,d\mu^q_{hh}
                      \ \simeq\ F_V^q(e_\epsilon,e_\epsilon).        \tag{7}
$$
未归一面端的总质量在空表时趋于 $G(h,\theta h)$，$\theta$ 为镜射。下页把两份指数时间从 (7) 中实际分出来。
