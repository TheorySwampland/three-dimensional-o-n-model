# 有号背景中把一个格点的零响应传给相邻切口

**研究推导，待复核。** 此处的有号背景可以同时含两种方向的远荷。采用有限零场球面铁磁图列，固定整数 $N\ge3$，在原点的局部极限是连通局部有限图，固定邻域最终没有额外边，边强趋于有限严格正的数。记 $X=s^1$，$z=s^1+\mathrm i s^2$，$\mathbf Y=(s^3,\ldots,s^N)$，$\langle\cdot\rangle$ 为原图期望。给两份实位置权 $P,Q$，支撑逃出每个固定邻域，令
$$
     B=-\mathrm i z_P+\mathrm i\bar z_Q,\qquad
     Z=\langle e^B\rangle,\qquad
                 \mathcal E(F)=\langle F e^B\rangle/Z .
$$
$\mathcal E$ 可为复测度。下文只需经进一步子列取局部极限。条件是
$$
 \begin{aligned}
 & Z\ne0,\qquad
      \langle e^{z_{|P|}+\bar z_{|Q|}}\rangle/|Z|\lesssim1,\\
 & V(i,|P|)+V(i,|Q|)\lesssim_i1,\qquad
                        V(i,h)=\langle z_i\bar z_h\rangle .
 \end{aligned}                                                      \tag{1}
$$
还要求在每个固定点 $i$，对任意复零向量 $v$ 和 $m\ge1$，
$$
 \mathcal E[(v\cdot s_i)^m]
                  -\left(\frac{v\cdot(e_1-\mathrm i e_2)}2\right)^m
                                  \mathcal E[z_i^m]\longrightarrow0 .
                                                                    \tag{2}
$$
这是一个单点的条件，下面给出用分离配对验证它的充分条件。

## 结论

若对每个固定点 $i$，
$$
                     \mathcal E z_i,\quad\mathcal E z_i^2\to0 ,
$$
则对任何固定点 $i,j$，都有
$$
                     \boxed{\qquad \mathcal E z_i z_j\to0 .\qquad}  \tag{3}
$$
从而对固定有限位置的任意同号正荷乘积，非空时其 $\mathcal E$ 期望趋零。该命题并未假定关于有号 $P,Q$ 的同号对数 Hessian 对任意带号方向半正定。

## 取局部极限

对每个固定有限集 $D$，$\mathcal E$ 在 $D$ 上相对于先验球面的乘积有一致有界的复密度。确实把这些点的自旋固定，删点后只多一份支在有限邻集的有界实场。按球面配对取模，所有普通场腿可以沿第一色放大，背景换为 $z_{|P|}+\bar z_{|Q|}$。同号零方向不能相接，未放开这个限制。原图真空作分母时，把删去的边重新放开只增加非负的上界。固定点之间的作用至多再乘固定常数。由[同号 Rayleigh](../reconnect/pin.md#钉点后的同号源)，对非负增加量 $a,b$ 有
$$
  \frac{\langle e^{z_{|P|+a}+\bar z_{|Q|+b}}\rangle}
       {\langle e^{z_{|P|}+\bar z_{|Q|}}\rangle}
       \le \exp\{V(a,|Q|+b)+V(|P|,b)\} .
$$
先固定全部反号源，对增加的同号源用原点对数切面上界，再对另一种符号同样做。以邻集的固定非负场为 $a,b$，由 (1) 即得。取共同聚点，以下仍写 $\mathcal E$ 表该极限。每个有限集上的指数局部一致收敛，允许固定阶导数。

一种验证 (2) 的方式如下。某一小参数 $g\to0$，把 $P,Q$ 分别换为 $P/\sqrt g,\sqrt g Q$，记作 $\widehat P,\widehat Q$。若
$$
      V(i,|\widehat P|)+V(i,|\widehat Q|)\lesssim_i\sqrt g ,
      \qquad V(|\widehat P|,|\widehat Q|)\le C,\qquad
                                 |Z|\ge c>0 ,
$$
则 (2) 成立。确实在 $(v\cdot s_i)^m$ 的配对里，本点腿不能互接。若有 $l$ 枚接到 $P$，其余接 $Q$，将背景改为带帽者，本点各腿除以 $\sqrt g$，改前是改后的 $g^l$ 倍。按共同纵轴把 $v$ 改为一个与两种背景方向都不同的零向量。非零配对的内积允许放大固定倍数。用[虚根估计](../symmetric/exponential.md#给每种访问次序自己的边权)控制本点标签及带帽的两个外源，有界二次项正给所需的常数。于是 $l\ge1$ 时都消失。剩下 $l=0$，颜色系数恰为 (2) 的倍数。这个验证允许先固定背景标签数、取格距极限，最后再增加背景标签数。只须在每个固定数目时验证 (2)，同时保证选出的对角列满足 (1) 即可。

## 单点均匀及条件的一次性

对任意有限个位置，在背景中加 $-\mathrm i\sum_j a_j z_j$。由[实锥管及多项式逼近](../../continuity/cone-source.md#实铁磁图)，所得归一函数在参数 $a_j$ 上为实稳定多项式的局部一致极限。这里先固定 $P,Q$ 为实，即原锥变量的实边界，逐点加小的严格纵向场再撤去。也可把任何一枚 $z_j$ 换成 $\bar z_j$，或换成 $(e_1+\mathrm i u)\cdot s_j$，$u$ 为实单位横向量。实系数来自实参数下只有第一轴场为纯虚，其它轴场都实。上述稳定性在另加任意实 $\mathbf Y$ 场及逐点半负的 $\mathbf Y$ 二次场时仍成立。每次使用只须相应的空项非零。

因此若一元方向的一、二阶系数皆零，整个函数恒为常数。用归一逼近多项式的实根倒数，和及平方和都趋于零即可。特别 $\mathcal E z_i^m=0$ 对所有 $m\ge1$，再由 (2) 和[零向量幂张成各阶球谐](../positive/pin.md#带弱腿的多个局部谐波)，每个单点边缘恰为均匀球面概率。

下一个事实也用于两点。若在一枚实稳定极限 $F(s,t)$ 中 $F(s,0)\equiv1$，则 $F_t(s,0)$ 至多一次。的确 $F_t/F$ 的虚部在 $s,t$ 的开上半平面中非正，令 $t\to0$ 仍然成立。所得实系数整函数在上半平面虚部非正，故为仿射式。可在上半圆按 $\sin k\theta$ 取系数，用 $|\sin k\theta|\le k\sin\theta$ 再令半径趋于无穷，见[根斜率的证明](../positive/slope.md#两组正源)。

对 $i$ 的任意共同轴零方向放参数 $s$，对另一个固定点 $j$ 的任意共同轴零方向放参数 $t$。因单点均匀，$F(s,0)\equiv1$，故
$$
           \mathcal E[(v\cdot s_i)^m (w\cdot s_j)]=0,\qquad m\ge2 .
$$
共同轴零方向的 $m$ 次幂仍张成全部同阶球谐，见[固定纵轴的张成](../paint/shift.md#取限及次数)。因此给定 $s_i$ 后，$s_j$ 的条件均值为 $s_i$ 的线性函数，常数项由单点均匀消失。这句话指关于 $i$ 的均匀边缘的复密度。背景仍在 $\mathbf Y$ 上正交不变，所以 $\mathcal E[z_j\mid s_i]=a z_i+b\bar z_i$。若 $\mathcal E z_i z_j=0$，则 $b=0$。这个结论也包括 $i=j$。

## 给第三轴加实场和负二次场

固定满足 $\mathcal E z_i z_j=0$ 的 $i,j$。在 $i$ 沿任意第三轴方向取实坐标 $Y$，置
$$
                   H=\exp(h tY-t^2Y^2/2),\qquad h,t\in\mathbb R .
$$
单点均匀给 $\mathcal E H>0$，且由刚才的条件均值，
$$
           \mathcal E(z_i H)=\mathcal E(z_j H)
                =\mathcal E(z_i^2 H)=\mathcal E(z_i z_j H)=0 .
$$
沿 $-\mathrm i z_j$ 的实根性给 $\mathcal E(z_j^2 H)\ge0$。若 $\mathcal E(z_j^2 Y^m)$ 首次在某个 $m\ge1$ 非零，则关于 $t$ 的首项为
$$
            \operatorname{He}_m(h)\,\mathcal E(z_j^2 Y^m)t^m/m!,
$$
其中 $\operatorname{He}_m$ 是由 $\exp(h u-u^2/2)$ 生成的 Hermite 多项式。它与常数在标准高斯下正交，必在实轴变号，与非负性矛盾。因此在 $i$ 加任意实 $\mathbf Y$ 线性场，记归一读数为 $\mathcal E_H$，上述各零式及 $\mathcal E_H z_j^2=0$ 均保持成立。这里对每个方向分别取幂，再用紧集上的指数展开。

于是对 $a,b\ge0$，沿 $-\mathrm i(a z_i+b z_j)$ 的一、二阶都为零，故整个函数恒一。再在任一位置 $l$ 放一枚 $-\mathrm i\bar z_l$，以上述仿射结论读 $s$ 的三次项，并在 $a,b$ 上插值，得到
$$
                      \mathcal E_H(z_i^2 z_j \bar z_l)=0 .
$$

## 沿边扩张

对 $i\ne j$，在 $i$ 的前两轴作角旋转，导数 $\partial z_i=\mathrm i z_i$。作用于 $z_i z_j$ 和原图 Gibbs 权，所有横场均不变。局部极限中因外源不在 $i$，分部积分给
$$
    0=\mathcal E_H z_i z_j+
        \frac12\sum_{l\sim i} J_{il}
           \mathcal E_H\big[z_i^2 z_j\bar z_l-|z_i|^2 z_j z_l\big].
$$
$i=j$ 时第一项乘二。逐项去掉已知的零读数，就有
$$
               \sum_{l\sim i}J_{il}\mathcal E
                       \big[H |z_i|^2 z_j z_l\big]=0 .
$$
允许在 $i$ 的横向投影上取任意实线性场指数 $H$，故此式对该投影的任意连续函数均成立。$|z_i|^2=1-|\mathbf Y_i|^2$ 正是投影的函数，且在球面上几乎处处严格正。用 $1/(|z_i|^2+\epsilon)$ 逼近除法，由局部密度有界，可以去掉 $|z_i|^2$。

最后 $\mathcal E z_j z_l\ge0$。事实上对 $-\mathrm i z_j,-\mathrm i z_l$ 的两个参数，在零点有非正的混合对数二次导数，因一个参数取实值后，另一参数的对数导数把开上半平面送到闭下半平面。两枚单项的均值都为零，因子 $(-\mathrm i)^2$ 给所需符号。由每条边强度严格正，故全部邻点 $l$ 都有 $\mathcal E z_j z_l=0$。从 $i=j$ 起沿边扩张，得到 (3)。对任意非负位置组合，一元的一、二阶皆消失，再插值即得最后所说的所有同号矩。
