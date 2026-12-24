# 给定圆平面半径与同一根点的两份独立桥没有临界重叠

**研究推导，待复核。** 三维最近邻、固定有限 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md)、W 及[可积二荷牛顿纪录](../plateau/selector.md)。用[同步两份实振幅差](sync.md#固定图的记号)的记号。以下 $\limsup_R$ 含在先的热力学上极限，有限图上作所有条件抽样。固定光滑非负非零母窗 $f$，格点磁端为 $f_i=f(i/R)/(R^3\sqrt{g_R})$。写 $m=m_R$，$\alpha=1/\sqrt2$。

## 结论

以 $\mathbb Q$ 表下列未归一积分
$$
                \mathbb Q F=\int\sum_i f_i a_i F(r,i)\,d\mu .
$$
给定 $(r,i)$，在半径平方为 $r$ 的圆周图上读一条由 $i$ 到 $f$ 的普通桥，以其质量 $a_i$ 归一，写 $L$ 为实际占用测度，时间除以 $m$。记 $M_i=\mathbb E[L\mid r,i]$。任取对称非负光滑紧支近似单位 $\eta_\ell$，用下标 $\ell$ 表卷积。则在任意紧盒 $V$ 上
$$
            \boxed{\qquad
   \lim_{\ell\downarrow0}\limsup_R
      \ell\,\mathbb Q\!\int_V M_{i,\ell}(x)^2dx=0 .
                         \qquad}                                   \tag{1}
$$
等价地，在**同一初始图**上独立抽两次的平滑占用乘积，按此归一趋零。它没有扣掉第一条桥的时间再抽第二条。

另有对[同步式 (6)](sync.md#三维中的逼近与符号障碍)的应用。$\mathbb Q$ 下，给定 $(r,i)$ 从 $\nu_i$ 独立读两份，可取该页任意 $p\in[0,1]$。两份实差仍分别平方恢复同一平面总迹，且混合收缩趋零。因此可以把该页 (5) 的光滑小斜率逼近同时取在 $\mu(d r)\nu^{\otimes2}$ 和 $\mathbb Q(d r,i)\nu_i^{\otimes2}$ 下，使 (6) 成立。后者的结论与余项的符号仍是两件事，尚未保证该页 (4) 非负。

## 角图与桥的两个读数

置 $z=(X+\mathrm i Z)/\sqrt2$，令
$$
       T_x=\frac1m\sum_j\eta_\ell(x-j/R)z_j^2,\qquad
       D_x=\operatorname{Re} T_x=\frac1m\sum_j\eta_\ell(x-j/R)d_j.
$$
帽号为给定 $r$ 后的圆周平均。以 $\nu_i^+$ 表取 $p=1$ 的概率。按[一访的切口](../traceaxis/active.md#一访的矩阵)，
$$
       \nu_i^+(D_x)=\frac{\widehat{T_x\bar z_i\bar z_f}}{2a_i}
                                         =M_{i,\ell}(x) .           \tag{2}
$$
确实 $\widehat{X_i X_f D_x}$ 只保留两枚磁腿位于同侧的复项。记
$$
          K(x,y)=\nu(D_xD_y),\qquad K_i(x,y)=\nu_i^+(D_xD_y).
$$
两枚 $D$ 的乘积在同时反号下不变，故 $K_i$ 不依赖 $p$。这两个核均来自未平滑的二点测度，且
$$
            K_i\ge K\ge0\quad\text{逐项成立},\qquad
                 K_i\succeq M_{i,\ell}\otimes M_{i,\ell}.          \tag{3}
$$
第一项在未平滑时就成立。事实上角积分在 $D_xD_y$ 中只保留相反荷的两项，在两个磁端中只保留相反荷。故差核逐项就是两个角差余弦的条件协方差，乘正的半径及窗因子。圆周 Ginibre 给符号。第二项是 $\nu_i^+$ 下的方差不等式。

用 $K_{i,s}$ 和 $K_s$ 表改用平滑半径 $s$。对非负固定光滑紧支 $v$ 有
$$
     \lim_{s\downarrow0}\limsup_R
            s\,\mathbb Q\!\int v(x)[K_{i,s}(x,x)-K_s(x,x)]dx=0 .
                                                                    \tag{4}
$$
事实上相减并去条件后，期望为
$$
        s\,\mathbb E\left[(X_f^2-\widehat{X_f^2})
                              \int v(x)D_{x,s}^2 dx\right].
$$
可在平方中扣任意确定均值。取格距极限再送 $s$，中心化积分乘 $s$ 在二阶均方逼近一个常数乘平面总迹 $(P_X+P_Z)(v)$，由[局部平方](../thickness/recovery.md#局部平方)。而总迹可以用 $r$ 的函数在同一次序下二阶均方逼近，见[平面半径确定的和](../plateau/circle.md#共同半径下的有限套对比)，也可直接用[两块条件方差消失](../thickness/square.md#总平方半径为一时)。这就给出 (4)，因 $X_f^2-\widehat{X_f^2}$ 与这样的函数正交，二阶范数有界。

## 在一访取点下的二荷核

以下写 $d=\ell+|x-y|$，$x,y$ 在固定紧区，$0<\ell\le1$。有
$$
      \boxed{\qquad
          \limsup_R\mathbb Q[M_{i,\ell}(x)K(x,y)^2]
                     \lesssim \ell^{-4}(\ell/d)^{5/3}.
         \qquad}                                                    \tag{5}
$$
说明这个幂次。置
$$
 \begin{aligned}
       H&=\widehat{T_x\bar z_f^2},\qquad
       A=\widehat{T_x\overline{T_y}}=2K(x,y),\\
       U&=\widehat{|T_x|^2|T_y|^2},\qquad
       B=\widehat{T_x^2\overline{T_y}^{\,2}},\qquad
       E=\widehat{T_x\overline{T_y}|T_x|^2|T_y|^2}.
 \end{aligned}
$$
这些数都非负。由 (2)，(5) 左侧在取限前是 $\mathbb E[H A^2]/8$。用[双角及余弦比较 (3)](../plateau/circle.md#双角公式)有 $A^4\le BU,\ AU\le E$，故
$$
       \mathbb E[HA^2]\le
                  (\mathbb E[HA]\,\mathbb E[HE]\,\mathbb E[HB])^{1/3}.
$$
对 $J=A,E,B$，记 $J^\circ$ 是对应的角平均以内的单项式。再用一次[双角 Cauchy](../elliptic/forecast/gram.md#两份角度)，在所有正窗和半径权展开后逐项比较，求和时和去条件时各用 Cauchy，得
$$
       \mathbb E[HJ]\le
            \left(\mathbb E[T_x\bar z_f^2 J^\circ]\,
                  \mathbb E[T_x\bar z_f^2\overline{J^\circ}]
             \right)^{1/2}.
$$
每一项均可在原图上先取格距极限。由[联合纯张量矩](../frequency/residual.md#等式)，按独立复高斯磁腿收缩。两根外窗线各只付常数，内线各付 $C/\ell$，在 $x,y$ 的两座窗之间的线可改付 $C/d$。这在 $d\asymp\ell$ 时只须取全部内线按 $\ell$ 放缩。缩放后各处至多两根腿，图为路径或圈，积分有限，由 $G^2$ 的局部可积性依次用 Cauchy 即得。

* 对 $A$，两个方向都有两根内线。正向两根都要跨窗，反向可以都留在本窗。
* 对 $E$，两个方向都有六根内线，正向至少两根跨窗。
* 对 $B$，两个方向都有四根内线。正向四根都要跨窗，反向仍至少两根跨窗。

因此上述三个期望的上极限依次至多为
$C\ell^{-2}(\ell/d),\ C\ell^{-6}(\ell/d),\ C\ell^{-4}(\ell/d)^3$。代入得 (5)。固定平滑尺度后可用稍大正窗的固定高矩控制积分，故允许在紧区内对位置积分使用同一上极限。

## 盒内平方和

下文省略 $M_{i,\ell}$ 的下标，只在此节将其记为 $M(x)$。取覆盖 $V$ 的一批边长 $s=L_0\ell$ 的等距不交半开格盒 $B$，$L_0\ge2$ 固定，$\ell$ 充分小。用 $w(x)=\min(1,\ell M(x))$，记 $J_B=\int_B w M$。由 (3)，
$$
           \sum_B J_B^2\le
                    \sum_B\int_{B^2}w(x)w(y)K_i(x,y)\,dx\,dy .      \tag{6}
$$
将 $K_i$ 换成 $K$，在 $\mathbb Q$ 平均后付 $o(s^2)$，先格距后 $\ell$，固定 $L_0$。确实差在未平滑时非负，故误差至多是这份差测度在稍大紧区内、距离 $C s$ 以内的质量。用在原点附近有正下界的另一份近似单位，在 $C' s$ 上卷积两次后乘 $C''s^3$ 覆盖该质量，代入 (4)。

对剩余项在 $\mathbb Q$ 及位置积分上用 Cauchy。第一份平方因子由 (5) 给出
$$
        \limsup_R\mathbb Q\sum_B\int_{B^2}
                           w(x)K(x,y)^2dx\,dy
                   \lesssim \ell^{-3}\ell^{5/3}s^{4/3}
                    =(s/\ell)^{4/3}.
$$
第二份平方因子为
$$
        \limsup_R\mathbb Q\sum_B\int_{B^2}
                          w(x)w(y)^2dx\,dy\lesssim\ell^2s^2 .
$$
事实上用 $w^2\le w\le\ell M$，只余 $\ell^2$ 乘各盒内的 $M$ 质量平方和。按条件 Jensen 换为实际单桥，再稍微放大各盒。由[分块卷积](../traceaxis/color.md#一份公共的底层测度)，积分掉 $r,i$ 即是原图普通 $f,f$ 桥。其二访在紧区的极限密度至多 $C G(x-y)$，见[两次切口](../nullcone/bridge.md#参考积分)，故所余和至多 $Cs^2$。总计
$$
        \limsup_{\ell\downarrow0}\limsup_R
                  s^{-2}\mathbb Q\sum_B J_B^2\lesssim L_0^{-1/3}.    \tag{7}
$$
这里常数与 $L_0$ 无关。

给定 $r,i$，记 $p_B$ 为单条实际桥命中盒 $B$ 的固定倍数放大以后的条件概率，放大量足够覆盖 $\eta_\ell$ 所及的邻域。由[真实硬命中上界](../steep/capacity.md#硬命中)，
$$
                \limsup_R\mathbb Q\sum_B p_B\lesssim s^{-2}.
$$
确实每座盒至多付 $Cs$，用 $G*f$ 乘盒外同尺度截断作能量延拓即可。在可积二荷牛顿纪录上也可直接用该页的预测证明，只需平滑磁窗二点收敛和分离的反射测试，前者由 W 平台给出。此处先固定盒再取极限。

取 $0<\delta<1$。在 $p_B<\delta$ 的盒内，条件 Cauchy 给 $M(x)^2\le\delta\,\mathbb E[L_\ell(x)^2\mid r,i]$。故这些盒上的 $J_B$ 总和的均值上极限至多 $C\delta$，仍用二访。其余盒用 Cauchy 和 (7)，得
$$
           \limsup_{\ell\downarrow0}\limsup_R\mathbb Q\int_V wM
                        \lesssim \delta+\delta^{-1/2}L_0^{-1/6}.
$$
先送 $L_0$，再送 $\delta$，得左端为零。由[单桥局部高矩 (4)](../nullcone/bridge.md#允许随路径分配占用)及条件 Jensen，$\ell^2\mathbb Q\int_V M^3$ 的上极限有界。也可直接用三访的逐次牛顿上界，将三点放在同一 $O(\ell)$ 盒内，两根内线各付 $C/\ell$。在 $\ell M>A>1$ 上因而至多损失 $C/A$ 的 $\ell M^2$ 积分，其余至多为 $A wM$。这就证明 (1)。

## 两份给定根点的混合收缩

先在 $\mathbb Q$ 下各取一份基准 $d^0$ 和 $p=1$ 的 $d^+$，给定 $r,i$ 将它们单调耦合。确实 $\nu$ 为一维加一维分拆，满足格条件，$a_i^+$ 随 $d$ 不减，故 $\nu_i^+$ 支配 $\nu$。可以用同一组均匀数作逐点条件分位取样。给定各自其余坐标后，先由格条件，再用不减似然比，得到每步的次序。在固定有限图与固定 $r$ 内，以各坐标的对称弧正弦先验为基，基准密度正且有界，偏置的密度在内区正且有界。为避免偏置密度在端面退化，也可先将偏置因子加正常数、取到平稳后让它降到零。全体联合律可在有限图紧集上取聚点，两个边缘和次序仍保留。再按 $r,i$ 作条件分解即可。

令 $D^0,D^+$ 为相应的定标实差测度，定标用 $1/m$。写 $D^+=D^0+J$，则 $J\ge0$，$\mathbb E[J\mid r,i]=M_i$。对负向偏置取同时反号，两份混合即可实现任意 $p$，此时 $\mathbb E[|J|\mid r,i]=M_i$。独立抽取两套这样的耦合，以上标 $1,2$ 区分。对固定有界光滑紧支窗 $v$，
$$
          \lim_{\ell\downarrow0}\limsup_R
              \mathbb Q\,\mathbb E\left|
                    \ell\int v(x)D^1_\ell(x)D^2_\ell(x)\,dx\right|=0,
                                                                    \tag{8}
$$
这里 $D^j$ 为偏置后的两份读数，$\mathbb Q\,\mathbb E$ 指将新变量也积分。

* 两份 $J$ 相乘时，先取绝对值，独立性和 (1) 即够。
* 两份基准相乘时，用[共用半径的交叉上界 (2)](../plateau/circle.md#结论)，再把 $\sum_i f_i a_i$ 的密度用 Cauchy 支付。它的二阶矩有界，由磁窗四阶矩和条件 Jensen 得到。
* 一份基准和另一份 $J$ 相乘时，给定 $r,i,J$，该项二阶矩至多为 $C_v\ell^2\|K\|_{\rm HS}\int_V J_\ell^2$，取紧盒 $V$ 覆盖 $v$ 支撑，$K$ 限制到 $V$。由[同一页 (1)](../plateau/circle.md#结论)及上述换律，$\limsup_R\mathbb Q[\ell\|K\|_{\rm HS}]\lesssim\ell^{1/3}$。另一方面
$$
       \limsup_R\mathbb Q\,\mathbb E\int_V |J_\ell|\lesssim1,\qquad
       \limsup_R\mathbb Q\,\mathbb E\int_V |J_\ell|^k\lesssim_k\ell^{-k}
                       \quad(k\ge2).
$$
第一项用单桥一访。第二项分别估两边的实差，基准用上述密度，偏置用 $X_f^2$ 或 $Z_f^2$ 换律，取格距极限后用牛顿二次场的缩放和高矩即可。插值得 $\limsup_R\ell\,\mathbb Q\,\mathbb E\int_V J_\ell^2\lesssim_k \ell^{-1/(k-1)}$。开平方后对两份因子用 Cauchy，取 $k>4$ 即趋零。

这证明了 (8)。任取基准双份律与偏置双份律的共同极限。两份偏置读数各自的边缘都关于原实差极限绝对连续，因上一段所用换律有二阶密度界。它们的平方提取同为给定平面半径所确定的 $T$，此处在作提取时再除以 $\alpha$。具体地，用同一份 $r$ 的逼近读数，在各自的偏置下按二阶密度界与 Hölder 传递未偏置的误差。原来的固定高矩来自磁窗高矩、张量窗高矩及条件 Jensen，故可按格距、平滑半径的次序取限。也可先按 $r$ 取基准条件均值逼近，再把两份样本的误差分别计算。

将基准双份律与偏置双份律取正权混合后归一化。由 (8) 和基准双份的相同混合收缩零值，在这份混合律下，仍有[同步页 (5)](sync.md#三维中的逼近与符号障碍)所需的三个平方提取式。可按二进半径取平均再选几乎处处收敛子列，因一次均值误差已足够。对该混合律用同一小斜率逼近，就能在两份律下同时逼近 $T(v)$。又 $\mathbb Q$ 的 $r$ 边缘对 $\mu$ 有二阶密度界，所以基准的逼近也可以在这个 $r$ 边缘下按一次均值使用。这使同步页 (6) 中的积分绝对值随所选误差趋零。此处没有把两份独立偏置当作单一物理图上的两条指定桥。
