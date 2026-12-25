# 首达面前的普通链与另一份真空闭迹的角流

研究推导，待复核。将[首达面上的净流矩阵](../fidelity/front.md)用于尺度介于格距与面宽之间的测试。下界的右侧只用一份**独立普通真空**。取出其中所有接触首达前缀的闭迹，计算每条闭迹在首达面上的带号穿越。对足够宽的测试，全部短圈在上界中可以一同舍去。得到一个二择结论，或者长圈须有常数量级的平方读数，或者余图电荷在局部平均下要将大部分净流移回首达面后方。

## 接触闭迹

用[闭迹的相位 (1)](../interface/winding.md#闭迹的相位)。令 $\mathcal C(J)$ 是普通真空物理净流的二阶矩，$\mathcal L$ 为真空有向 Taylor 表上均匀配对得到的有向闭迹表。$I_\gamma(w)$ 为沿圈的边表积分，逆方向取负，保留重数。半径 $r\in[0,1]$ 在 $A$ 外为一，则
$$
     0\le w^{\mathsf T}\big(\mathcal C(J)-\mathcal C(rJr)\big)w
         \le \mathbb E\sum_{\gamma\in\mathcal L:\,\gamma\cap A\ne\varnothing}
                                                 I_\gamma(w)^2 .
                                                                     \tag{1}
$$
接触次数无论多少，每条圈在 (1) 中只计一次。以下把它与平面测试合用，特别只保留在足够大的尺度上仍有带号穿越的圈。

## 面上的平滑测试

取三维有限自由盒，$x=0,y=4R e_1$，$R$ 为充分大的二进半径。只用坐标面，令 $s$ 在 $R,\ldots,2R$ 中均匀取，记 $D_s=\{z:z_1=s\}$，$E_s=\{(i-e_1,i):i\in D_s\}$，都限在盒内。取普通 $x\to y$ 开迹 $\eta$ 到首次碰 $D_s$ 的前缀，包含初达点 $I$，在 $I$ 不计时间。令 $A_s$ 为初达前所到的点集，不含 $I$，用 $r$ 记余半径。另取一份独立的普通真空及其闭迹 $\mathcal L$。

给 $1\le L\le R/4$，在 $\mathbb Z^2$ 上用方格的分片线性权
$$
     \phi_b(u)=\prod_{j=1}^2(1-|u_j/L-b_j|)_+ ,
                    \qquad b\in\mathbb Z^2 .
$$
任一点参与至多四项，和为一。记
$$
    Z_{s,L}(\gamma)=
          \sum_b\left(\sum_{i\in D_s}
                  \phi_b(i_\perp)\,n_{i-e_1,i}(\gamma)\right)^2 ,     \tag{2}
$$
其中 $i_\perp=(i_2,i_3)$，$n(\gamma)$ 为该圈逐边的带号净数。下式中 $\mathbb E$ 包括选面、两份独立流、配对与时间。记 $D_{xy}$ 为带 $x-y$ 源的物理净流二阶矩减去真空净流二阶矩。记 $m^r_{uv}$ 为给定前缀后的余图 $I-y$ 源物理净流均值，令
$$
        H_{s,L}(b)=\sum_{i\in D_s}\phi_b(i_\perp)m^r_{i,i-e_1} .
$$
则
$$
    \mathbb E\sum_b [\phi_b(I_\perp)-H_{s,L}(b)]^2\ \le\
        C\frac{L^2}{R}\operatorname{Tr}D_{xy}
          +\mathbb E\sum_{\gamma\in\mathcal L:\,\gamma\cap A_s\ne\varnothing}
                                                     Z_{s,L}(\gamma).
                                                                    \tag{3}
$$

在 $i_1\ge s$ 上把 $\phi_b$ 延伸成
$$
       u_b(i)=\phi_b(i_\perp)(1-(i_1-s)/L)_+.
$$
只在这半图内部的边上取 $w_{s,b}(ij)=u_b(i)-u_b(j)$，其它边置零。给定前缀，未走过这半图上的任何一步，故物理净流在这些边上的二阶矩为余图 $I-y$ 源的二阶矩，随后再平均前缀。减去同一余图真空矩后，至少是该源净流均值的外积，见[净流 Gram 恒等式](../erosion/matrix.md#任意多份荷移动)。这里若只沿半图取梯度，余图的源流可以返回背面，故不能把它在 $w_{s,b}$ 上的读数直接写成 $\phi_b(I_\perp)$。

实际对该半图求散度，正好是 $\phi_b(I_\perp)-H_{s,L}(b)$。对真空闭迹则恰好给出 (2) 中的入面读数。

由 (1)，真空与余图真空所差至多为各个触及 $A_s$ 的圈的此项读数平方和。另一方面每个 $w_{s,b}$ 至多有 $C L^3$ 项非零，每项至多 $C/L$。$D_{xy}$ 半正定，所以其在这个测试上的读数至多为 $CL$ 乘支撑内的对角和。同层这些支撑有界重叠，每条边也至多用在 $C L$ 个不同 $s$ 中。平均后即得 (3)。

## 短闭迹给不出常数量级

现在假设 $\beta_\chi<\beta_c$。取开温带中几乎每个 $\beta$，在上面构造中用半边长 $R^2$ 的自由盒。取[严格幂](endpoint.md)的 $1<p<3/2$。对任意
$$
     0<\epsilon<(p-1)/11,\qquad
     R^{1/2-\epsilon}\le L\le R^{1/2-\epsilon/2},
                     \qquad d=\lfloor R^\epsilon\rfloor ,
$$
在正下密度的二进尺度上有以下一致上界
$$
   \boxed{\quad
      \mathbb E\sum_b[\phi_b(I_\perp)-H_{s,L}(b)]^2
        \ \le\ o(1)+
         \mathbb E\sum_{\substack{\gamma\in\mathcal L,\ \gamma\cap A_s\ne\varnothing\\
                                  \operatorname{diam}_\infty\gamma>d}}
                                                    Z_{s,L}(\gamma).
      \quad}                                                        \tag{4}
$$

首先有限盒的 $G(x,y)$ 可与全格的 $g(4R)$ 同阶比较。确实镜面对称触面损失至多 $C R^{-2p}$，[二点倒数和](../../../ising-to-o-n/work/infrared/inverse.md)给 $g(4R)\gtrsim R^{-3/2}$，详见[选中的面](../fidelity/front.md#选中的面)。由该处的温度积分和支数截断，在开温带的同一满测集上对充分大的二进半径有 $\operatorname{Tr}D_{xy}\lesssim_\beta \log^C(2R)$。于是 (3) 第一项趋于零。

以下只取 $g(\lfloor R/2\rfloor)\le C_0g(4R)$ 的尺度，$C_0$ 充分大时有正下密度，因轴值对数降幅的总和至多线性增长。对 $|a-s|\le d+2$，有
$$
        \mathbb E\#\{v\in A_s:v_1=a\}\le C R^{2-p}.                \tag{5}
$$
这里即使先固定 $s$ 也成立。将前缀放宽到全部普通开迹，[访问概率](../../../ising-to-o-n/work/xy-threshold/arm.md)和同号配对使 $v$ 的入选概率至多为 $G(x,v)G(y,v)/G(x,y)$。把分子点积放大到全格。若 $r=\max(R,|v_\perp|_\infty)$，则前一个因子至多为 $C R g(4R)/r$，由所选尺度及[轴向下降](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)。后一个因子至多为 $C r^{-p}$。在该平面按 $r$ 二进求和，用 $p>1$ 即得 (5)。

一条短圈 $\gamma$ 若有穿越且触及 $A_s$，必命中上述 $d+2$ 范围内某一 $v\in A_s$。因穿越带号总和为零，可在 (2) 中将每个 $\phi_b$ 减去 $\phi_b(v_\perp)$，代价至多 $C d/L$。实际涉及的 $b$ 至多为固定个，故
$$
                 Z_{s,L}(\gamma)
                         \le C (d/L)^2\,|\gamma|^2 ,
$$
$|\gamma|$ 是计重数的总步数。在真空中对命中固定 $v$ 的所有短圈，步数平方和至多为 $v+Q_{d+1}$ 内全部箭头总数的平方。其期望至多 $C d^6$，逐键用降阶乘矩再用 Cauchy 即可。利用真空与前缀独立、(5)，短圈总贡献至多为
$$
             C d^9 L^{-2} R^{2-p}
                         \le C R^{1-p+11\epsilon}=o(1).
$$
这就证明了 (4)。

## 留下的两种可能

由于 $\sum_b\phi_b(I_\perp)^2\ge1/4$，(4) 特别给出
$$
     \frac14\le
     2\,\mathbb E\sum_b H_{s,L}(b)^2+
     2\,\mathbb E\sum_{\substack{\gamma\in\mathcal L,\ \gamma\cap A_s\ne\varnothing\\
                                  \operatorname{diam}_\infty\gamma>d}}
                      Z_{s,L}(\gamma)+o(1).
$$
若第二个期望趋于零，结论比第一个期望不趋于零强，此时 $H_{s,L}$ 必须在均方下逼近首达点的整组分片权，尽管 $\sum_b H_{s,L}(b)=0$，后一个等式在给定前缀后就成立，因为后半图内没有余图外荷。因而在这个分支中，首达点附近流回后半图的部分必须在许多别处补回。还没有排除这种局部退回，也不知道如何用单圈触面的概率同时估计 (4) 中所有长圈的积分平方。

## 所有较小的孔径和整数方块

用[任意点集前的多项式访问界](../interface/prune.md#普通开迹接近任意点集)，可以让 $L$ 很小，也可在测试中保留每一条穿越的整数性。这里的盒再略放大。固定正数 $u<1/2$，在上述温度满测集上，对**全部**充分大的二进半径，允许
$$
             2\le L\le R^{1/2-u},\qquad
             d=\lfloor L^\delta\rfloor .
$$
这里 $\delta>0$ 只依赖所引访问界的常数。除原文的线性方格外还允许以下两套方格，用整数 $L$ 和 $h$，$1\le h\le L$。

* 在两个切向坐标上同时平移整数方格 $Lb+[0,L)^2$，平移量在 $\{0,\ldots,L-1\}^2$ 上独立均匀，取各格的指标为 $\phi_b$。
* 取同样的平移，再对每个 $\phi_b$ 用 $\{0,\ldots,h-1\}^2$ 上的均匀概率作卷积。$h=1$ 就是前者。

两种选择都把平移包括在期望中。此时有
$$
 \boxed{\quad
     \mathbb E\sum_b[\phi_b(I_\perp)-H_{s,L}(b)]^2
         \le C_\beta\left(R^{-2u}\log^{C}(2R)+L^{-1/2}\right)
          +\mathbb E\sum_{\substack{\gamma\in\mathcal L,\ \gamma\cap A_s\ne\varnothing\\
                               \operatorname{diam}_\infty\gamma>d}}
                                                   Z_{s,L}(\gamma).
        \quad}                                                       \tag{6}
$$
特别在不平滑的情形，$Z_{s,L}$ 将各方格上的**整数**净入量逐个平方，循环上无数个短往返只按最终净量计。

具体地，取半边长 $R^B$ 的自由盒，$B$ 是充分大的固定整数。所用的温度积分及对角截断不变，只把截断阈值中的对数常数增大。对线性方格保留 (3) 的证明，后两套方格直接用入面边的测试
$$
           w_b(i-e_1,i)=\phi_b(i_\perp)
$$
而在其它边为零。给定前缀后，入面边已经用了一步，所以此处须在 $m^r$ 上加回这一步。确切地说，把前缀走过的每支箭头取出以后，余下所有箭头均用 $rJr$ 上 $I-y$ 的物理律，连同入面边也如此，见[给定完整前段](../../../ising-to-o-n/work/xy-threshold/arm.md#条件于任何有限前缀)。单条入面边的已知贡献是 $\phi_b(I_\perp)$，因而条件协方差减去余图真空二阶矩后仍为正半定，条件均值读数仍是 (3) 中的差。$w_b$ 的平方范数至多 $C L^2$，每条边在固定平移下只用固定次数，对 $s$ 求平均后热项仍至多为 $C L^2 \operatorname{Tr}D_{xy}/R$。

每条直径至多 $d$ 的圈，若各入面点均落在同一个未平滑方格，整数读数为零。有两点分格的概率至多 $C d/L$，只须看在两坐标上的最小包围区间。用 Jensen 同时得到卷积版本。因此所有测试在给定短圈后对平移的平均均满足
$$
         \mathbb E_{\rm 平移} Z_{s,L}(\gamma)
                           \le C(d/L)|\gamma|^2 .
$$
线性方格也有此界。令 $N$ 为首达前缀中离面至多 $d+2$ 的不同点数，所引访问界给在离盒壁至少 $40(d+2)$ 的部分 $\mathbb E N_{\rm 内}\le C d^C$，其余部分取未截断的全链访问概率上界。这样的点都在切向距离 $R^B/2$ 以外。因此
$$
        \mathbb E N_{\rm 外}
              \le C d^2 R^{\,3/2+B(1-2p)} .
$$
确实每一层的边条有至多 $C d R^B$ 个点，每点概率至多 $C R^{3/2-2pB}$。合并全部层后即得上式，取 $B$ 充分大后仍有 $\mathbb E N\le C d^C$。逐点按前一节的真空箭数二阶矩付费，短圈总贡献至多 $C d^{C+7}/L$。取 $\delta$ 充分小得 (6)。
