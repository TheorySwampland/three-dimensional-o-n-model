# 横向标号路的步数尾为至多平方根倒数

取[全温区的记号](transverse.md)，特别是三维、$2\le N<\infty$，$\beta$ 在正紧区间，场沿 $X$，$0\le h\le1$，未受场的一个分量为 $Y$。用 $K(x,y)=\nu_{\beta,h}(Y_xY_y)$，$v_z(\gamma)$ 为从 $x$ 到 $y$ 的标号游走 $\gamma$ 在 $z$ 的访问次数，包括首尾。以下为研究证明，待复核。

## 结论

令 $k(r)=K(0,r e_1)$。对 $R,l\ge1$ 的整数，有

$$
 \boxed{\begin{aligned}
 \sum_{\gamma:x\to y} w(\gamma)v_z(\gamma)
        &\le C K(x,z)K(z,y),\\
 \sum_{\gamma:x\to y,\ \gamma\not\subset x+Q_{R-1}} w(\gamma)
        &\le C k(\lfloor R/4\rfloor),\\
 \sum_{\gamma:x\to y,\ |\gamma|>l}w(\gamma)
        &\le C\inf_{R\ge1}\left\{k(\lfloor R/4\rfloor)
                +l^{-1}\sum_{z\in Q_R}K(0,z)^2\right\}
          \le C l^{-1/2}.
 \end{aligned}}                                                        \tag{1}
$$

所以在[横向路径 (2)](transverse.md#结论)和[局部识别 (1)](../ordering/finite.md#两个截断)中，空间与步数的误差可以分别用 $C/R$ 与 $C/\sqrt l$。后者的开链误差保持不变。这次只研究**选中的路径**。同一符号簇内不沿配对相连的部分仍须用[一臂估计](cluster.md)。

在某个固定参数上若 $k(r)=o(1/r)$，则两个截断误差还分别是 $o(1/R),o(1/\sqrt l)$。在允许两个横向分量的有序相内，[有限环的下界](../ordering/diffusion.md)给出相同的两个幂次。

## 单点的有限图估计

先在有限铁磁图上考虑非负 $X$ 场，只要求每点总耦合与场强有界，度数有界。仍用 $K$ 表示有限图横向二点。在[单点预测的圆周论证](../../continuity/scalar-variance/visit.md#二单点预测)中，要将预测上确界用二点控制。这里给出避免依赖球面维数的一种做法。

设 $H_x(s_z)=\mathbb E(Y_x\mid s_z)$。有

$$
             |H_x(s_z)|\le C |Y_z|\,K(x,z).                           \tag{2}
$$

当 $x=z$，用单点密度上下界给出 $K(z,z)\ge c$。当 $x\ne z$，记 $a_i=|Y_i|$。给定全部垂直于 $Y$ 的投影，符号是自由 Ising。固定 $s_z$ 后，$H_x$ 是 $\operatorname{sgn}(Y_z)$ 乘 $a_x$ 与条件符号二点之积的平均。对固定其余投影，写 $T(t)$ 为取 $a_z=t$ 时的条件符号二点。其高温分子中每项至少用一条接触 $z$ 的边，该边因子为 $\tanh(t J_{iz} a_i)$。故 $T(t)\le C t T(1)$，且 $1/2\le t\le1$ 时 $T(t)\ge c T(1)$。确实这些因子与 $t\tanh(J_{iz}a_i)$ 在有界耦合下一致可比，分母的变化比一致有界。改变所固定的 $s_z$ 时，其余投影律的密度比也有统一界，只须比较原自旋中接触 $z$ 的作用。故 $|H_x|/a_z$ 的上界可用 $a_z\ge1/2$ 上的 $a_z |H_x|$ 的任一值乘常数，该区域概率一致离零。由 $\mathbb E Y_z H_x=K(x,z)$ 得 (2)。

[同号预测 (1)](../../continuity/predict-ward.md#一任意共同的观测集)遂给触及 $z$ 的路径总质量至多为 $C K(x,z)K(y,z)$。要按次数计费，将所有接触 $z$ 的键和该点场强都乘 $e$。标号图中每次在 $z$ 的访问用两个半边，全部标签至多占两个半边。因而在原未归一权上乘 $v_z$ 至多为常数乘改动后权并要求触及 $z$。新旧配分比一致有界，新 $K(x,z)$ 至多为原来的常数倍，按[有限个键的双曲正切比较](../../phase-diagram/length.md#三去掉第二点的访问权)即可。具体说，只改变有界条边，每条 $\tanh$ 因子至多乘 $e$，分母不减，投影律密度比有界。这样得到 (1) 首行。相同方法还容许把 $v_z$ 换成 $e^{c v_z}-1$，任意固定 $c>0$。

## 只观察六张平面

沿用[反射图式 (6)](../../continuity/real-wick.md#反射图和二阶球谐)及[有场的镜面估计 (11)](../../continuity/scalar-variance/potential.md#五零场的实际标记路)。在正场偶环面上，取间距半周期的两张平行整面为 $S$，$x,y$ 在同一半内部。由同号预测，触及 $S$ 的路径质量至多为

$$
       \mathbb E[\mathbb E(Y_x\mid s_S)\mathbb E(Y_y\mid s_S)]
                       =K(x,\vartheta y),
$$

等号用沿 $S$ 反射的两半给定截面后条件独立。若 $|x-y|_\infty\le R/2$，取过 $x\pm R e_j$ 的六张坐标面，各自另配半周期处的面。先固定 $R$ 和端点取体极限，镜像与 $x$ 的距离均至少为 $R$。若两点更远，直接用全部路径的质量 $K(x,y)$。由轴向谱矩和沿最大坐标的反射 Cauchy，壳上二点不超过轴向值。上述两个有限图上界传到正场并撤场时，左端先只留任意有限批路径即可，得到 (1) 前两行。

余下的长路若未出盒，盒内总访问至少为 $l$。按首行求和，且用 Cauchy 与平移不变性，得到上界 $C l^{-1}\sum_{Q_{2R}} K(0,z)^2$。可将盒半径先取为 $\lfloor R/2\rfloor$，远端情形直接用距离至少 $R/4$ 时的二点上界，得到 (1) 第三行的常数及取整形式。最后用[最大相关](../../continuity/maximal.md)给出的 $k(r)\le C/(1+r)$，取 $R$ 为 $\sqrt l$ 的整数部分。若 $r k(r)\to0$，平方和为 $o(R)$，得到所述小量。

## 正场下的总长度

以[一枚场腿](../ordering/occupation.md)定向开链，记其格边长度为 $\ell$。令 $\chi=M/h=\sum_yK(0,y)$。在一切 $0<h\le1$ 下，

$$
 \boxed{\qquad
    \mathbb E^\circ v_z\le C K(0,z),\qquad
    \mathbb E^\circ(\ell+1)\le C\chi .
 \qquad}                                                              \tag{3}
$$

事实上给定起点后，一条路径的质量为 $w(\gamma)/\chi$，因为去掉两个场腿换成两个 $Y$ 标签给 $h^2$，起点选腿的分母为 $hM$。用 (1) 首行对终点求和就得到首式。总长度本来亦可从[开链密度](../ordering/finite.md)和纵横比较读出。这里保留下了每个点的上界，包括场强和温度同时趋向相界的情形。
