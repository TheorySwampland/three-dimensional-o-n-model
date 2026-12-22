# 弱桥不损失分离的平面荷读数

**研究推导，待复核。** 沿用[分离估计](bound.md)，现在取 $N=3,4$。令 $D\Subset\{f>0\}$，所有二荷位置在 $D$ 中且两两距离至少为 $\epsilon>0$，按定标位置计。令 $\mu_{wl}$ 是从弱腿到非负窗 $0\le l\le C f$ 的零场普通桥，未归一，读完后的平方半径记为 $q$。$M$ 是平面荷表，包含任意固定个这种二荷 $U_i$ 和任意固定个平面普通荷，普通窗非负且受 $C f$ 控制。无论原图还是余图，每根腿都带实际半径。

对任何这样的 $M$，有
$$
  \boxed{\begin{aligned}
    \delta_R(M,l)
       &=\frac1W\left(V(w,l)\langle M\rangle_1-
                          \int \langle M\rangle_q\,d\mu_{wl}\right)\ge0,\\
    &\qquad\int_{\rm sep}\delta_R(M,l)
                           \prod_i\frac{d\# x_i}{R^3}\longrightarrow0 .
       \end{aligned}}                                               \tag{1}
$$
$d\# x_i$ 表格点计数。$w$ 可依图改变，不要求与任何位置分离。允许 $l$ 和普通窗依赖图及二荷位置，只要保留同一 $C f$ 上界。特别 $M=U_x\bar U_y$ 时，纯二荷对的平均亏损为零。此处先在弱桥上积分后取绝对值，未断言给定每一份末图时的绝对误差趋零。

## 一份正实部不等式

以 $P_R,A_R,B_R$ 表[两变量读数](bound.md#让磁场转到平面外)。先列出两个比较。在 $r>0,s\ge0$ 时，
$$
 \begin{aligned}
  0\le B_R(s,r)&\le\frac{\langle X_w\rangle_{rX_f}}{W}
                                         P_R(s,r),\\
   |A_R(s',r)|&\le
       e^{(|s'|^2-\Re(s'^2))/2}
       e^{-r^2/2}\langle e^{rX_f}\rangle\, A_R(|s'|,0)
                                     \qquad(s'\in\mathbb C).
 \end{aligned}                                                       \tag{2}
$$
将含 $X$ 的一或二维块与 $Y,Z$ 平面分开，对平面平方振幅用[两块 FKG](../../offdiagonal/outer.md#弱主桥与横向词)。给定振幅，平面荷表乘正实 $Y$ 源的均值非负且随该振幅增加，因展开源后是圆周余弦字符的非负组合。另一块的 $X_w$ 磁化在 $rX_f$ 场下随它减少。由有场后验的 FKG 得第一式。第二式对平面源先取系数绝对值，再在无场振幅律下用另一块的场配分随平面振幅减少。首式在 $r=0$ 的一次项也给 (1) 的非负性，因为可将弱桥染成 $X$，此时对余图平面荷读数的积分恰是原图插入 $X_w X_l$。把 $f$ 换成 $l$ 作这次插入即可。

由[单弱腿交错](../../amplitude/tilt.md#一根外腿的高阶相对估计)，$\langle X_w\rangle_{rX_f}/W\to r$。$P_R$ 的极限与 $r$ 无关。把 $B_R$ 对任意确定非负位置权积分后，极限是奇于 $r$ 的多项式，故由 (2) 必为 $r$ 乘与 $r$ 无关的多项式。用测度弱收敛表述，可同时取出
$$
       B_R(s,r)\longrightarrow r Q(s;\mathbf x)\,d\mathbf x,\qquad
       0\le Q(s;\mathbf x)\le P(s;\mathbf x)
                          \quad(s>0).
$$
这里及下文箭头左边隐含定标计数积，$P$ 右边为位置密度。先取可数源参数、可数连续位置测试，再用次数界及插值，$Q$ 可取为位置几乎处处的多项式，系数为有界密度。$A_R$ 同样取测度极限，按 (2) 第二式知固定复 $s$ 时变差界不随实 $r$ 增大。

在 $\Re s>0,\ r$ 实时，逐次插入固定的平面荷腿，再向 $Y_w\pm\mathrm i X_w$ 方向取一次对数导数，由[实锥管](../../../continuity/cone-source.md#实铁磁图)有
$$
       \Re\big[(A_R(s,r)\pm\mathrm i B_R(s,r))
                                           \overline{P_R(s,r)}\big]\ge0 .
$$
这里 $rX_f$ 是任意实横场，故可独立放大。可先给全部位置补小的正 $Y$ 场再取极限。若有恒零固定词，上式本身仍成立。乘连续非负位置权，用 $P_R$ 的一致收敛取限，除以 $r$ 送 $r\to\infty$。两号给出
$$
                \Im\left[Q(s;\mathbf x)\overline{P(s;\mathbf x)}\right]=0 .
$$
先对可数稠密的 $s$ 使用再延拓。由 $P$ 最高项非零，$Q/P$ 在无零的开集上是实值全纯函数，故几乎处处
$$
              Q(s;\mathbf x)=c(\mathbf x)P(s;\mathbf x),
                            \qquad 0\le c(\mathbf x)\le1 .           \tag{3}
$$
常数暂时允许依赖每一枚二荷的符号。取 $B_R$ 的 $r$ 一次系数，$Q$ 正是
$$
         \frac{e^{-s^2/2}}{W}\int\langle U_I e^{sY_f}\rangle_q
                                                          d\mu_{wf}
$$
的位置极限。

## 用最高系数确定常数

对非负光滑 $\phi$ 紧支于 $D$，令
$$
   D(\phi)=\sum_x\frac{\phi(x/R)}{m_R}\frac{Y_x^2-Z_x^2}{2},
      \qquad b(\phi)=\alpha\int\phi(x)(Gf)(x)^2 dx.
$$
在 $\mu_{wf}/W$ 下，任意固定 $s>0$ 有
$$
        \langle e^{sY_f}\rangle_q\to e^{s^2/2},\qquad
        \langle D(\phi)\rangle_{q,sY_f}\to s^2 b(\phi)/2
                                      \quad\text{依概率}.            \tag{4}
$$
说明这一步如何只用单个探针。由[弱腿末图 (1)](../../unmarked/extra/weak.md#结论)和[末态换场](../../spur/change.md#只用末态的证明)，第一式成立，且每个固定 $t$ 下弱桥与带 $tX_f$ 的弱桥在总变差趋同。在余图 $q$，对任意固定正 $a$，按[逐点正规化](../../tensor/second.md#一个随机图中的有限-wick-阶)有
$$
       \frac{2}{a^2}\langle D(\phi)\rangle_{q,aY_f}
          =(1+o_{\mathbb P}(1))\int L(\phi)\,d\mu^q_{ff}.
$$
其中 $L$ 是单条普通桥的实际定标时间。相对形式是因为一枚正二荷在源下的最低次是二，除去空配分后的极限恰是二次项。以其在正实一点的值定标，二次系数有严格正极限，零读数略去。此论证允许 $q$ 变化，只须末图磁指数在复紧集趋于高斯。另一方面同一左侧正是单桥在余图 $q$ 的 $aY_f$ 场下的未归一一访，这是[一访恒等式 (1)](../../tensor/field.md#有限图的单边式)。先取 $a=t$ 固定，内部旋转允许将 $Y$ 换成 $X$。按[有场弱桥 (2)](../../offdiagonal/outer.md#结论)先取格距再送 $t\to\infty$，这个一访趋于 $b(\phi)$。用每个固定 $t$ 的总变差比较和上式，即得右侧的零场一访依概率趋于 $b(\phi)$。再取 $a=s$ 就是 (4)。

取支撑两两互离的 $\phi_j\ge0$。在每一份 $q$ 上有
$$
             \left\langle\prod_j D(\phi_j)\right\rangle_{q,sY_f}
                    \ge\prod_j\langle D(\phi_j)\rangle_{q,sY_f}.
$$
事实上给定振幅，在平面角图中乘积展开成非负系数的余弦字符，逐次用 Ginibre。再用带同向场的振幅 FKG，因为各个条件均值非负递增。乘 $\langle e^{sY_f}\rangle_q e^{-s^2/2}$，按弱桥平均并对右侧用 Fatou 与 (4)。左侧为所有二荷号表的等权平均，故
$$
  2^{-n}\sum_{\rm 号表}\int c(\mathbf x)P(s;\mathbf x)
                                              \prod_j\phi_j(x_j)\,d\mathbf x
        \ \ge\ (s^2/2)^n\prod_j b(\phi_j).
$$
由[最高项 (2)](bound.md#让磁场转到平面外)，每种号表若用 $c=1$，左侧最高项均为右侧。送 $s\to\infty$，又因为 $Gf$ 在各测试支撑上严格正，(3) 中逐种号表必须有 $c=1$。互离小盒覆盖所有分离位置。

## 恢复各普通磁腿

对 $r$ 取一次、对 $s$ 逐次取系数，由 (3) 的取等得到 (1) 在 $l=f$ 和全部普通磁标签合成 $Y_f$ 的情形。每个号表的差均非负，故可去掉对此批普通腿的符号求和。差对每枚普通测试及 $l$ 分别线性，在非负测试上非负，遂得受 $C f$ 控制的全部情形。对有限个分离小盒的结论可直接放大到整个有固定最小距离的测试区。由于逐点差非负，(1) 还允许任意有界位置权，或先对每个位置选取受控磁窗。

这里没有假设一根弱腿是场重构中的普通向量。使 (3) 中的比变为常数只用了实横场、锥管和分离估计。使常数取一只用了宏观一访、单窗磁集中及正关联。
