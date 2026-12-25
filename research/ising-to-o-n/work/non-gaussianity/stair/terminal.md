# 任意分量、任意荷的真实桥末图算子

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，任意固定整数 $3\le N<\infty$，[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态。将[磁核](../arrival/pathnorm.md)和[双荷核](kpath.md)统一到任意正整数荷。关键是每张末图只抽**一份**平面振幅，在这份条件角图上作整个算子估计。标记端的每条链只须保留其配法，再用[多方向的高荷](../armmass/commonthird.md)计入原图。

## 结论

写 $z=s^1+\mathrm i s^2$，$K_{a,q}(i,j)=\langle z_i^a\bar z_j^a\rangle_q$，$a\ge1$ 固定整数，自旋含实际平方半径 $q$。置
$$
     b_r^2=K_{2,\mathbf1}(0,r e_1),\qquad
     p=\limsup_{r\to\infty}\log_r(r^3 b_r),\qquad
     D_{a,q}(i,j)=
       \begin{cases}
        K_{a,q}(i,j)/(q_i^a q_j^a),& i\ne j,\\
        1,& i=j .
       \end{cases}
$$
用端点态的 $b_r$。不要求高斯反设、严格磁幂或二荷纪录。用[普通桥的实际时间](../traceaxis/active.md#普通链的绝对时间)，在未归一桥 $\mu_{wf}$ 上取两端在 $Q_{CR}$ 的格点，$C$ 固定，$R\ge2$。

对任意 $\epsilon,M>0$，除去质量 $O_{M,\epsilon}(R^{-M})$，下式同时成立。$I$ 为任意固定数目以内的时间区间之并，切口在桥端或 $Q_{CR}$。记 $T^I$ 为只在 $I$ 中积分的占时表，$q=\mathbf1-T^I$。可选 $S=T^I$ 或 $-\log q$，以 $S|_D$ 表其在 $D$ 的对角阵。$D\subset Q_{CR}$ 是任意边长 $d$ 的盒或单格厚坐标面片，分别取 $k=3,2$。对 $P=K_{a,q}$ 或 $D_{a,q}$，有
$$
 \boxed{\qquad
   \|\sqrt{S|_D}\ P\sqrt{S|_D}\|_{\rm op}
      \le C_\epsilon R^\epsilon d^{\gamma_k(a)},\qquad
   \gamma_k(a)=\left(k+\frac{a+2}{2}(p-3)\right)_+ .
 \qquad}                                                            \tag{1}
$$
例如全盒上 $a=1,2$ 依次给 $\tfrac32(p-1)_+$ 和 $(2p-3)_+$。这允许路径走完后选择 $I,D$ 及任意向量。先在依赖 $R$ 取充分大的偶周期图证明，再取热力学上极限。对多项式个预定选择及总端权多项式有界的非负混合，可以预先提高 $M$。

## 条件角图上的有界核

固定 $0<q\le1$。给定各点前两轴振幅 $r_i=|z_i|$，角变量 $\theta_i$ 的条件律是耦合 $J_{ij}r_i r_j$ 的零场 XY。用下标 $\theta$ 表这份条件律，$z_i=r_i e^{\mathrm i\theta_i}$。
记
$$
   H_r(i,j)=\frac{\langle z_i^a\bar z_j^a\rangle_\theta}{q_i^a q_j^a}
        \quad(i\ne j),\qquad
   U_i=q_i^{-a}\mathbb E_\theta[z_i^a\mid\text{相邻角}],
   \qquad
   B_r(i,j)=\langle U_i\bar U_j\rangle_\theta+C_0(6I+\mathcal A)_{ij},
$$
其中 $\mathcal A$ 是邻接阵。$H_r\ge0$ 由角度正系数展开。$H_r$ 及 $U_i$ 均一致有界。确实固定其余角，对所涉一点或两点展开相接边的作用，每个角的积分至少需要该点 $a$ 次邻边因子才能非零。连同读数中的 $r_i^a$ 可提取 $r_i^{2a}\le q_i^a$，余下绝对级数及条件配分倒数一致有界。

$B_r$ 实对称正半定，非相邻异点由条件独立得 $B_r(i,j)=H_r(i,j)$。取 $C_0$ 固定充分大，相邻处 $B_r(i,j)\ge H_r(i,j)$，对角也至少为一。因此
$$
          0\le K_{a,q},D_{a,q}\le \mathbb E_{r\mid q}B_r
                       \quad\text{逐项}.                           \tag{2}
$$
避免直接把 $H_r(i,i)$ 放进对角，因为它可随 $q_i$ 变小而很大。

## 多个标记使用同一份振幅

从单位平方半径出发，按固定次序读固定数目普通桥，前面各桥的余图为下一条桥的初图，以 $\nu$ 记其未归一联合律，$q$ 为共同末图。指定其中一条桥，令 $T$ 为该条桥的实际占时。在该条桥取 $2m$ 枚有编号标记，位置 $i_\ell$ 彼此及到全部桥外端的距离至少为 $cd$，$c>0$ 固定且 $cd\ge3$。对任意小 $\delta>0$ 有
$$
  \boxed{\quad
   \int \prod_{\ell=1}^{2m} T_{i_\ell}
       \mathbb E_{r\mid q}\!\left[
           \prod_{j=1}^m B_r(i_{2j-1},i_{2j})^2\right]\,d\nu
                 \lesssim_{c,m,\delta} d^{m(a+2)(p-3+\delta)} .
   \quad}                                                           \tag{3}
$$

确实各对都是非相邻异点，故只须估计 $H_r$，由一致有界性可各去掉一次幂。给定 $r$ 时，记圆周角荷矩为 $C_\theta(A)=\langle\cos(A\cdot\theta)\rangle_\theta$。由 Ginibre 的角度比较
$$
      2 C_\theta(A)C_\theta(B)
                  \le C_\theta(A+B)+C_\theta(A-B)
$$
反复合并。[两份角图](../slow/angle.md#有限图)中使用的任意整数荷比较同样适用。把显式半径乘回并对 $r$ 平均，(3) 中的条件平均至多为固定倍数的
$$
        \sum_{\sigma}
         \left\langle \prod_\ell z_{i_\ell}^{(a\sigma_\ell)}
                       \right\rangle_q
                       \prod_\ell q_{i_\ell}^{-a},                 \tag{4}
$$
$z^{(+a)}=z^a,\ z^{(-a)}=\bar z^a$，各对内 $\sigma_\ell$ 异号。这里仅将同一份角图上的乘积合并，振幅律没有使用任何序关系。

按[真实时间切口](../tensor/cut.md#原格点恒等式)分开 $2m$ 枚标记的全部先后次序，先放下逆幂。接回原图以后，每个标记点有 $a+2$ 枚腿。其中末图的 $a$ 枚同号腿不能互配，其余两枚各自接前后段，亦不在这一点内部配对。故所有项都是这些根均无自配的配对权，另有固定数目的普通外腿。时间切口和余图读数的规范只给固定倍数。把各根及普通外腿分别涂上互异的共纵轴零方向，每种保留配法的收缩系数都有固定正下界，其余配法非负。

逆幂只另付常数。确实固定全部步列、边数和配对，末图在每个标记点有至少 $a$ 个接合，因为 $a$ 枚同号标签各自都需要一次接合。若该点已读的桥段共用 $n$ 次接合，余下 $h\ge a$ 次，则由[单纯形份额](../../large-charge/heisenbergmark.md#球面配对与份额)，$q_i$ 服从 $\operatorname{Beta}(N/2+h,n)$，各点条件独立。于是
$$
           \mathbb E[q_i^{-a}\mid\text{步列、边数及配对}]
                              \le C_a(1+n+h)^a .
$$
接回以后 $n+h$ 是该点的总接合数，按[指定配对的单边重数 (2)](../reconnect/edgecount.md#结论)对全部标记点同时吸收。

最后在原图用[分离高荷上界](../armmass/commonthird.md#结论)，各根的级数为 $a+2$，平滑参数取 $\rho>3-p$，每根至多付
$$
    C B(\lfloor cd\rfloor)^{(a+2)/2}\le
                       C_{c,\delta}d^{(a+2)(p-3+\delta)/2},
       \qquad B(l)=\max_{1\le j\le l}(j/l)^\rho b_j .
$$
普通外腿只付常数。这证明 (3)。若在高荷界的第一种价格中还能利用普通二点的下界，则可在 (3) 另获改进。

## 先求联合例外，再去掉振幅

在 $\nu$ 及共同末图的一份振幅 $r$ 上，对每一固定维数 $k$ 取
$$
     A_D=\sqrt{T|_D}B_r\sqrt{T|_D},\qquad
     \lambda_D=\|A_D\|_{\rm op},\qquad
     \sigma=\gamma_k(a)+(a+2)\delta/2 .
$$
选 $\lambda_D/d^\sigma$ 最大的 $D$，记 $\lambda=\lambda_D>0$。由[磁算子的分散论证 (5)](../arrival/pathnorm.md#用最大特征值排除集中)，取非负单位最大特征向量 $v$，在 $D^2$ 上用边律 $v_i A_D(i,j)v_j/\lambda$。固定 $m,\delta$，$c$ 充分小且 $d\ge3/c$ 时，独立抽 $m$ 对至少有一半概率满足 (3) 的分离条件。这里仅须 $B_r$ 正半定且各项非负。Cauchy 消去 $v$ 得
$$
      \tfrac14\lambda^{2m}
          \le \sum_{\rm 分离}\prod_{\ell=1}^{2m}T_{i_\ell}
                        \prod_{j=1}^m B_r(i_{2j-1},i_{2j})^2 .
$$
对每个固定 $D$，右侧在联合律中的积分由 (3) 至多为 $C d^{2m\sigma}$。有限小 $d$ 用迹上界。故最大比值超过 $C R^\delta$ 的联合质量至多为 $C_{m,\delta}R^{5-2m\delta}$，可先取 $m$ 任意大再取 $c$。

除去至多 $C_{m,\delta}R^{9-2m\delta}$ 的桥质量，给定桥后上述例外振幅的概率不超过 $R^{-4}$。例外振幅上仍有 $\lambda_D\lesssim R^3$，因为 $T\le1$、$B_r$ 对角一致有界。故在余下桥上，把算子取振幅平均，所有胞的界仍成立，即对 $\bar B_q=\mathbb E_{r\mid q} B_r$ 仍有
$$
          \|\sqrt{T|_D}\,\bar B_q\sqrt{T|_D}\|
                          \lesssim R^\delta d^\sigma.
$$
对每一条指定桥的时间分别作此估计，所用 $\bar B_q$ 不变。由正半定性和
$\|\sqrt T\,\bar B_q\sqrt T\|=\|\bar B_q^{1/2}T\bar B_q^{1/2}\|$ 的次可加性，得到全部指定桥的总时间版本。由 (2) 逐项比较即可换成所求两种核。

## 取任意时段

由[切边分解与求并](../arrival/pathnorm.md#任意固定数目的时段)，对一条桥上所有以完整停留为单位的有限段并集都有上述界。确实每个切口只须指定边及朝向，有多项式个表，先读保留的各段，再接回其余段时总质量至多一。预先提高 $m$ 即可支付。

对部分停留，先删去所有不完整的停留得到图 $q'$，再恢复得到 $q\le q'$。只改变有界数目位置，记为 $J$。在 $J$ 外非相邻异点，按角度展开中未归一系数的非负性与有限星的配分比，
$$
        \bar B_q(i,j)=D_{a,q}(i,j)\lesssim D_{a,q'}(i,j).
$$
相邻及对角项用统一有界性，$T^I\le1$ 时这一部分的算子范数有界。因此 $J$ 外的主块已有所需上界，$J$ 内按迹上界，按正半定性合并即可。最后用[单点的占时律](../armmass/sweep.md#指定一点的条件占时)，在整条桥上同时取末图余量至少 $R^{-C_M}$，故对数时间只多付 $C'_M\log(2R)$。预先取 $(a+5)\delta<\epsilon$ 就得到 (1)。

这项估计要求每张矩阵内所有项都用同一个 $I$。在[外段密度比](outer.md)中若随两个时间标记改变 $I$，还不能直接代入。
