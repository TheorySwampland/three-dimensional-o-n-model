# 平面内的一枚实色检测全部磁矩的一阶响应

**伸缩不动场上的推导，待复核。** 三维最近邻自由 XY 的 $\beta_\chi$，固定任一伸缩不动磁聚点。记 $X,Y$ 为两枚实色，$\kappa$ 在内部固定 $X$、反转 $Y$，$\vartheta$ 为 $x_3=0$ 的法反射。称 $\mathcal P_X$ 为严格在单位球的该平面内、互离的纯 $X$ 点词的径向闭线性包，含常数。则
$$
              \boxed{\quad
                      \mathcal P_X=\mathcal H_{\rm rad}^{\kappa,\vartheta}.
                       \quad}                                       \tag{1}
$$
取磁径向空间中实的能量三标量初级 $z$，空间全正交不变，内部在两实色的独立换号及交换下不变。令 $\mathcal V_z$ 为两点定标的磁矩响应。有
$$
  \boxed{\quad
       \mathcal V_z=0\text{ 于平面内全部纯 }X\text{ 互离点矩}
           \quad\Longrightarrow\quad
       \mathcal V_z=0\text{ 于三维全部双色互离点矩}.
        \quad}                                                       \tag{2}
$$
因此在[固定字母的检测条件](../screening/discrete.md#结论)下，左侧已经给 $z=0$。这里可以对所有点矩换成所有联合累积量。(2) 是[单色平面判等](plane.md)以外的一项一阶结论。

## 两份独立实色的和

取两份独立磁场，记 $\mathcal H=\mathcal H_{\rm rad}$，$\tau$ 对调两份。
$$
       S=(X_1+X_2)/\sqrt2,\qquad D=(X_1-X_2)/\sqrt2.
$$
先证明在单位球内有
$$
       \mathcal L_X=
       \overline{\operatorname{span}}\left\{
               \left[\prod_j S(x_j)\right]: x_j\text{ 互离}
                                         \right\}
                =(\mathcal H^\kappa\otimes\mathcal H^\kappa)^\tau .
                                                                    \tag{3}
$$
对[和场的双盘法](replica.md)作如下改动。取得两份应力之和时只用[单色模板](../pairsector/translate.md#两枚第一色磁腿读出的应力)。跨副本项仍为 $O(r^{2\Delta-1})$。同用总应力的耗散搬运，独立运动作用在两处空间盘上，每处盘内的两副本始终一起动。双盘真空投影 $V$ 仍满足[双盘固定的首层张量 (5)](replica.md#双盘固定的首层张量)，即固定全部四枚磁态的对角和。现在只有 $S\otimes S$ 由两盘局部的 $S$ 代数直接给出。扣去这一项，余下
$$
                  D\otimes D+Y_1\otimes Y_1+Y_2\otimes Y_2
$$
仍被 $V$ 固定，两槽的共同窗可独立选取。记 $F=(D,Y_1,Y_2)$。

在第二盘加读 $S$ 代数中的有界 $U$。据[远盘测试 (7)–(8)](replica.md#在远盘内再读两枚和场)，在实时间图中，对任意实 Gevrey 窗 $f,g,k,l$ 有
$$
       \sum_{\alpha,\beta} M_{\alpha\beta}
                        F_\alpha(f) F_\beta(g)\Omega\in\mathcal L_X,
       \qquad
       M_{\alpha\beta}=\langle F_\alpha(k)\Omega,U F_\beta(l)\Omega\rangle .
                                                                    \tag{4}
$$
独立反转任一副本的 $Y$，得 $M$ 对角。交换两份得 $M_{22}=M_{33}$。$U=1$ 可给非零的单位阵倍数。再在两只 $S$ 指数处求导并延拓到欧氏四点，考虑
$$
          M_{\alpha\beta}
                   =\langle F_\alpha(x) S(z) S(w) F_\beta(y)\rangle .
$$
这里的 $z$ 只是点。其矩阵在 (4) 中可用的线性包内，理由同所引远盘测试。令 $C$ 为单场四次连通核。由独立性，
$$
       M_{11}-M_{22}
             =\tfrac12(C_{XXXX}-C_{YXXY})(x,z,w,y).
$$
令 $y\to x$，其余点固定互离。普通四点之差为
$$
   \left\langle \big(X(x)X(y)-Y(x)Y(y)\big) X(z)X(w)\right\rangle
                             =O(|x-y|^{\Delta_2-2\Delta}),
$$
因为括号中只有正负二荷，在含这一对的小球内径向收缩即可。由 $\Delta_2>2\Delta$ 它趋零。两份同对直接收缩抵消，余下两种收缩仅在第一份非零。故 $M_{11}-M_{22}\to-|x-z|^{-2\Delta}|x-w|^{-2\Delta}\ne0$。于是可在 (4) 中单独保留 $D(f)D(g)\Omega$。

按[逐对换回和场](replica.md#还原交换偶的全部磁词)，任意偶数枚 $D$ 同任意枚 $S$ 的点词属于 $\mathcal L_X$。这里 $D$ 只表示实色差场。任一副本中的纯 $X$ 词稠密生成[反转横色的不动空间](../hitting/even.md)，故将两份这类词的乘积取交换偶部，证得 (3)。

## 放回同一场的反射双球

按[单色平面的偶阶法导](plane.md#应力及偶数阶法向导数可共同取得)取两份相同场，得到对每个 $n\ge0$，$P_3^{2n}m_X\in\mathcal P_X$。因此 $X(y)+X(\vartheta y)$ 的所有互离点词都在 $\mathcal P_X$，这里也要求各反射像同各原点互离。对任一能量 $a>0$ 的单位向量 $A\in\mathcal H^{\kappa,\vartheta}$，由 (3)，能在两份独立场中以 $S$ 窗多项式精确匹配 $A\otimes\Omega+\Omega\otimes A$ 在两端各自 $\le K$ 的投影，$K>a$。依[两枚实际镜像球 (3)–(5)](fold.md#独立副本和实际镜像)把这一份多项式放在同一磁场两侧。若 $A\perp\mathcal P_X$，在半径 $r$ 的镜像双球内再缩小 $h$，配对给出
$$
                   0=2(rh)^a+O(h^K).
$$
高带只用各槽的径向二阶范数和其余两项的普通四阶矩。因 $\mathcal P_X$ 约化径向热步，正交补若非空可选上述 $A$，矛盾。证得 (1)。

## 内部带号置换不变的有限部

下文 $z$ 恢复为能量三插入。核对[平面响应的有限部](linear.md#插入和通量)对本页假设仍然成立。独立反号和交换使磁三点系数在两色相同且不混色。取平面纯 $X$ 二点的两个距离，得 $\lambda_z=0$，归一后的磁腿常数为零。于是对任意带真应力的点词仍用
$$
     \delta(F)=\operatorname{fp}\int
              \langle Z(u) F\rangle\,d^3u
                               +b_T n_T(F)m(F) .
$$

* 在 $T Z$ 的短边上，两色独立换号不变的非真空能量严格超过一，见[偶层下界](mirror.md#低层只能留一个反射偶的标量问题)。能量二的矢量初级只有角流，它对 $\kappa$ 为奇，故至二层的非真空态只能是标量初级。自旋二至三层只有真应力，因[全部守恒初级的重数 (1)](../oddgain/conserved.md)，而角流一级后裔与标量二级后裔均已排除。
* 因而[固定场的应力短边 (2)–(3)](../pairsector/detect.md#固定场的应力短边)逐项成立。对标量的 $r^{\lambda-6}(n_i n_j-\delta_{ij}/3)$ 项，取散度所得倍数为 $2(\lambda-3)/3$，故三以下为零。球平均只留自旋二，三次齐次层用环带散度积分得平均为零。这给[有限部的换图](../pairsector/boundary.md#欧氏有限部)和[无权通量 (2)–(4)](../pairsector/linearward.md#整个积分只多一个常数)所需的绝对及角平均余量。一阶速度通量的无迹部在恰三层仍只余真应力，故可选同一 $b_T=c$，使 $\delta$ 有局部平移 Ward。反演给特殊共形通量。
* 由共形律和局部通量，$\delta(X X)=\delta(X T X)=0$，在三维任意互离点成立。上一项还给[两端留数 (3)–(4)](linear.md#任一两端的留数)，所需短边估计对球内带余量的径向配对也成立，因上述排除本身就是径向向量的分量恒等式。

## 留数限在横色反射偶部

现设 (2) 左侧成立。将[平面留数](linear.md)和[法向导数的传递](jet.md)中的全磁空间换为 $\mathcal H^\kappa$，所有磁点词换为纯 $X$ 词，允许加入真应力。具体需要以下几处。

* 两端的 $B$ 与 $\kappa$ 对易，$f_\lambda$ 及 $a_\lambda(F)$ 对这些词均为 $\kappa$ 偶。(1) 保证纯 $X$ 平面词的截带投影张满 $E_\lambda\mathcal H^{\kappa,\vartheta}$。故[平面同时插入规则 (5)](linear.md#平面消失和同时插入)在该空间上成立。旋转平面后只可能漏掉空间伪标量，仍不影响 $X(x)$、$T_{ij}(x)X(0)$ 和 $X(x)X(0)$ 的使用。
* 取切向无迹应力的反足读数及消去标量的法向读数时，统一以 $X(x)X(y)$ 代替磁点积之半。能量三的自旋二在 $\kappa$ 偶且两色同时反号偶的部分仍只有真应力，因这两种反号合起来就是独立反号。故每次比较零阶投影与一次留数的 $a_3$ 时，仍只差一个真应力的倍数。用平面两磁腿非零配对及 $\delta(XTX)=0$ 可确定它。
* 在 $\ell=\Delta+m$ 层的最高自旋 $m$，$\kappa$ 偶部仅有 $X$ 的磁塔。因而[三点留数的最高项 (2)](jet.md#三点留数的最高球谐)只用外磁点 $X$ 即可确定。二次法导所需的自旋二唯一性同样保留。在该页高次归纳中，外词的特殊共形微分始终保 $\kappa$ 偶，所用两项 Ward 已在上节得到。因此对第 $2n$ 阶法导的待定系数 $\lambda$，仍有
$$
          \frac{3(n-\Delta)}{8\pi}\lambda
           =-\frac{3\Delta}{8\pi}
                   \frac{(\Delta-1/2)_{2n}}{(\Delta)_{2n}}\lambda,
                              \qquad n\ge1 .
$$
故全部偶次系数消失。

如此即得 $\delta$ 在逐点取 $X(x)+X(\vartheta x)$ 的任意互离磁词上为零。用[两团的响应分解](jet.md#还原三维响应)移远反射面，得全部三维纯 $X$ 响应为零。再用[单色同核 (1)](../screening/discrete.md#结论)，证得 (2)。判据可仍限在一份平面内 Hausdorff 维数严格大于一的点集，只用[逐点解析延拓](plane.md#先还原平面点矩)。

这里要允许不限阶的平面点词。对固定场能按有限维选取有限份纯 $X$ 平面点矩来检测全部响应，没有给出点数的先验上限。此处也没有把球面条件平均的生成等同于盘内原记录的生成。
