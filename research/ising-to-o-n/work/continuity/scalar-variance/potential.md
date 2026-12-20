# 有序相标记势的短程扣除与任意阶局部矩

三维最近邻 XY 模型取固定有序温度，正场 $h(1,1)/\sqrt2$ 时用自由穷竭态，$h=0$ 时用同方向的纯态。令 $0\le h\le1$，$s=h/\sqrt2$。沿用[象限角及两份条件 Ising](field.md)和[互伴随输运](adjoint.md)，
$$
 \begin{gathered}
  x_i=a_i M_i,\quad y_i=b_iN_i,\quad v_i=M_iN_i,\quad
  A_{ij}=\beta\mathbf1_{\{i\sim j\}} y_i x_j,\quad
  q_i=s y_i,\quad q'_i=s x_i,\\
  (Bu)_i=-v_i\partial_i u_i+\sum_j A_{ij}(u_i-u_j)+q_i u_i,
  \qquad K_h(i,j)=\nu_h(Y_iY_j),\qquad Y_i=(b_i\tau_i-a_i\sigma_i)/\sqrt2 .
 \end{gathered}
$$
$\mu$ 是 $t$ 的律，$C^\sigma_{ij}$ 是给定 $t$ 的第一色符号截断二点。$K^1$ 是[第一色标记核](transport.md)，包括下文严格零场的版本。取整数 $R\ge1$，$0\le f_i\le1$ 支在 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$d_i=f_i/R^2$。令
$$
 \begin{aligned}
     T&=\sum_j d_j x_j,\qquad
     c_i=\sum_j C^\sigma_{ij} a_j d_j,\qquad
     \eta_i=-R^2\partial_i T\ge0,\\
     u_i&=\frac{(K^1 d)_i}{x_i}-\frac{c_i}{M_i}
           =\frac{M_i[d]-c_i}{M_i}.
 \end{aligned}
$$
$u_i$ 是扣除条件符号协方差后的标记势。$\eta_i$ 的正号来自给定振幅的 Ising 单调性。

**定理。** 对每个固定 $1\le p<\infty$，任意 $z\in\mathbb Z^3$，
$$
 \boxed{\quad 0\le u_i\le T\le C R,\qquad
        \sum_{i\in z+Q_R}\mu(v_i u_i^p)\le C_{p,\beta}R^3 .
       \quad}                                                       \tag{1}
$$
并有
$$
  \mu\sum_{i,j} A_{ij}
        |u_i^{p/2}-u_j^{p/2}|^2\le C_{p,\beta} R
                              \qquad(p\ge2).                         \tag{2}
$$
对于 $\mu$ 的有限光滑柱测试 $G$，
$$
 \begin{aligned}
    \mu(x_i u_i)&=(K_h d)_i-\mu(a_i c_i),\\
    \mu\sum_i (v_i u_i+N_i c_i)\partial_i G
                 &=\nu_h\left[G\sum_j\sqrt2\,d_jY_j\right] .         \tag{3}
 \end{aligned}
$$
右侧 $Y$ 是垂直于磁化方向的真自旋。$0\le c_i\le\sum_j C^\sigma_{ij}d_j$ 的任意固定阶范数至多 $C_p/R^2$，这由[符号尾 (3)](field.md#一致的符号截断二点)逐点求和。因此 (1) 对速度 $v_i u_i+N_i c_i$ 的普通 $p$ 次矩仍成立。第二色完全对称。一般有界实 $f$ 可先分正负再线性组合，(2) 此时只用 $p=2$。

## 一、条件协方差消去非局部源

先在有限图取 $s>0$，记 $Z$ 为第一色配分。改变第一色各点场，由 $s$ 变为 $s+t'd_j$，在 $t'=0$ 取导数，记为 $\partial_d$。于是
$$
       \partial_d\log Z=T,\qquad \partial_d M_i=c_i .
$$
对[标记导数 (6)](transport.md#一带终点标签的-ising-符号)中的未标记式
$\partial_{a_i}(Z M_i)=Z(s+\beta\sum_{j\sim i}x_j)$ 作 $\partial_d$。减去 $T$ 乘原式，再与 $Z M_i[d]$ 的标记导数相减，得到
$$
  \partial_{a_i}(Z M_i u_i)=
             Z\left(\beta\sum_{j\sim i} x_j u_j+M_i\partial_{a_i}T\right).
$$
除去未标记的因子，并用 $\partial_i=-b_i\partial_{a_i}$，恰有
$$
                 (Bu)_i=-v_i\partial_i T=v_i\eta_i/R^2.             \tag{4}
$$
此处第一色均值、核及 $T$ 只依赖第一色振幅。

从 $a_i=0$ 积分上式，迭代如[带终点的标记展开](transport.md#一带终点标签的-ising-符号)，新停止项 $Z M_i\partial_{a_i}T$ 逐点非负。未停止余项在固定有限图按单纯形界趋零，故 $u_i\ge0$。另一方面
$$
              K^1_{ij}\le a_i a_j\langle\sigma_i\sigma_j\rangle_t .
$$
证明是[条件配对计数](../road.md#一全格参数与能量)，只计两个标号互相接通的情形。扣去 $a_i a_j C^\sigma_{ij}$ 后即得 $u_i\le T$。这一步在磁化很小的点也不需逆磁化矩。

正场下传到全格用[全格标记核的构造](../road.md#一全格参数与能量)。在固定角的任意有限组改动后，符号矩仍由原矩作有界局部重加权。故上面的单点积分递推可传至全格，其实只需一段积分以及新振幅处的 $u_j$。$s>0$ 固定时每步停止概率有正下界，传递不要求此下界对 $s$ 一致。于是 (4) 在单点弱导数及开区间经典导数意义下均成立。由[两套标记核](transport.md#结论)直接得到 (3)，取第一色输入 $d$、第二色输入恒为 $s$。具体地，右侧为 $\mu[G\sum d_j(y_j-x_j)]$。

由[条件符号的导数尾 (7)](field.md#对数密度的异点偏导)及三角不等式，任意有限 $p\ge1$ 有
$$
       \|\eta_i\|_p\le C_p
                     \exp(-c_p\operatorname{dist}(i,Q_R)^{1/4}).       \tag{5}
$$
近点项用有界局部得分即可。以下先在 $s>0$ 的全格证明，不需变化的有限盒边缘有同一尾界。

## 二、幂次能量

取 $p\ge2$。对 $w,z\ge0$，有
$$
 z^p-w^p-pw^{p-1}(z-w)\ge c_p|z^{p/2}-w^{p/2}|^2
$$
其中 $c_p>0$，按齐次性只需考察一个比值，在 $z=w$ 用二阶展开。将 (4) 乘 $p u_i^{p-1}$，减去 $(Bu^p)_i$。连续导数部分抵消，吸收部分非负，跳动部分给上式。于是
$$
 E_p:=\mu\sum_{i,j} A_{ij}|u_i^{p/2}-u_j^{p/2}|^2
             \le \frac{C_p}{R^2}\sum_i\mu(v_i\eta_i u_i^{p-1}).       \tag{6}
$$
说明求和。对有限 $D$，[伴随关系](adjoint.md)给
$$
 \sum_{i\in D}\mu(Bu^p)_i
   =\sum_{i\in D}\mu(q'_i u_i^p)
      +\sum_{i\in D,j\notin D}\mu(A_{ji} u_i^p-A_{ij}u_j^p).
$$
单点积分的边界项为零，因为 $u$ 有界且 $v$ 在两端消失。$A_{ij}\le Cx_j$，而
$\sum_j x_j u_j\le\sum_j(K^1 d)_j=s^{-1}\sum_j x_j d_j<\infty$
由逐环境对称性和行和。因此最后一项沿穷竭趋零。右侧由 (5) 和 $u\le C R$ 可和，故得 (6)。

要证 (1) 取任意 $a>1$，再选
$$
             \max(2,a)<p<a+1,\qquad a<b<p.
$$
本节的 $a,b$ 是幂指数。设
$$
       M=1+\sup_z R^{-3}\sum_{z+Q_R}\mu(v_i u_i^a).
$$
由 $u\le C R$ 它有限。按 $R$ 盒平铺全格，在每盒对格点与环境的积测度用 Hölder，因 $p-1<a$ 和 (5)，有
$$
                      E_p\le C_p R\, M^{(p-1)/a}.                 \tag{7}
$$
(5) 可取所需的任意高阶，距支撑超过一个盒的贡献按盒距可和。

## 三、保留集上的局部矩

取[小磁化集及绕行](../road.md#二小磁化集)的固定阈值 $\lambda$ 和保留集 $\mathscr G$。其中 $x_i,y_i\ge\lambda$，保留点间的空间能量控制把每个填满块替换为代表点后的 Sobolev 能量。这里给出所需的直接读法。把 $u^{p/2}$ 在每个填满块上设为它的代表点值，所得函数记 $U$，令
$$
        \mathscr E_p=\sum_{i,j} A_{ij}|u_i^{p/2}-u_j^{p/2}|^2 .
$$
由[代表点估计 (11)](../road.md#三保留集合上的空间能量)及该页随后的二进均值求和，对每个 $z$，
$$
       R^{-3}\sum_{z+Q_R} U^2
           \le C R^{-1}\mathscr E_p\,D_{z,R},\qquad
       \sup_{z,R,h}\mu D_{z,R}^k<\infty\quad(1\le k<\infty).
$$
这里 $D_{z,R}$ 只由绕行长度及重数决定。二进均值在无穷远趋零，是因为保留集上 $\sum u_i^p<\infty$，这由上一节的 $x_i$ 权行和得到。代表点的最大重数在半径 $l$ 盒上沿二进尺度最终为 $O(l)$，由填满块直径的拉伸指数尾。以 $b<p$ 先在空间取较低阶平均，再在环境中用 Hölder，得到
$$
     \sup_z R^{-3}\sum_{z+Q_R}\mu(\mathbf1_{i\in\mathscr G}u_i^b)
            \le C (E_p/R)^{b/p}
            \le C M^{b(p-1)/(ap)} .                               \tag{8}
$$
这里不要求随机绕行代价与能量独立。

## 四、到达保留集之前

从 $z+Q_R$ 内各点以测度 $R^{-3}v_i\mu$ 出发，合计为一致有界的有限测度，路径期望记为 $\mathbb E_* $。使用[逐坐标增角的路径](../road.md#四逐点增加角度的路径)，在当前点 $i$ 按单位速度增加 $t_i$，以速率 $A_{ij}/v_i$ 跳到 $j$，以 $q_i/v_i$ 吸收。首次在保留集到达时停（包括初始和每次跳入），若更早吸收则在吸收时停，记为 $\tau$。吸收位置的终值取零。由 (4)，
$$
     u_i(t)=\mathbb E_{i,t}
         \left[u_{\rm end}+\frac1{R^2}\int_0^\tau\eta_{i(l)}(t(l))\,dl\right].
                                                                    \tag{9}
$$
这可沿单段增加角的生存概率乘 $u_i$ 后求导，再按跳数迭代。固定 $h>0$ 时步数有几何尾，$u$ 一致有界，(9) 中积分非负。

按停止前（含停止位置）离起点最大距离 $D$ 分组。有
$$
             \mathbb E_*\mathbf1_{\{D\ge l\}}
                         \le C e^{-c l^{1/4}}\quad(l\ge1).          \tag{10}
$$
事实上在首次到距离 $l-1$ 时仍未到保留集，之前经过的所有到达点也都在各自当时的填满区域。此前路径每个角只增，总时长至多 $(\pi/2)(2l+1)^3$。对固定起点终点，起始及终止环境边缘分别由 $\mu$ 和 $C l^3\mu$ 控制，后者由[停留与跳入计数](../road.md#四逐点增加角度的路径)给出，这里暂去掉 $R^{-3}$。整条已走路径包含在起时的 $y$ 低点与末时的 $x$ 低点合并后得到的同一填满块中。于是用[两时刻的填满块界 (9)](../road.md#二小磁化集)，再对可能的终点作并集界，即证 (10)，小 $l$ 用常数。此论证无需每时刻环境独立。

在 $D\le 2l$ 的组内，停止时间至多 $T_l=C l^3$，位置均在 $z+Q_{R+2l}$。由同一跳入计数界、初始项和 (8)，
$$
 \mathbb E_*\big[\mathbf1_{\{D\le2l\}}u_{\rm end}^b\big]
 \le C T_l R^{-3}\sum_{z+Q_{R+2l}}\mu(\mathbf1_{i\in\mathscr G}u_i^b)
 \le C l^6 M^{b(p-1)/(ap)} .
$$
最后一步用至多 $C(1+l/R)^3$ 个 $R$ 盒覆盖。对占用时间用停留测度界和 (5) 得
$$
 \mathbb E_*\left[\mathbf1_{\{D\le 2l\}}
         \left(\int_0^\tau\eta_{i(s')}(t(s'))\,ds'\right)^b\right]
 \le C T_l^b R^{-3}\sum_{z+Q_{R+2l}}\mu(v_i\eta_i^b)
 \le C_b l^{3b} .
$$
在 $l\le D<2l$ 组上将这两个 $b$ 阶界用 Hölder 降到 $a$ 阶，额外因子为 (10) 的 $1-a/b$ 次幂。对二次幂 $l\ge1$ 求和，$D=0$ 直接用 $l=1$ 的上界。由 (9) 及 Jensen，
$$
            M\le C + C M^{(p-1)/p}.
$$
所以 $M$ 一致有界，证明 (1) 的一切 $a>1$，一次矩由 Hölder 即得。再回到 (6)，这次可任选 $p\ge2$ 并用更大的已证矩，得到 (2)。

## 五、零场的实际标记路

固定 $R$，令 $h\downarrow0$。全格态由[固定窗的极限](../../lee/resolvent.md)趋于所选零场纯态。对每个固定的条件符号矩，可先按[局部逼近 (1)](field.md)在外面钉正符号，误差在一阶范数中一致趋零。固定截断后是连续的局部函数。故条件均值、条件协方差及任意有限组振幅作固定改变后的配分比与符号矩，都随角度环境联合收敛。最后一项用有界局部重加权即可。对每条固定的[标记路 (7)](transport.md#一带终点标签的-ising-符号)将积分变量写为原来各振幅的比例，按上述逼近与支配收敛也可传递。

还须排除路径走到无穷远才终止的质量损失。固定 $i,j$。对 $h>0$，每条第一色路径的平均质量就是 $K_h(i,j)$ 的相应标记路质量。此式先见有限图的[平均核](transport.md#三平均后的标记路)，然后用固定 $h$ 的停止概率下界。对一张离两端都至少 $l$ 的坐标整面，碰面路径的总质量至多
$$
   \|\nu_h(Y_i\mid\text{面})\|_2\,\|\nu_h(Y_j\mid\text{面})\|_2
      \le \sqrt{K_h(i,\vartheta i) K_h(j,\vartheta j)}
      \le C/l .                                                     \tag{11}
$$
第一步先对面上有限集用[同号预测 (1)](../predict-ward.md)，再穷竭。有限集版本可由有限图传递，左侧先只留有限多条路径。右侧有限窗的条件期望平方由联合边缘密度计算，密度在该固定窗一致有正上下界及一阶导数界，故可传递。第二步用关于该面的反射正性，对任一面上二阶范数一的测试作反射 Cauchy，$\vartheta$ 为对应反射。最后用正场横向核由零场纯态逐项支配及[最大相关界](../maximal.md)。

取包住两端的六张远面，由 (11) 离开固定盒的路径质量一致小。盒内长度超过 $n$ 的路径有固定盒的阶乘尾，直接用标记递推的单纯形界，所有振幅下降后的配分比至多一，因为符号模型铁磁且场非负。故在 $h=0$ 用相同的有限完成路径和定义 $K^1$，有 $\mu K^1_{ij}=K_0(i,j)$，并且标记核随环境联合收敛，没有附加的无穷路径项。因 $M_i>0$ 几乎处处，固定 $R$ 时 $u$ 联合收敛，且 $0\le u_i\le C R$。于是 (1)、(3) 可直接传递，(2) 由有限部分再取上确界传递。

这里零场 (3) 用固定有限支撑的柱测试传递。若 $G$ 为任一固定有限支撑的有界真自旋读数在给定 $t$ 后的条件均值，且原读数光滑，同式成立。确实其角导数在远处有[可和的任意阶尾](field.md#对数密度的异点偏导)，由有限盒正符号钉扎逼近的梯度也有此界，速度对固定 $R$ 有界。式 (1)–(3) 给出了带权矩与空间梯度控制，未据此断言标记势在宏观尺度为确定性函数。
