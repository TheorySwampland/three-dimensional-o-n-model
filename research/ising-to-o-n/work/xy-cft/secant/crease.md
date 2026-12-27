# 强源球面沿赤道删缝的应力接触项

**研究推导，待复核。** 三维最近邻自由 XY 任一伸缩不动磁聚点 $P$。用[三球面压强](../hitting/sphere.md)的单位球面 $S^3$、体积 $V$、第一色场 $\widehat X$、磁维数 $h=\Delta$，记
$$
          d=3-h,\qquad \nu=1/d,\qquad m=T^\nu .
$$
取 $x=(x_0,x_1,x_2,x_3)$，实时间零的 $S^2$ 为 $x_0=0$。$U$ 为第一色实非负球面源，$\xi_U$ 为其[归一上半球制备](../selection/prepare.md)，$M_U(n)$ 为整球加源的点均值，$n$ 在 $S^2$ 上。以下源对 $x_0$ 反射对称。$\mathsf T_{00}$ 为[物理真应力](../pairsector/conformal.md#物理真应力及其局部域)的球柱时间时间分量，欧氏插入为负的法向法向分量。

## 结论

令 $z=x_1$，$r$ 在 $(0,\pi)$ 的任一紧子区间，取
$$
 \begin{aligned}
       \lambda(z)&=\frac{\sin r}{1+\cos r\,z},\qquad
                       a_0=\lambda(0)^d,\qquad q_0=T a_0,\\
          s&=m^{-\alpha},\qquad 9/10<\alpha<1,\\
       a(x)&=a_0+\chi\!\left(\frac{\sqrt{x_0^2+z^2}}s\right)
                                   [\lambda(z)^d-a_0],\\
       q_\epsilon(x)&=T a(x)\,\mathbf1_{\{|x_0|>\epsilon b(x)\}} .
 \end{aligned}
$$
$\chi$ 固定光滑，在 $[0,1/2]$ 等于一，$[1,\infty)$ 上为零，取值在 $[0,1]$。$b$ 是有共同正下界及 Lipschitz 上界且有界的正函数，例如 $b=\lambda^{-1}$。记
$$
       A_\pm=A_{\{\pm z>0\}},\qquad
              B_\pm=2\pi\int_{S^2}(\pm z)_+ X_0(n)\,dn ,
$$
$X_0$ 表赤道上的磁迹。对 $A_\pm$ 用[一侧应力 (2)](../selection/charge.md#结论)，均匀源 $q_0$ 无缝时用该文 (3) 及[球面总能量 (1)](../hitting/hemisphere.md#结论)的有限数值。

取任意固定 $k>0$，令 $0<\epsilon\le T^{-M}$，$M$ 充分大。则分别对 $C=A_++A_-$ 和 $C=q_0(B_++B_-)$ 都有
$$
       \boxed{\quad
       | C[\xi_{q_\epsilon}]- C[\xi_{q_0}] |
                    \le C_k(T^{-k}+m^{9-10\alpha})=o(1).
               \quad}                                               \tag{1}
$$
这是两面平均才能取得的精度。允许两面**不**采用反射相同的缝宽。以下先把接触项精确取出，再对整球有正下界的源做局部化。没有将应力简单读成对薄缝绝对可积的普通局部随机变量。

## 应力和一枚磁腿

在欧氏 $\mathbb R^3$ 取
$\mathcal T(0)=-T^E_{00}(0)$，$e_0$ 为规定的法向轴。对可积有界非负第一色源 $f$，$\|f\|_\infty\le C$，置
$$
        Z(f)=E e^{X(f)},\quad
        H_u(f)=
          \frac{\langle\mathcal T(0)
                     e^{X(f\mathbf1_{|y|>u})}\rangle}{Z(f)} ,
                  \qquad 0<u\le 1.
$$
$\mathfrak m_f(0)$ 为整份源下的点均值。存在固定二次球谐
$Q(\omega)=c_P(\omega_0^2-1/3)$ 与 $\eta>0$，使
$$
    H_u(f)-H_v(f)
       =\mathfrak m_f(0)
           \int_{u<|y|<v}\frac{Q(y/|y|)}{|y|^3}f(y)\,dy
                            +O(v^\eta),\qquad 0<u<v\le1 .            \tag{2}
$$
此处 $c_P$ 只表应力三点的系数。上盖不依赖 $\|f\|_1$，不要求 $f$ 在孔内连续。

这是[维三插入的环展开 (4)、(5)](../hitting/marginal.md#有界局部源下的单点有限部)在扣去角平均以前的张量版本。说明所需改变。[真应力](../oddgain/fixed.md#真应力)是维三内部单态的无迹对称二阶初级，有[真实球面代表](../oddgain/fixed.md#有限带在真球上的矩)。$\mathcal T(0)X(y)$ 向能量 $h$ 的投影就是
$$
                        |y|^{-3}Q(y/|y|)\,X(0) .
$$
确实对两个实色按内部对称性只有同色，尺度给 $-3$ 次，绕 $y$ 的旋转和无迹性给 $Q$ 的形式。其余奇层有正谱隙，故对 $r<|y|<2r$ 的源腿 $Y=X(f\mathbf1_{\rm 环})$，把应力与磁点分别用半径 $r$ 和 $2r$ 的球面代表读取，则对半径 $l\ge8r$ 以外的条件投影有
$$
        \|P_l(\mathcal T_r Y-b_r X_{2r})\|_2
                 \le C r^\eta l^{-h-\eta},\qquad
           b_r=\int_{r<|y|<2r}|y|^{-3}Q(\widehat y) f(y)\,dy .
$$
这由[单磁腿环投影](../hitting/marginal.md#有界局部源下的单点有限部)同一缩放给出，单位间距双腿在较大球上的范数只需固定能带。环内增加第二枚源腿所付仍为 $O(r^{3-2h})$。将外源在 $l=8r,16r,\ldots,1$ 逐层展开，扣去最低层后第 $l$ 档至多 $C r^\eta l^{3-2h-\eta}$，末项至多 $C r^\eta$，取 $\eta<\min(1,3-2h)$。恢复 $b_r$ 乘完整点均值只另付 $O(r^{3-2h})$。这些步骤只用有界源、固定比例的局部分离及 $|b_r|\le C$。允许最末一层只取部分径向厚度，故二进相加即得 (2)。

当 $f$ 在单位球上还满足共同的 Lipschitz 界时，因 $\int Q=0$，有
$$
       H(f)=\lim_{u\downarrow0}H_u(f),\qquad
                     |H(f)-H_u(f)|\le C u^\eta .                   \tag{3}
$$
$H(f)$ 一致有界，径向 $f$ 时依旋转不变及应力无迹性恒为零。若 $f,g$ 在 $B_R$ 相同且其中有正下界，$R\ge2$，则
$$
        |H(f)-H(g)|+|\mathfrak m_f(0)-\mathfrak m_g(0)|
                                             \le C e^{-c R}.        \tag{4}
$$
具体用[正场壳之外的源 (6)](../hitting/marginal.md#正场壳之外的源)，$H_u$ 只用应力在删孔律下的 $L^{4/3}$ 界 $C u^{-3}$。它由该文同一局部估计和真空二阶代表给出。外源只要在离原点固定倍数的壳内有正下界，删内孔不影响截断误差。取 $u=e^{-c' R}$ 后以 (3) 补回即可。点磁化用[源的截断 (5)](../hitting/sphere.md#无穷远的源可以先截住)。

## 用实际缝宽取极限

逐个 $n\in S^2$，取原点到 $n$ 的立体图 $p_n$，拉回球面度量为 $w(x)^2 dx^2$，
$w(x)=(1+|x|^2/4)^{-1}$，令第一轴保持 $e_0$，故
$(p_n(x))_0=w(x)x_0$。用场尺度 $y=m x$，设
$$
 \begin{aligned}
        f(y)&=w(y/m)^d a(p_n(y/m)),\\
        f_\epsilon(y)&=f(y)\,
                \mathbf1_{\{|y_0|>\delta\, b(p_n(y/m))/w(y/m)\}},
                           \qquad \delta=m\epsilon .
 \end{aligned}
$$
$f$ 有共同的有界及单位球 Lipschitz 上盖，因 $\|\nabla a\|_\infty\le C$。$f_\epsilon$ 在半径 $c\delta$ 内为零。记 $H_0(f_\epsilon)$ 为 $u<c\delta$ 时的共同值。

有精确点值
$$
      \langle\mathsf T_{00}(0,n)\rangle_{\xi_{q_\epsilon}}
                  =m^3 H_0(f_\epsilon),\qquad
           M_{q_\epsilon}(n)=m^h\mathfrak m_{f_\epsilon}(0).
                                                                    \tag{5}
$$
第二式是球面换单位。第一式用[物理真应力的磁限制](../pairsector/conformal.md#物理真应力及其局部域)、[球面磁点和实际点值](../copy/magnet.md#正径向隙是普通磁矩)。具体地，赤道真缝使两侧源态各留一段严格正径向时间，故对它们作磁多项式逼近可在任意固定 $D$ 图中进行。磁词内部先用互离磁点逼近。应力插入与这些词的配对按[完整欧氏换序](../copy/euclidean.md#结论)及[同时插入](../oddgain/fixed.md#有限带在真球上的矩)读取，时零法向的物理分量是 $-T^E_{00}$。在立体图上，插入点的微分为正交，其他磁腿按体源的 $d$ 次权传递。再放大 $m$，得 (5) 的因子。对于固定缝，欧氏配对本身也可先用半径 $c\delta/2$ 的代表进行，普通二阶逼近足够。这里不需要对 $\epsilon$ 作共同的径向高矩估计。

令
$$
             C_*=\int_{S^2}Q(\omega)\log|\omega_0|\,d\omega .
$$
则某固定 $\beta>0$ 下有
$$
 \boxed{\begin{aligned}
        H_0(f_\epsilon)
                  &=H(f)+ C_* f(0)\mathfrak m_f(0)
                                                  +O(m^C\delta^\beta),\\
          \mathfrak m_{f_\epsilon}(0)
                  &=\mathfrak m_f(0)+O(m^C\delta^\beta).
 \end{aligned}}                                                     \tag{6}
$$
其中第一项 $H(f)$ 是**圆孔**的极限，不能直接把 $H_0(f_\epsilon)$ 换成它。以下可令 $m^2\delta\le1$。

为证 (6)，先记 $g=f-f_\epsilon$，
$$
             p=\|g\|_1\le C m^3\epsilon=C m^2\delta .
$$
换回三球面时额外密度至多为 $C m^3|x+n|^{-2h}$，在 $|x_0|<C\epsilon$ 内按各球面层积分，因 $2h<2$ 得此界。用[正场点响应](../../lee/response.md#正场与分离源)上盖为同零场二点的卷积，在 $|y|<p^{1/3}$ 用 $g$ 有界，其外用一阶积分得点均值差至多 $C p^{1-2h/3}$。两个完整配分对数之差也至多 $C p$，删去同一小球后仍然如此。

对任一中间有界非负源 $k$，有
$\mathbb E_k X(g)^4\le C p$。确实保持一枚 $g$ 腿，其余三枚由指数正项和点均值上界控制，具体
$$
       \mathbb E_k X(g)^4\le 6\mathbb E_k[X(g)e^{X(g)}]
                         \le C \int g .
$$
用到加一份 $g$ 后的配分比至多 $e^{Cp}$。这对截去小球的 $g$ 亦同。因此在
$H_v(f)$ 和 $H_v(f_\epsilon)$ 的分子分母间沿直线积分，以距原点 $v$ 外的源作中间律，按 (4) 所引 $L^{4/3}$ 估计得到
$$
                  |H_v(f_\epsilon)-H_v(f)|\le C v^{-3} p^{1/4}.
$$
此处若 $p$ 在固定有界区间内大于一也只须相应改变常数。

取 $v=\delta^{1/48}$，在 $u<c\delta$ 和 $v$ 间用 (2)。被积的 $f_\epsilon$ 中把 $f$ 换成 $f(0)$ 付 $O(v)$。将删带条件换成 $|y_0|>\delta b(n)$ 也只付 $O(v)$。事实上所用半宽与该数之比为 $1+O(v)$，按每条射线的对数积分即可。于是积分的主项为
$$
   f(0)\int_{S^2} Q(\omega)
            \left[\log\frac{v|\omega_0|}{\delta b(n)}\right]_+
                                          d\omega
                        = f(0)C_*+O(\delta/v).
$$
最后一步先不截负部，常值项因 $\int Q=0$ 抵消。被截角带上负部的绝对积分用
$\int_0^a\log(a/x)\,dx=a$。合并 (3) 和上面各个小量，便得 (6)，可取任意
$\beta<\min(1/8,\eta/48)$。这也说明 $C_*$ 不依赖局部缝宽的倍率。

## 由均匀源确定接触项

有
$$
                                C_*=h/3 .                            \tag{7}
$$
取任一固定正强度 $q_0$，令 $a$ 恒为 $a_0$，$b=1$。$f$ 为径向，故 $H(f)=0$。令 $\epsilon\downarrow0$ 时，均匀删缝向量在 $D$ 的一阶图上收敛到 $\xi_{q_0}$。确实按[整体能量的右导数](../hitting/hemisphere.md#整份能量)，只须把积分上端 $0$ 换成 $u_\epsilon=-\operatorname{arctanh}\epsilon$，边端的 $Y_0$ 换成
$\operatorname{sech}^d(u_\epsilon)Y_{u_\epsilon}$。这些乘上源指数后在二阶中仍收敛，因柱面磁迹在各固定阶普通矩下连续，固定强度时指数矩共同有界。

因此 (5)、(6) 左边的应力期望按[球面积分的规范](../selection/charge.md#换成球帽)及旋转对称性趋于 $\langle D\rangle_{\xi_{q_0}}/(4\pi)$。按[均匀半球 (1)](../hitting/hemisphere.md#结论)它等于
$$
             \frac h3 q_0\,\frac{F'(q_0)}V
                        =\frac h3 q_0 M_{q_0}(n).
$$
而 (6) 给出的极限恰为 $C_* q_0 M_{q_0}(n)$。因正源点均值严格正，得到 (7)。该论证只在真正有缝的向量上用了逐点应力公式，识别均匀无缝极限时只用了整体能量。

## 只在单位场的一个局部球中微分

置 $R=m s$。用 (4)，可以在 (6) 右侧对 $H(f)$ 和 $\mathfrak m_f(0)$ 同时把源截到 $|y|\le c R$，只付 $C e^{-c'R}$。这里 $c>0$ 取充分小的固定数。所有局部源及其关于 $z=0$ 反射的源在这个球上有共同正下界。

以下对 $J(f)=H(f)$ 及 $\mathfrak m_f(0)$ 都用
$$
         \sup_{|\tau|\le c_1}
          \left|\partial_\tau^j J(f_0+\tau p_1)\right|
                        \le C_j(1+R)^{3j},\qquad j=0,1,2.            \tag{8}
$$
$f_0$ 是 $a_0 w(y/m)^d$ 的同一截断，$p_1$ 也支于该球，在球内有共同的绝对值和 Lipschitz 上盖。$c_1$ 足够小保证所用局部源非负。

对点均值，(8) 是[任意固定次普通矩 (6)](../hitting/sphere.md#在曲率零处的全部阶)的证明，每枚腿的 $\|p_1\|_1+\|p_1\|_\infty$ 至多 $C(1+R)^3$。在 $H_v$ 上作同一估计，对于任意固定 $j$，代价另乘 $C_j v^{-3}$。确实从带孔倾斜律中读应力，其 $L^{4/3}$ 上界已经给出，额外 $j$ 枚方向的 $4j$ 次矩根各至多 $C_j(1+R)^3$，分母微分同样逐腿计费。对于 $H_v-H_{2v}$，零阶由 (3) 另乘的是 $C v^\eta$。用[有限差分插值](../hitting/marginal.md#局部导数和全阶展开)，在 $j=1,2$ 时选固定整数 $k>2j(3+\eta)/\eta$，步长
$$
                   c_k(1+R)^{-3}v^{(3+\eta)/k}.
$$
靠端点时取向内的单侧表。$j$ 阶导数上盖即为 $C_k(1+R)^{3j}v^{\eta/2}$，沿二进 $v$ 相加得到 (8)。因此同样的界还适用于 $J(f)=f(0)\mathfrak m_f(0)$。

## 用两只半球消去一次项

把球面 $z$ 的符号反射记为 $\mathcal R$。对 $|n_1|\ge2s$，截到 $|y|\le c R$ 后，$f$ 和反射源都等于 $f_0$。对 $|n_1|<2s$，在同一张立体图中分别拉回 $a$ 和 $a\circ\mathcal R$。两份截后源恰为
$$
                     f_0+s^2p_2\ \pm\ s p_1,
$$
两方向满足 (8) 的同一上盖。事实上 $\lambda(z)^d$ 的奇部为 $O(z)$、偶部减常数为 $O(z^2)$。乘上共同径向截断后，球面导数各至多 $O(1),O(s)$，改到 $m$ 单位并分别除以 $s,s^2$，导数至多 $C/(m s)+C/m$。这里的奇部和偶部针对两个源，不要求固定 $n$ 的局部坐标原点本身落在反射面上。

于是对三种 $J$，两个读数之和减两倍基值，在此窄邻域至多付
$$
                    C s^2(1+R)^6
$$
及上述截断误差。此处先用二阶导数穿过奇部，再用一阶导数扣偶部，二阶导数的证明允许基值带 $s^2p_2$。$\mathcal R$ 保持时间方向，故 $Q$、$H$ 的读数都按上述方向换元，$C_*$ 不变。真正有缝的读数在上一节以前均已用 (6) 处理，故不用两份缝的局部轮廓相同。

最后 (5) 中应力权为 $2\pi|n_1|$，磁项权为 $2\pi q_0|n_1|$。两式恢复 $m$ 的总幂次均为三，因 $q_0 m^h=a_0 m^3$。$|n_1|<2s$ 的带在该绝对值权下质量为 $O(s^2)$。两项各自的误差因而均至多
$$
          C\left[m^C\delta^\beta+
                    m^3 e^{-cR} +m^3 s^4(1+R)^6\right].
$$
前两项可取 $O_k(T^{-k})$，后一项为 $O(m^{9-10\alpha})$，证得 (1)。

## 回到球帽

取 $0.999<\alpha<1$，应用[局部化的有缝态 (1)](../hitting/localize.md)及[同一半球参考态 (1)、(2)](../selection/reference.md)。用该处的缝函数 $b=\lambda^{-1}$ 和足够大的 $M$。有缝态的 $\Delta S$ 对两种互补半球相同，故两侧取平均。将 (1) 用于该平均中的 $A_\pm-q_0 B_\pm$，得到某个固定 $\zeta>0$ 下
$$
   \boxed{\begin{aligned}
           d_T(r)&=F(q_0)-\rho^{-1}q_0 F'(q_0)+O(T^{-\zeta})\\
                 &=-\tfrac23 V B_P T^\nu\sin r+\mathcal F(P)
                                                   +O(T^{-\zeta}).
   \end{aligned}}                                                    \tag{9}
$$
这里 $d_T$ 按[纬圈定义 (1)](latitude.md#结论)，第二行用[半球的有限部 (2)](../hitting/hemisphere.md#结论)和 $q_0^\nu=T^\nu\sin r$，必要时减小 $\zeta$。上盖在固定紧内半径段共同。

代入[实际回路 (2)](latitude.md#结论)，对该文任一固定纬圈路线及光滑紧支半径权有
$$
      \boxed{\qquad
         \lim_{j\to\infty}
            \int\eta(r)\mathcal M_{h_j}^{\xi_T}(\theta,r)\,dr
            =2\big[m(P)+\mathcal F(P)\big]\int\eta(r)\,dr
                                                +O_\eta(T^{-\zeta}).
             \qquad}                                                \tag{10}
$$
导数通过分部积分使用，三项的 $T^\nu$ 系数精确抵消。因而要得到 $m(P)=-\mathcal F(P)$，还须证明强场下先完成全部缩角后的整圈极限为零。每一只固定角上的初表上盖仅提供一个方向。
