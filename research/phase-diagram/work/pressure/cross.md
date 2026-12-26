# 交换权下远处角增量与二次谐波的比

**研究推导，待复核。** 沿用[两种传输](../fieldpower/transfer.md)与[压力盒点数](../fieldpower/volume.md)。三维齐次偶周期图，$N\ge3$，逆温在正紧区间。这里在[同阶序列](../fieldpower/bridge.md#按实际导数选择访问)上工作，特别 $u=M^{1/5}\to0$，$h\asymp u^{11}$，$s=M/h\asymp u^{-6}$。在固定 $0<c<c_0$ 处用截断 $F=(m_i-cu)_+\wedge cu$，初始点为 $i$，交换一侧的概率为
$$
     d\nu=\frac2D T_{ij} w_j\,\partial_j F\,d\mathbb P,\qquad
              \mathbb P=P_i/P_i(1),\qquad D\asymp_c u^8 .
$$
对 $j$ 用计数测度。这里 $P_i$ 是[球面投影的前缀测度](../fieldpower/prefix.md#前缀测度)。$T_{ij}$ 是活动圆周的横向二点，$w_j=h\sum_d K_{jd}$，$K$ 是正交补的单轴二点。写 $a_j$ 为活动平方半径，$r_j=\sqrt{a_j}$，$\partial_j=\partial/\partial a_j$。

## 结论

取活动圆周单位复数 $\omega_j$，以 $E_a$ 表示固定半径后的角均值。本页两下标直接给出各点的荷，
$$
       C(k,l)=E_a(\omega_i^k\omega_j^l),\qquad
       X=C(1,0),\quad Y=C(0,1),\quad B=C(0,2),\quad
       U=C(1,-1),\quad W=C(1,-2).
$$
特别 $m_i=r_i X$，$B$ 是[相反顺序释放](../fieldpower/bridge.md#路径和长度)的 $Q_j$。令 $\Lambda=W/(XB)$。对任意 $\epsilon>0$，有一事件 $E$，$\nu(E)\ge1-\epsilon$，且
$$
      \boxed{\quad
      \int_E r_j^{-1/2}\mathbf1_{\{\Lambda>A\}}\,d\nu
                           \le C_{c,\epsilon} A^{-1/15}\qquad(A\ge2).
                \quad}                                             \tag{1}
$$
因此在每个这样的固定水平上
$$
         \frac{\partial_j\log m_i}{Q_j}
                         \quad\text{在 }\nu\text{ 下紧}.             \tag{2}
$$
也适用于以实际磁化导数选取访问、在 $[cu,2cu]$ 随机取水平的正向越过点，按[相反顺序释放的支配](../fieldpower/bridge.md#按实际导数选择访问)即可。当前常数依赖 $c$，没有得到从任意小 $cu$ 回到固定 $c_0u$ 的统一积分界。

## 两处的反号比较

对 $k,l\ge0$，记 $R_{k,l}=C(k,-l)$。有
$$
               R_{k+1,l+1} R_{k,l}\ge R_{k+1,l}R_{k,l+1}.
$$
确实，圆周上取正、负两组荷源 $p,q$，用[稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)。因正负总次相同，令 $p$ 同乘 $-\mathrm i$，$q$ 同乘 $\mathrm i$，可知 $Z(p,-q)$ 是实稳定多项式的极限。在真实场基点上对先取 $k,l$ 次相应偏导的多项式用 Rayleigh 不等式，再把负号翻回，得到所述方向。下文只需所有半径非零的情形，真实正场使固定荷矩严格正。

从而 $R_{k,l}/(R_{k,0}R_{0,l})$ 随两个指标各自不减。另一方面 $C(k,l)/(R_{k,0}R_{0,l})$ 随两个非负指标各自不增，用[同号比较](../anisotropy/harmonic.md#改变场强的两个界)，在取定各次正荷偏导后再作同样的两点 Rayleigh 比较。置
$$
       P=C(3,-2),\quad Q=C(3,-3),\qquad
           P^-=P-C(3,2),\qquad Q^-=Q-C(3,3).
$$
因此 $\Lambda\ge1$，且
$$
          \frac{2 T_{ij}}{r_i r_j U}
             =1-\frac{C(1,1)}{U}
             \le\min\left\{\frac{P^-}P,\frac{Q^-}Q\right\}.          \tag{3}
$$
差的作用在于保证至少一条真跨线。只用 $P,Q$ 本身，远处还有由各自连向场端产生的常数项。

按[交换权保留事件](../fieldpower/volume.md#条件角上的四个读数)，可取 $E$ 使 $j\ne i$，$X\asymp_c u$，$r_i$ 有正下界，$U\le C_{c,\epsilon} X Y$。在 $E$ 上有
$$
          U W\le C_{c,\epsilon}\, u^{-7}
                    P^{4/5} Q^{1/5}\Lambda^{-7/5}.                 \tag{4}
$$
事实上[双角 Gram 比较](../disorder/move.md#圆周上的三点)沿 $i$ 增加标签，给
$$
   C(2,-2) B\ge X^2 W^2,\qquad P W\ge X^2 C(2,-2)^2.
$$
因此 $P\ge X^6 W^3/B^2$。又 $Q\ge C(3,0)C(0,3)\ge X^9 Y B^2$，末项用同点的双角比较。两下界分别取 $4/5,1/5$ 次幂相乘，代入 $W=\Lambda X B$，用 $B\ge Y^4$ 得 (4)。

## 原模型中的指定跨线

对 $l=2,3$，置 $g=G_{ij}/M^2$，$G$ 是原场下横向二点。下面证明
$$
     \mathbb E\left[r_j^{-3/2}w_j
                    \big(C(3,-l)-C(3,l)\big)\right]
         \le C M^{4+l}\,g(1+g)^l .                                  \tag{5}
$$
先在条件圆周用带半径的 $z_i=X_i+\mathrm iY_i$ 做实配对。$z_i$ 与 $z_j$ 收缩为零，与 $\bar z_j$ 收缩为二。$\bar z_j$ 与场腿的收缩和 $z_j$ 一样。于是这里的差只留下至少一条从 $i$ 到 $j$ 的指定连线。把前缀反向接到 $i$ 处增加的 $z_i$ 标签上，再把 $w_j$ 所选 $Z_j Z_d$ 路的 $d$ 端恢复成一枚新场腿，$j$ 端换成新增的 $\bar z_j$ 标签。后一条路径收缩仍为一，$h$ 来自 $w_j$，且重数的编号数消去场腿阶乘的变化。两次增加的标签均连到场，原来的跨线保留。放松新增标签的去向限制后，所得非负项由全模型
$$
             \left\langle z_i^4\bar z_j^{\,l+1}
                                  - z_i^4 z_j^{\,l+1}\right\rangle   \tag{6}
$$
控制，仍须除以 $P_i(1)\asymp M$，并吸收局部度数的固定多项式。

说明这两项局部费用。在还原带半径标签时需除以 $r_i^3 r_j^{l+3/2}$。按[半径和度数](../fieldpower/volume.md#半径和度数)的逐项 Beta 积分，在 $j$ 处第一参数原为 $1+n_j/2$，其中活动总次数 $n_j\ge l$。除去幂后仍至少为 $1/4$，故与该文同样只付维数与度数的固定多项式。$i$ 处的第一参数至少剩一。接回前缀后维数增量由普通度数控制。对 (6) 中的每项保留指定跨线，度数多项式先按固定倍数放大 $i,j$ 接触的普通键和场来支付，配分比有统一界。放大后的 $M_i,M_j,G_{ij}$ 均至多为原值的常数倍。确实给定对应轴的绝对值和其余投影后，符号为铁磁 Ising。对局部放大，有限条边与鬼点边的 $\tanh$ 比值有统一上界，奇偶子图分子逐项控制，分母不减，投影边缘的密度比也有统一上界。这样不必先去掉跨线限制来控制度数。

## 保留一个横向二点

这里在刚才允许局部放大的图上估计 (6)。对 $s_1,s_2\ge0$ 记
$$
     F_-(s_1,s_2)=\left\langle e^{s_1 z_i+s_2\bar z_j}\right\rangle,
     \qquad F_+(s_1,s_2)=\left\langle e^{s_1 z_i+s_2 z_j}\right\rangle.
$$
实配对表明 $F_--F_+$ 各项系数非负。且
$$
       0\le\partial_1\partial_2\log F_-\le C G_{ij},
       \qquad 0\le-\partial_1\partial_2\log F_+\le C G_{ij}.         \tag{7}
$$
在原点右侧上界由两种荷的核之和为两倍横向二点而得。随 $s_1,s_2$ 增加，两式左侧各自不增。对同号式用[实稳定三阶符号](../../../ising-to-o-n/work/non-gaussianity/traceaxis/pole.md#一个带任意纵向背景的三阶符号)。异号式中，求 $\partial_1$ 导数时在齐次逼近中用负荷源 $q_j=1/y_j$。由于只出现一次 $q_j$ 微分，原来的三阶非负号乘上 $-y_j^2$，故 $\partial_1^2\partial_2\log F_-\le0$。交换正负两类，得另一项非正。二阶本身的符号由 Rayleigh，极限在固定正实参数处成立。

两份函数在坐标轴上一致，其单轴值至多 $e^{C M s_k}$。对 (7) 在矩形上积分，
$$
       0\le F_--F_+
          \le C G_{ij}s_1s_2
             \exp\{C M(s_1+s_2)+C G_{ij}s_1s_2\}.
$$
取 $s_1=1/M$、$s_2=1/(M(1+g))$。在差的幂级数中保留 $s_1^4s_2^{l+1}$ 一项，(6) 至多为 $C M^{5+l}g(1+g)^l$。这证明 (5)，包括只有两根横轴的 $N=3$。

## 按真实横向二点求和

由[角半径导数 (4)](../fieldpower/volume.md#条件角上的四个读数)，有
$$
     T_{ij}\partial_j F\le C r_j^{-1} U W ,\qquad
                  \partial_j m_i\le C r_i r_j^{-2} W
                        \quad(i\ne j).
$$
后式是同一证明乘回 $T_{ij}$ 之前的估计。将它乘回 $T_{ij}$，在 $UW$ 前保留 $T_{ij}/(r_i r_j U)$，由 (3) 便可在 (4) 右侧同时把 $P,Q$ 换成 $P^-,Q^-$。用 (5) 和 Hölder，固定 $j=d$ 得
$$
     \int_{E,\ j=d} r_j^{-1/2}\mathbf1_{\{\Lambda\ge A\}}\,d\nu
          \le C_{c,\epsilon} A^{-7/5} u^{16} g (1+g)^{12/5}.        \tag{8}
$$
这里允许 $A\ge1$，且 $u^{-7} M^{31/5}/D\asymp_c u^{16}$。另由[压力盒体积 (1)](../fieldpower/volume.md#交换权至少要用一个压力盒的点数)，
$$
      \int_{E,\ j=d}r_j^{-1/2}\,d\nu
          \le C_{c,\epsilon} u^{16}(1+g)^{22/25}.                  \tag{9}
$$
这里只须把该文的 $r_j^{-1}$ 换成 $r_j^{-3/2}$。每项 Beta 积分的第一参数仍至少 $1/4$，其余步骤不动。可取两页所需事件的交。

对 $g\le K$ 使用 (8)，对 $g>K$ 使用 (9)，$K\ge1$。由于 $u^{16}\sum_j G_{ij}/M^2=u^{16}s/M^2\asymp1$，所得上界为
$$
               C_{c,\epsilon}\big(A^{-7/5} K^{12/5}
                                             +K^{-3/25}\big).
$$
取 $K=A^{5/9}$ 得 (1)，取 $A=K=1$ 还给出 $\int_E r_j^{-1/2}\,d\nu\le C_{c,\epsilon}$。由导数上界有 $\partial_j\log m_i\le C r_j^{-2} \Lambda Q_j$。在 $E$ 上分别控制这两个因子的尾，再令 $\epsilon$ 任意小，得到 (2)。

同一计算表明还可把 (8) 中的 $A^{-7/5}$ 换为一，同时在被积式中放入 $\Lambda^{7/5}$。这一步保留了真实跨线而无需预先假设 $\Lambda$ 大。对固定 $c$ 可使正向越过落在大比值处的质量任意小。但[累计角增量条件 (7)](../fieldpower/bridge.md#一个足够的角模型估计)需要跨许多水平控制同一条路，(2) 还没有给出那里的统一费用。
