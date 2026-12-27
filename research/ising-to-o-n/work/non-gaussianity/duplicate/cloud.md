# 根势趋于一行时全部同号磁幂的强回归

**研究推导，待复核。** 三维最近邻零场球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度周期热力学极限 $\pi$，设 W。尺度 $r$ 满足 $3/2<\rho<2$ 的宽二荷纪录，普通磁核 $K(i,j)=G(i,j)/g_r$ 按内尺度有极限 $\mathcal G$，取[分离 Wick 公式](../frame/rigid.md#分离词)的共同子列。本页不用角 Gram。将[两腿取等的强回归](../blocktilt/distant.md)推广到各阶响应可以各自趋零的情形，此处先保留绝对误差。

## 结论

取 $S_i=z_i/\sqrt{g_r}$，$V=S(W)$，$W$ 为任意非零非负有限窗。写 $a_i=K(i,W)$，在下列两种情形之一，要求 $a_i-a(i/r)\to0$ 在所指各个紧集上一致。

* $a(x)=1$，紧集在 $\mathbb R^3$ 中。要求 $\mathcal G$ 有[向外正则半径 (1)](../blocktilt/horizon.md#结论)。
* $a(x)=\mathcal G(x)$，紧集在穿孔空间 $\mathbb R^3\setminus\{0\}$ 中，无须向外的假设。

在所指区域任选一个非负有界密度紧支窗 $u_*$，格点权按格胞积分，要求 $\sum_i a_i u_*(i)\to1$。也允许取固定的这种窗再乘趋于正常数的因子。记
$$
      \lambda_j=\frac{\pi[V^j\bar S(u_*)^j]}{j!},\qquad
         U_i=\frac{(-\mathrm i S_i,-\mathrm i\bar S_i)}{\sqrt n},
         \quad n=r^3,\quad A=\pi[UU^\top],\quad
                           v=\pi[(-\mathrm i V)U].
$$
$U$ 取任意所述紧集内的有界盒或有限并。对每个固定 $p\ge1,\ b\ge0$，
$$
    \boxed{\qquad
       \left\|\pi[(-\mathrm i V)^p{:}U^{\otimes b}{:}_A]
                      -{\bf1}_{b=p}\,p!\lambda_p v^{\otimes p}
                                         \right\|_{\rm HS}\to0 .
          \qquad}                                                   \tag{1}
$$
换成[两轴坐标](../blocktilt/traceclass.md#结论)仍成立。各 $\lambda_j$ 在 $o(1)$ 误差内与 $u_*$ 无关。允许整体共轭各荷，保持 $-\mathrm i$ 不动。第一种情形涵盖在尺度 $s\gg r$ 的宽纪录壳上作根势归一的任意磁窗，第二种涵盖在 $o(r)$ 内盒上的任意概率窗。

## 消去二阶核中的零势方向

写 $a(f)=\sum_i a_i f_i$，$D(f,h)=\pi[V^2\bar S(f)\bar S(h)]/2$。由[一访矩阵](../traceaxis/active.md#一访的矩阵)及固定正源上的 Rayleigh，
$$
        L=a\otimes a-D\succeq0,\qquad
                         0\le L_{ij}\le a_i a_j .
$$
对任意两份非负紧支概率型窗 $f_l$，只要求支于上述固定紧集，$n\sum_i f_l(i)^2\lesssim1$，$a(f_l)=1$。将证 $\|f_1-f_2\|_L\to0$。取子列使两份格胞密度在二阶空间弱收敛。对固定有界非负权 $c^\pm$ 和
$$
    \Gamma=I+\frac{c^+Kc^-+c^-Kc^+}{2n}\succeq c I,\qquad
    T=I-\frac{c^+\Gamma^{-1}c^-K}{2n},
$$
由[弱同号表报告 (2)](persist.md#结论)，$\liminf D(T f_l,T f_l)\ge0$。条件 (1) 只用 $a_i$ 在每个给定紧盒有界。因而
$$
                 \limsup\|T f_l\|_L^2\le\limsup a(T f_l)^2 .
$$
给两份窗选**同一**份报告，使 $a(T f_l)\to0$ 且 $a(|(I-T)(f_1-f_2)|)\to0$，次序均为先格距、后报告球数。于是由半范数三角不等式及 $\|v'\|_L\le a(|v'|)$ 即得断言。

具体说明选取法。固定球数时，磁卷积在固定盒上是紧算子，格胞近似按算子范数收敛，见[变动窗扣除](../blocktilt/crown.md#没有指定内点)。故扣除部分的格胞密度强二阶收敛，可在连续核上计算，设两窗弱极限为 $f_l^*$。

* 常数行情形用[向外的互离球](../blocktilt/horizon.md#向外取许多互离的球)，令 $\eta$ 在各球有质量一、高度 $O(u_j^{-3})$，$u_j$ 为各球中心的半径。记 $b(z)=\mathcal G(z)$，$\gamma=m^{-3/4}$，$c^+=\sqrt{\gamma\eta},\ c^-=\sqrt{\gamma\eta}/b$。可令 $\mathcal G f_l^*/b=1+O(m^{-3})$ 在各球一致，因两窗总质量为一。
* 核行情形用[向内的互离球](../frame/fan.md#相隔很远的尺度)，$b(z)=\mathcal G(z)$，改为 $c^+=\sqrt{\gamma\eta}/b,\ c^-=\sqrt{\gamma\eta}$。可令 $\mathcal G f_l^*=1+O(m^{-3})$ 在各球一致，因两窗在原点的势为一。球在零点附近且与两窗有正间隙，$m$ 固定时都离零有正距。

在 $L^2(\eta)$ 上两份报告都是
$$
       I+\gamma C,\quad
       C(z,z')=\frac{\mathcal G(z-z')}{2}\left(\frac1{b(z)}+
                                               \frac1{b(z')}\right).
$$
所引球表给 $C=\mathbf1\otimes\mathbf1/2+E$，$E$ 的绝对行和有界，故有统一正底。扣除的窗乘 $a(z)$ 在两种情形下都有相同形式
$$
              \frac{\gamma\eta}{2}
                      (I+\gamma C)^{-1}(1+O(m^{-3})).
$$
秩一部分加恒等的逆在最大模范数至多二，对一的像为 $(1+m\gamma/2)^{-1}$。再加 $\gamma E$ 作 Neumann 估计，所得密度总量趋一，对两份窗之差的一次范数为 $O(m\gamma m^{-3})$。这验证了所需两项。故由 Cauchy、极化及正负分解，在上述任意有界二阶窗上
$$
                          D(f,h)=\lambda_2 a(f)a(h)+o(1).          \tag{2}
$$

## 所有纯反号腿

记 $F_j(f)=\pi[V^j\bar S(f)^j]/j!$。同号导数比给
$0\le F_j(i_1,\ldots,i_j)\le\prod a_{i_l}$。在固定有限组有界二阶实窗上抽取各 $F_j$ 的多项式极限。对任意实线性组合 $f$，
$$
                 \sum_{j=0}^p\binom pj s^{p-j}F_j(f)
$$
只有实根，由[在同一根上全平移](../blocktilt/degree.md#同一根的全平移)，这里对 $V$ 整体平移。由 (2)，在 $a(f)=1$ 的极限仿射超平面上，前三个系数固定，故全部实根的平方和固定。最后系数在整张面上有界，必为常数。加上 $u_*$ 并用齐次性及极化，遂对任意上述变动实窗有
$$
                      F_p(f)=\lambda_p a(f)^p+o(1).
                                                                    \tag{3}
$$
以所有位置作变量，原始核减去 $\lambda_p\prod a_i$ 在格胞平方积分趋零。确实逐点有界，固定其它负槽后，余下两个同号槽为至多一个正本征值的矩阵，迹非负，故迹范数受两倍 Hilbert–Schmidt 范数控制。使用[同号切片 (2)](../blocktilt/traceclass.md#同号切片)即可。另有 $\lambda_{j+1}\le\lambda_j\,a(u_*)$，由固定反号源的同号导数比。因此若 $\lim\lambda_p>0$，所有较短阶的系数也有正底。

## 添入任意普通腿

在格点上先不带 $n^{-1/2}$。取额外 $m$ 枚普通正腿和 $p+m$ 枚普通负腿，在所有位置互离的紧集上要证如下平方积分逼近，
$$
 \pi\left[V^p\prod_{l=1}^m S_{i_l}\prod_{j=1}^{p+m}\bar S_{y_j}\right]
       \ \simeq\
   \lambda_p\sum_{\sigma}
          \prod_{j=1}^p a_{y_{\sigma(j)}}
          \prod_{l=1}^m K(i_l,y_{\sigma(p+l)}) .                    \tag{4}
$$
$\sigma$ 遍历全部双射。若 $\lambda_p\to0$，由[同真空交换](../../large-charge/labelexchange.md#多标签交换)先抽走 $m$ 条普通边，余下是 (3) 的纯反号核，平方积分趋零。否则沿子列令 $\lambda_j$ 在 $j\le p$ 时有正极限，$\lambda_0=1$。

给负标签 $L_y=\bar S_y/a_y$，令 $T$ 为这些标签的乘积。在固定正测试盒上，负点到该盒有统一正间隙。对所有高度 $O(1/n)$ 的正负实窗 $u$，有
$$
       \frac{\pi[V^j T e^{S(u)}]}{j!\lambda_j}
              =[z^j]\prod_{y\in T}\left(\frac{K(y,u)}{a_y}+z\right)
                                                    +o(1)           \tag{5}
$$
依负位置的格胞测度成立，误差对这些窗一致。为避免把不同测试的例外集相加，说明这个一致性。逐 $j$ 归纳。$j=0$ 由分离 Wick 式，测试窗内位置靠近部分用分离的跨组普通边上界舍去。$|T|=j$ 由 (3) 后的平方和。其它情况先抽走所有普通正腿取得各固定次数表的统一界。应用[占位表的删除一腿](slots.md#删除一腿)，只用全普通的位置，每行改成 $h_y=K(y,u)/a_y$。若 (5) 的一致性失败，可取违反它的负位置及对应窗列，同时要求负位置的全部有限子表在较短阶已有一致结论、同阶 $|T|=j$ 的子表已收敛。这由依测度结论和固定有限次选点保证，且可再要求一组可数的有理小球测试区和固定有理间隙的相同结论，按对角截去小例外集。可先要求所有负位置互距有正底。加入逼近各坐标轴的辅助窗，各行仍可独立取值。对违例窗及辅助窗取系数极限。所引删除式在 $j=1$ 时也适用，因为 $E_{T-i}^0$ 为其它行之积，有至少两处时可取异号。全普通表的占位多项式中每个单项只用 $j$ 枚实际位置，它的系数由这 $j$ 枚的短表给出一，矛盾。这里当 $j=1$ 时也可直接用[一次删腿](../blocktilt/derivative.md#增加一枚负腿)。

将 (5) 关于 $m$ 枚正腿极化，按[同号切片引理](../blocktilt/traceclass.md#同号切片)用于正腿位置，迹范数上界同前，负位置只需在测度中满足 (5)。分离区原始表一致有界，故积分负位置即得 (4)。取有限多个盒积覆盖分离紧集，再按[分离平方和](../blocktilt/traceclass.md#分离区域的平方和)补回 Wick 排序的普通边。参考只剩 (1) 中的一项。

## 近对

对固定实数 $t$，以 $(1-\mathrm i t V)^p$ 作归一插入，真空期望为一。其稳定性及插值见[任意幂的近对处理](../blocktilt/distant.md#升到整张平方和)。未带 $n^{-1/2}$ 时，各点均值与协方差的逐元改变量有界，因为只读至多两枚 $V$，用 $a_i$ 的局部上界和同号导数比。故[稳定矩近对界 (4)–(5)](../fock/cumulant.md#近对的一条出边移给第三点)用于自身中心和协方差，再乘回有界的一次、二次修正项，仍有平方一致可积性。取 $p+1$ 个固定 $t$ 插值，得到 $(-\mathrm i V)^p$ 的同一界。去掉全部近对，再结合 (4)，恢复 $n^{-1/2}$ 即得 (1)。
