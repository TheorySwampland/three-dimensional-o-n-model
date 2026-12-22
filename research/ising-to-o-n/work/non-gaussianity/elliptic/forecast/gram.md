# 条件普通腿乘横色的牛顿能量

**研究推导，待复核。** 在[整点报告](vector.md)中只留 $X,Z$ 两轴。$Y$ 现在专指已报告的第一根实轴，$X,Y,Z$ 都带 $\sqrt2$。给定全部 $N-2$ 根报告以后的 $r_i,Q_{ij},V$ 仍按该页。再令 $a$ 为各根报告的逐点绝对值，$S_{ij}=\mathbb E[Y_iY_j\mid a]$ 含振幅。$r,Q,V$ 只用 $a$。本页不需 W。

## 结论

三维周期磁化率端点，采用[有底的大窗](start.md)及其盒子 $D$，$n=|D|\asymp R^3,\ b=b_R$。要求
$$
           b_l\lesssim b(R/l)^\rho\quad (1\le l\le R),
                      \qquad 1<\rho<4/3 .
$$
记 $\alpha_{ij}=(1+|i-j|_\infty)/R$。任取 $\lambda<3-3\rho/2$，有
$$
 \boxed{\qquad
       \mathbb E\sum_{i,j\in D} r_i r_j S_{ij}\alpha_{ij}^{-\lambda}
                             \lesssim_\lambda (nb)^2 .
       \qquad}                                                       \tag{1}
$$
特别允许 $\lambda>1$。左边的 $S_{ij}$ 可换为 $Y_iY_j$。不带 $\alpha$ 时，用条件 Jensen 将 $\sum r_iY_i$ 放大到 $X_f\sum X_iY_i$ 已经足够。直接按小盒再用该方法只给 $\lambda<3-2\rho$，会失去牛顿核。本页用角度两份副本给出一份带**单桥两访**的改进。

和全图条件量有关的估计均指固定 $R$ 在充分大周期图上成立，且可将 $f$ 延伸为有足够小严格正底的磁窗。先取体积，再选附加底，所需逼近只有有限个原图低阶和固定高阶矩。

## 两份角度

给定报告后令 $z=(X+\mathrm i Z)/\sqrt2$，写
$$
       H_{ij}=\widehat{z_i\bar z_j|z_f|^2},\qquad
       \widehat{z_i z_j\bar z_f^2}=2Q_{ij}.
$$
次式由两轴正交不变性直接展开。则
$$
              r_i^2 r_j^2\le 2Q_{ij}H_{ij}.                         \tag{2}
$$
事实上取任意整数电荷 $A,B$，$C(A)$ 为条件 XY 图的角 Fourier 矩，不含外腿的半径。用[双角展开](../../../switch/identity.md)将两份角写成 $\phi+\psi,\phi-\psi$，联合密度正比于
$$
        \prod_{e}\exp(2J'_e\cos(\nabla_e\phi)\cos(\nabla_e\psi))
$$
其中 $J'_e\ge0$ 已乘两端半径。逐边展开成正系数乘同一函数的张量平方，每一项的单边 Fourier 积分均为实数。因而
$K(u,v)=\mathbb E\exp(\mathrm i u\cdot\phi+\mathrm i v\cdot\psi)$
为半正定核，$K(u,u)=C(u)$，
$K(A+B,A-B)=C(A)C(B)$。这给出
$$
              C(A)^2 C(B)^2\le C(A+B)C(A-B).
$$
取 $A=i-x,B=j-y$，补回外腿半径，开方后用 $f_x f_y$ 求和作 Cauchy，就得到 (2)。这里同点的异号腿也各有半径。特别 $r_i^4\le 2I_i V(1-|a_i|^2/2)$，其中 $|a_i|$ 取全部报告的欧氏范数。再给定任一较弱的报告 $\mathcal F$，有
$$
       (\mathbb E[r_i r_j\mid\mathcal F])^2\le
            2\mathbb E[Q_{ij}\mid\mathcal F]\,
                            \mathbb E[H_{ij}\mid\mathcal F].
$$
左端保留**乘积的条件均值**。对角情形可以再用 Jensen 换为条件均值的四次方。

## 两种二荷盒和

取 $1\le l\le R$，在边长 $O(l)$ 的一块与 $D$ 的交集 $U$ 上写 $B=b(R/l)^\rho$。对任意固定整数 $m>2$，令 $\theta=(m-2)/(m-1)$，有
$$
 \begin{aligned}
      \sum_{i,j\in U}\mathbb E[H_{ij} S_{ij}]
                      &\lesssim l^6 B^2,\\
      \sum_{i,j\in U}\mathbb E[Q_{ij} S_{ij}]
                      &\lesssim_m l^6 b^\theta B^{2-\theta}.
 \end{aligned}                                                       \tag{3}
$$
第一式左边恰为
$\mathbb E|z_f|^2|\sum_U z_i Y_i|^2$，用 Cauchy 和下述无迹矩即可。给任一固定实二次球谐 $d$，任一固定有限阶 $p$，
$$
           \left\|\sum_{i\in U} d(s_i)\right\|_p\lesssim_p l^3 B .
$$
确实先分解成同一对轴的平方差的有限和，每份单独取偶次幂。对其每枚二荷，用[分离多点 (1)](../../twoplane/envelope.md#分离多点)按到最近其它标签的距离 $d_i$，下截为一，上截到 $l$，付 $C B(l/d_i)^\rho$，重合标签同样使用距离一。按[有向圈求和](../../symmetric/intersection.md#一访和高次时间)，把每个点指向最近邻或付常数，求和每点只付 $C_p l^3$，因 $2\rho<3$。而 $\|X_f\|_p+\|Z_f\|_p\lesssim_p1$ 用[实色矩比较](../../../continuity/real-wick.md)。

第二式左边中 $i\ne j$ 的项是
$$
         \mathbb E X_f Z_f (X_iY_i)(Y_j Z_j).
$$
按[对称矩阵切口 (1)](../../tensor/cut.md#原格点恒等式)，从第一色到第三色，两枚矩阵必须依次在同一桥上，第一枚把第一色换为第二色，第二枚将第二色换为第三色。因而至多为未归一的 $f,f$ 桥上的 $\int T_i T_j$。对角项用 $S_{ii}\le2$、$\mathbb E I_i\lesssim b$，总共 $O(l^3 b)$，可吸收因 $l^3B\gtrsim1$。

对 $T_U=\sum_U T_i$ 有
$$
          \int T_U \lesssim l^3 b,\qquad
          \int T_U^m\lesssim_m(l^3B)^m .
$$
首式由[大窗一访](start.md#允许磁窗在盒内有正的底)。次式先取互异位置。用第一色磁腿和 $d(s)=(X^2-Y^2)/2$ 的张量槽。全在桥上的项正好是相应时间乘积，余项非负，因余图内同一平方差的矩由角展开非负。其和可用 $\mathbb E X_f^2(\sum_U d(s_i))^m$ 上控，补入重合位置也非负，可在固定平面取角 Fourier 展开。用刚才的 $2m$ 阶无迹矩和 Cauchy 即可，不要求磁窗与 $U$ 有间隙。时间幂中的重复位置由 $T_i\le1$ 归到低阶，$l^3 B\gtrsim1$。最后对一阶和 $m$ 阶插值即得 (3)。

## 从小盒到牛顿核

因 $S_{ij}\ge0$，由 (2)、(3) 和 Cauchy，
$$
       \sum_{i,j\in U}\mathbb E[r_i r_j S_{ij}]
            \lesssim_m l^6 b^2(R/l)^{\rho(2-\theta/2)} .
$$
每一档 $1+|i-j|\asymp l$ 用 $O((R/l)^3)$ 个放大块覆盖。先取足够大的固定 $m$ 使 $\lambda<3-\rho(2-\theta/2)$，二进求和即得 (1)。
