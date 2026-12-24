# 两条同向真实臂在一个小盒内的二次时间

**研究推导，待复核。** 沿用[一条普通桥的二次时间](../replica/hit.md)的三维最近邻、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$ 的平移不变态，假设 $\limsup Rg_R>0$。于是 $g_R\asymp R^{-1}$，全部大半径可取作[可积二荷纪录](../plateau/drift.md#全部充分大的半径可用)。记 $b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle$，$z=s^1+\mathrm i s^2$。先取热力学极限。

## 结论

给大二进 $t$、$R\ge 32t$，$P$ 为支在 $Q_{t/100}$ 的格点概率，允许真点，$U=v_R$ 为[正壳](prefix.md)。取同图两条指定 $P\to U$ 臂的未归一测度 $\Pi$，规范为
$\int d\Pi=\langle z_P^2\bar z_U^2\rangle/2$，各自的实际时间记为 $T_i^1,T_i^2$。设 $t\le|i|_\infty\le 2t$，$d=1\vee|i-j|_\infty\le t/100$。则
$$
      \boxed{\begin{aligned}
               \int T_i^1\,d\Pi&\lesssim b_t,\\
               \int T_i^1T_j^1\,d\Pi&\lesssim b_d^2\,d/t,\\
               \int T_i^1T_j^2\,d\Pi&\lesssim b_d^2\,(d/t)^2 .
             \end{aligned}}                                         \tag{1}
$$
两桥的起点和终点可以隔任意多层。第二行保留另一臂与该臂的真实相互作用。第三行在两个标记很接近时比第二行更小。这里不把二臂质量除掉。

以下取 $P'=\sqrt t\,P,\ U'=U/\sqrt t$，对 $\Pi$ 不造成变化。置 $K=\langle z_i^2\bar z_j^2\rangle$。当 $i\ne j$ 时，$K\asymp b_d^2$，且 $G_{ij}=\langle z_i\bar z_j\rangle\asymp1/d$，由分离核和有限距离下的正性。取
$$
                  \xi=e_1+\mathrm i e_2,\qquad
                  \eta=e_1-\mathrm i e_2,\qquad
                  \omega=e_1+\mathrm i e_3 .
$$
所有内积均复双线性。使用[对称矩阵切口](../tensor/cut.md#原格点恒等式)时，普通磁腿若写成 $a\cdot s$ 而非 $\sqrt2\,a\cdot s$，每枚另付 $1/\sqrt2$。本页只需固定常数。

## 一次时间和同点

取 $\omega'=e_1-\mathrm i e_3$，令
$$
        Z=(\omega\cdot s_{P'})+(\omega'\cdot s_{U'}),\qquad
           F_j(v)=(-\mathrm i)^j\langle z_i^j e^{-\mathrm i v Z}\rangle,
                           \qquad 0\le j\le2 .
$$
给 $\xi$ 方向加非负位置源并连续作两次偏导，属于[共同纵轴上的实稳定逼近](../replica/hit.md#三个共用纵向的零方向)。$F_j$ 在零点的重数恰为 $j$，因 $\xi$ 自乘零，与两种窗方向内积均为一，次数 $j$ 的首项系数符号为 $(-1)^j$ 且非零。于是
$$
         |[v^4]F_2|\le |[v^2]F_2|\,|[v^2]F_0| .                    \tag{2}
$$
具体地，在有限图实稳定逼近上相同的零点重数由平面总荷及首项收敛保证。相邻两项的比值 $F_{j+1}/F_j$ 是上半平面上虚部非正的对数方向导数，故在正实轴的零点与极点交错。零处由重数增加先出现一个零点，约去公因子后首个正奇点为极点。去掉 $v^j$ 后按倒数平方降序排列，每个正根的倒数平方在增加固定腿以后不增。多项式的奇偶性和常数项归一给次项系数比较，连续两次即得 (2)，再取限即可。参见[两侧交错](../replica/mirror.md#只有有限个根可以例外)。

$|[v^2]F_0|\lesssim V(P',U')\lesssim1$。另有
$$
       |[v^2]F_2|
               \lesssim \langle z_i^2\bar z_{P'+U'}^2\rangle
               \lesssim b_t .
$$
第一步因两源标签都要接到 $i$。第二步逐位置用[一个近端和一个远端 (3)](../twoplane/regular.md#结论)。$P',P'$ 给 $Ct g_t b_t$，$P',U'$ 给 $CR g_R b_t$，$U',U'$ 给 $C(R^2/t)g_R b_R$，末项由 $Rb_R\lesssim t b_t$。所有低阶项的正配对系数非负。$[v^4]F_2$ 中两枚 $P'$、两枚 $U'$ 取指定同向两桥，其中在第一条用 $i$ 切一次，颜色因子有固定正下界。故其质量给出 (1) 第一行。$i=j$ 的第二行由 $T_i^1\le1$ 及 $b_t\lesssim 1/t$。第三行由[钉点时间比较 (1)](pin.md#钉住一个自旋给出的最优共同访问界)及单桥的 $\int T_i\,d\mu_{P,U}\lesssim b_t$ 上控为 $C b_t^2\lesssim C/t^2$。

## 两个标记与不同尺度的同号窗

以下设 $i\ne j$，令 $H=P'+U'$。先证单桥的
$$
                    B(H,H)=\int T_iT_j\,d\mu_{H,H}
                                           \lesssim K\,d/t .        \tag{3}
$$
这里 $H,H$ 的普通二点本身可能很大。用[两窗多项式的降次 (1)–(2)](../replica/pencil.md#有限图的降次)，固定四枚标号为 $i$ 的两枚 $\xi$ 和 $j$ 的两枚 $\eta$，外窗 $H$ 和局部窗 $q$ 都用 $\omega$。取 $q$ 为[一条桥的局部窗](../replica/hit.md#一外腿和四外腿)，高度 $O(d^{-5/2})$。该文及[最高次上的真实单位](../replica/pencil.md#最高次上的真实单位)给
$$
              d_{4,0}\asymp K,\qquad d_{2,0}\lesssim K .
$$
有界 $d$ 可取任意非零固定格点窗，用有限位置的严格正性。还需
$$
                        d_{4,1}\lesssim K\sqrt{d/t}.                \tag{4}
$$
在最高次，把四枚固定标签全改成正荷，两种普通窗改成负荷，只损固定的颜色倍数。直接用[同号对数导数](../plateau/row.md)在固定反号源 $q+\sqrt{t/d}\,H$ 下将两个双荷组分开，
$$
      \frac{\langle z_i^2 z_j^2 \bar z_{q+\sqrt{t/d}H}^{\,4}\rangle}{4!}
         \le \prod_{x=i,j}
               \frac{\langle z_x^2\bar z_{q+\sqrt{t/d}H}^{\,2}\rangle}2
                        \lesssim b_d^2 .
$$
因此对所有倍率均有 (4)。单个双荷的 $q,q$ 项用[普通窗三点 (3)](../offdiagonal/window.md#把窗当作单腿)，$H,H$ 用一次时间的证明再乘 $t/d$，$q,H$ 项按远端三点 (3) 并对 $q$ 积分。$q$ 取在距 $i,j$ 均与 $d$ 可比处。代入两窗多项式的 (2) 后有 $d_{4,2}\lesssim K d/t$，再由该页 (1) 得 $d_{2,2}\lesssim K d/t$。按[两枚标记多项式 (3)](../replica/hit.md#三个共用纵向的零方向)，这正是 (3) 的一半。

## 将两种外端的方向只分开一个小角

先给未切到两枚标记的路留一个上界。由[带背景的六点三角 (2)](../../large-charge/labelexchange.md#三角不等式)有
$$
             J=\langle z_i^2\bar z_j^2 z_{P'}\bar z_{U'}\rangle
                                                        \lesssim K .\tag{5}
$$
确实该处的四点
$\langle z_i\bar z_j z_{P'}\bar z_{U'}\rangle\lesssim d^{-1}$
由普通逐对上界。三点 $H_{jU'}(i), H_{iP'}(j)$ 各至多 $C b_d/\sqrt t$，仍用[不同半径三点](../twoplane/regular.md#结论)。因 $G_{ij}\asymp1/d$，先对窗用 Cauchy 再平方得到 (5)。若用 $Y=\sqrt2 s^3$，$\langle z_i^2\bar z_j^2Y_{P'}Y_{U'}\rangle$ 只保留这两枚普通腿彼此直接接合的项，因而也至多为 $J$。

取 $\delta=d/(4t)$，置
$$
     \omega_\delta=e_1+\mathrm i\left[
          (1-\delta)e_3+\sqrt{2\delta-\delta^2}\,e_2\right],\qquad
                 Z_\delta=\omega\cdot s_{P'}+\omega_\delta\cdot s_{U'} .
$$
此时 $\omega\cdot\omega_\delta=\delta$，两种方向与 $\xi,\eta$ 的内积都在固定正区间。考虑实根逼近的偶函数
$$
             G(v)=\langle z_i^2\bar z_j^2
                                       e^{-\mathrm i v Z_\delta}\rangle .
$$
其常数项为 $K$。$v^2$ 项里两个普通端若互接，只可能分别属于 $P',U'$，此时多出 $\delta$，用 (5)。若各接一枚固定标签，保持位置和指定接法，把两个普通端都换成 $\omega$ 至多损失固定倍数，用 (3)。故 $|[v^2]G|\lesssim K\delta$。由实根性，$K|[v^4]G|\le |[v^2]G|^2/2$，于是
$$
                            |[v^4]G|\lesssim K\delta^2 .
$$
各指定接法均非负。取两枚 $P'$ 和两枚 $U'$ 作指定双桥，用[矩阵切口 (1)](../tensor/cut.md#原格点恒等式)分配两枚标记。若都在第一条桥上，则无论次序，矩阵积的颜色系数都在固定正区间，未标记的第二条另付一枚 $\delta$。若两条各有一枚标记，则两种颜色系数都在固定正区间，毋须付 $\delta$。故
$$
      \delta\int T_i^1T_j^1\,d\Pi
                  +\int T_i^1T_j^2\,d\Pi\lesssim K\delta^2 .
$$
这证明 (1)。检验经过切口而成的配对时，各切口的方向因子都是非负内积之积，所以保留指定桥不会破坏上界。

## 一条臂有可观时间时的独立命中

设 $D$ 是 $t\le |i|_\infty\le2t$ 内的格盒，直径至多 $t/100$，以下直径用最大范数。令
$$
       L_D=\sum_{i\in D} T_i^1,\qquad m_t=t^3 b_t,\qquad
       H_D=\sum_{i,j\in D} T_i^1 T_j^1\frac d t b_d^2 ,
       \qquad d=1\vee|i-j|_\infty .
$$
则
$$
          \boxed{\qquad
         \int L_D^2\,d\Pi\lesssim m_t^2,\qquad
         \int H_D\,d\Pi\lesssim t^6 b_t^4 .
              \qquad}                                               \tag{6}
$$
确实用 (1) 第二行对 $d$ 按二进层求和，第一项至多
$C t^3\sum_l l^3 (l/t)b_l^2$，第二项至多
$C t^3\sum_l l^3(l/t)^2 b_l^4$。取 $1<\rho<5/4$，以 $b_l\lesssim(t/l)^\rho b_t$ 代入即得。第一项中若增乘 $(t/d)^\sigma$，任意固定 $0<\sigma<2$ 仍有相同界，只需再取 $\rho<(4-\sigma)/2$。

再抽一条**独立**的[普通外窗桥](../replica/hit.md#结论)，该页取 $R=t,\ C=2$，归一为概率 $\nu$，其时间写作 $T_i'$。令
$$
                 I=\sum_{i\in D} T_i^1 T_i' .
$$
对任意 $\Pi$ 侧可测事件 $E$，有
$$
     \boxed{\quad
         (\Pi\otimes\nu)(E,\ I>0)
                    \gtrsim
                   \left(m_t^{-1}\int_E L_D\,d\Pi\right)^2 .
            \quad}                                                   \tag{7}
$$
在给定第一条臂后，一访给 $\int I\,d\nu\gtrsim b_t L_D$，二访给 $\int I^2\,d\nu\lesssim H_D$。故直接在乘积测度下对 $\mathbf1_E I$ 用 Cauchy 及 (6) 即得。特别当 $L_D\ge a m_t$ 在 $E$ 上成立时，右端可换成 $c a^2\Pi(E)^2$。按固定数目格盒覆盖，亦可用整层代 $D$，只要把命中放在其中一个小盒上。以上含一般事件的陈述可在固定 $t,R$ 后取有限偶周期读数的不等式极限，每一侧取同一子列即可。这里未将独立普通桥改为扣去已读时间以后剩余图上的桥。
