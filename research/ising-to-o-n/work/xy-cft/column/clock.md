# 无需先假设柱曲率的实际时间判据

**研究推导，待复核。** 三维临界最近邻自由 XY，假设[非零全格距磁极限 W](../normalization.md)。沿用[带场单根判据](annulus.md)的 U、H、$a_r,b_r$。$\Gamma_r=r^3b_r$，$\mu_{xy,h}$ 为非负第一轴场中的[实色横向路](../arm/vacuum.md#记号与抽路)，质量 $K_h(x,y)$，$T_D$ 是路在 $D$ 内消耗的实际时间。除 W 下已有的旧判据外，下文从无界纪录取上界时用[齐次场的尺度选择](../surplus/selection.md)，这项也是待复核的新推导。

## 硬端之间的时间上界

取 $T=\mathcal T_R=\max_{l\le R}\mathcal T_l\to\infty$，记
$$
                 J=T^{1/3},\qquad j=\lfloor R/J\rfloor .
$$
$j\to\infty$，因为 $T\lesssim R$。任意有限原格子图允许删弱，$h=u+v$，标签任意非负，$D$ 中每点到全部场的距离至少 $cR$，$c>0$ 固定。则对任意 $\epsilon>0$，
$$
 \boxed{\quad
      \int T_D\,d\mu_{uv,h}
          \le \sum_{i\in D}\langle z_i^2\rangle_h
          \lesssim_c |D| b_j
          \lesssim_{c,\epsilon}|D| b_R T^{D_2/3+\epsilon}.
 \quad}                                                             \tag{1}
$$
确实[同点切口](../arm/pairing.md#一枚访问点)给有序全场的积分为两倍二荷和，逆向端点贡献相同。逐点二荷可由 Ginibre 放大到半径 $\lfloor c'R\rfloor$ 的全正边界，其中 $0<c'<\min(c,1)/2$。由[齐次场改善一臂](projection.md#用有限场改善单臂)在半径 $\asymp R$ 使用，
$W_{\lfloor c'R\rfloor}\lesssim_c a_j$。于是[二荷定标](../arm/calibrate.md#结论)及正规变化给 (1)。也可只对所用内区套用[同号裂腿](packing.md#适用区域)的重合情形。这一推论只需 $M(h_j)\lesssim a_j$ 的单侧上界。

## 同一自由环的未归一短路

取[自由环的时间判据](../screening/time.md#一份没有中间场的路)中的图、两端和路径，
$$
    \mathcal L_s=Q_{8s}\setminus Q_{\lfloor s/8\rfloor},
       \quad I_s=Q_s\cap\mathcal L_s,\quad B_s=\partial Q_{8s},
       \quad D_s=Q_{5s}\setminus Q_{3s}.
$$
$u=b\mathbf1_{I_s},v=b\mathbf1_{B_s}$，$b>0$，$\mu^{s,b}=\mu_{uv,u+v}$，记
$$
    E(t)=\limsup_{s\to\infty}\limsup_{b\to\infty}
                        \mu^{s,b}\{T_{D_s}\le t\Gamma_s\}.
$$
在 W 下有
$$
 \boxed{\quad
   \mathrm H\ \Longleftrightarrow
        E(t)<\infty\ \text{于某个固定 }t>0,\qquad
   \mathrm U\ \Longleftrightarrow
        \lim_{t\downarrow0}E(t)=0 .
 \quad}                                                            \tag{2}
$$
后一式去掉了原来的 H 前提。

H 成立时，各个有限端场的总量至多 $6\mathcal T_s$，先做两端加强、补边及[标准环比较](../../os/vector/twist.md#把三维环带压到一个标准柱体)。反之，若有上述无界纪录，取 $s=\lfloor R/32\rfloor$。内外硬端曲率至少 $cT$，由[柱端分片](../surface/warm.md#撤掉中间场并分割一张柱面)，内洞在硬端以内，不影响相对角。即 $\lim_{b\to\infty}\mu^{s,b}(1)\ge c T$。由 (1) 对一切 $b$ 一致地有
$$
          \mu^{s,b}\{T_{D_s}> t\Gamma_s\}
                        \le C_\epsilon t^{-1}T^{D_2/3+\epsilon}.
$$
取 $\epsilon<1-D_2/3$，则在这列纪录上每一固定 $t>0$ 的短路质量都发散。这给第一式。U 先推 [H](../surface/warm.md)，而零原子检验也先推 H；两边再用[自由环等价 (1)](../screening/time.md#一份没有中间场的路)即得第二式。

## 一根到内端的平均时间

在[完整内环](annulus.md#检验)的同一图、场及指定根 $x\in\partial Q_{3s}$ 上，取
$$
                 D_s^0=Q_{\lfloor9s/4\rfloor}
                             \setminus Q_{\lfloor7s/4\rfloor}.
$$
则在 W 下，
$$
 \boxed{\quad
   \mathrm U\quad\Longleftrightarrow\quad
    \exists c>0,\quad
    \int T_{D_s^0}\,d\mu_{xv,h}
                        \ge c\Gamma_s K_h(x,v)
    \quad\text{对全部充分大的 }s\text{ 及所有检验图}.
 \quad}                                                            \tag{3}
$$
这里允许右侧的核任意小，没有按时间偏置取路。只要已归一的平均时间有正常数下界。正向直接照[从 U 返回真实正场](annulus.md#从-U-返回真实正场) (7) 的第一行，改取小盒的十倍仍在 $D_s^0$ 内，对所选覆盖求和，去掉 $\Lambda$ 的常数上界。

反向先把指定根移到任意 $|x|_\infty\ge3s$，在首次到达面上按[前缀重拼 (3)](annulus.md#先停在指定根)使用。入面前在 $D_s^0$ 内没有实际时间。于是对 $N=4s$ 的完整图按外端 $u$ 求和，得到
$$
                  \int T_{D_s^0}\,d\mu_{uv,h}
                                 \ge c\Gamma_s T_s^\circ .
$$
无界纪录时取 $s=\lfloor R/32\rfloor$，$T_s^\circ\gtrsim T$，与 (1) 冲突。因此 H 成立。最后覆盖整座 $D_s^0$，用固定比例小盒，所有十倍盒仍在 $F_s$ 的支撑内。现在 [H 下的全场一访](../wire/field.md#任意弱腿到实际全场)适用，令 $Q$ 表所用小盒，$f_Q$ 为其均匀概率，
$$
      \int T_{D_s^0}\,d\mu_{xv,h}
           \le\sum_Q\int T_Q\,d\mu_{xh,h}
           \lesssim \Gamma_s\sum_Q
                         \frac{m_{f_Q}}{a_s^2}K_h(x,f_Q)
           \lesssim \frac{\Gamma_s}{a_s} K_h(x,F_s).
$$
结合 (3) 得[单根判据 (1)](annulus.md#检验)，从而得 U。

## 带场的任意弱桥

固定 $\Lambda_L$ 所需的充分大整数 $L$。令 $\Lambda^+_L(r)\ge1$ 为[普通桥命中比较](../screening/layer.md#条件和结论) (1) 的同一常数，但在保护盒 $Q_{Lr}$ 外允许任意非负纵场 $h$，路径改为真实横向路。仍允许两枚指定端 $x,y$ 在保护盒外任取。所以上盖是
$$
   \mu_{xy,h}\{\gamma\cap Q_r\ne\varnothing\}
        \le \Lambda^+_L(r)\,\Gamma_r^{-1}
                                   \int T_{Q_{10r}}\,d\mu_{xy,h}.
$$
则 W 下还有
$$
       \boxed{\qquad\mathrm U
                     \quad\Longleftrightarrow\quad
       \limsup_{r\to\infty}\Lambda_L^+(r)<\infty .\qquad}            \tag{4}
$$
右推左是对 $\partial Q_{2s}$ 的小盒覆盖求和给 (3)。反向已有 H 和 $\sup_r\Lambda_L(r)<\infty$，由[保护后的命中 (5)](../screening/layer.md#只在受保护的零场图用命中比较)即得。若其证明要求扩大保护倍数，预先增大 $L$，在所保护的零场图中用较小固定倍数的原 $\Lambda$。上面使用 (7) 的各处也按此约定留空间。

无界纪录时，(3) 中所需倒数常数、(4) 中 $r=\lfloor c_L s\rfloor$ 处的 $\Lambda_L^+$ 均至少为 $c_\epsilon T^{1-D_2/3-\epsilon}$，由 (1) 及相同覆盖，其中 $s=\lfloor R/32\rfloor$，$c_L$ 固定充分小。不加外场的 $\Lambda_L$ 目前仍不能直接作这个推论，因为用场路全部避开保护盒来比较两种命中正是要付 H 的步骤。
