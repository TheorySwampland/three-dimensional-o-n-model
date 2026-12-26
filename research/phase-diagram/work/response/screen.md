# 真实半径下的自由内盒与小增压时的指数衰减区间

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定 $2\le N<\infty$，取 $\beta\in\mathcal D_N$，$m_*(\beta)=0$。记 $\pi$ 为零场周期极限，$G(y)=\pi(s_0\cdot s_y)$，$P(d)=G(de_1)$，$X_d=\sum_{y\in Q_d}G(y)$。$g$ 用[化学势体增压](../neutrality/plateau.md)，实场体增压改记为 $H(h)$。记
$$
       M(h)=H'(h),\qquad \chi(h)=M(h)/h,\qquad
       h(d) M(h(d))=d^{-3},\qquad C(d)=\chi(h(d)).
$$

## 结论

存在常数 $c_0,c_1,C_1>0$，对所有大 $R$，令 $a=R^3g(1/R)$。则在
$R\le d\le c_0 R/\sqrt a$ 的整数距离上有
$$
   \boxed{\qquad
          \sup_{|y|_\infty\ge d}G(y)
                \le C_1 d^{-3} C(R)e^{-c_1 d/R}.
      \qquad}                                                       \tag{1}
$$
这里的区间只在 $a$ 足够小时非空。因而 $R\le l\le d$ 时有
$X_d-X_l\lesssim C(R)e^{-c_1 l/R}$，必要时减小 $c_1$。在[已知可换零场方和](../neutrality/plateau.md#回到严格零场的方和)的范围能将 $C(R)$ 换成 $X_R$。特别地，由轴下界 $P(d)\gtrsim d^{-2}$，在 $a$ 充分小时
$$
       \boxed{\qquad
                 a\gtrsim [1+\log_+(C(R)/R)]^{-2}.
              \qquad}                                              \tag{2}
$$
这是[棋盘铺盒](../neutrality/tile.md)给出的全尺度三次对数估计的一种细化，仍允许某些半径上 $a$ 很小。与[实场壳层后撤场](../neutrality/shoulder.md)相比，(1) 没有加上正的幂次尾项，所覆盖的是较短的距离区间。

## 同一条开放配对路

固定一张内部平面，$r_i=\sqrt{X_i^2+Y_i^2}$。在零场表 $r$ 上，用诱导子图 $U$ 中边强 $\beta r_i r_j$ 的自由 XY 图定义
$$
     T_U^r(x,y)=r_x r_y
                      \langle\cos(\theta_x-\theta_y)\rangle_{U,r}.
$$
先抽原图真实表，再在内盒对角度取自由核。则有固定整数 $A$，使 $U=Q_{A d}$ 时，对全部 $x,y\in Q_d$，
$$
       \boxed{\qquad
              \frac1N G(y-x)\ \le\ \pi T_U^r(x,y)
                     \ \le\ \frac2N G(y-x).
            \qquad}                                                \tag{3}
$$
这里用不到原 $O(N)$ 图关于普通键的单调性。

在装得下全部固定盒的大偶环面上，给定平面外坐标，条件角图是全环面上的零场 XY。其带 $X_x X_y$ 插入的实配对链，按原零场记录平均后，逐路就是全模型的第一色链。确实，按边展开各个实坐标后，在点上先分出平面半径和两块的单位方向。若前两色分别出现 $2k,2l$ 次，则每份这两色的配对在圆周积分中乘
$$
               \frac{r^{2(k+l)}}{2\cdot4\cdots 2(k+l)} .
$$
平面外坐标的配对照常取。积分半径后，由球面矩公式得到全模型逐配对权。奇次数项消失，空积为一。$N=2$ 无需分块。条件配分的归一化由原记录律消掉，故可同时限定整条开放链的访问点。三种描述都只标记同一根实轴。

对固定表删去 $U$ 外所有键。原角图中未离开 $U$ 的开放链，其权逐条不减。用[沿步列扣时间](../xy/segment.md)，链上耦合不改，每条链的角配分比为削弱后除以原值。删边使这个比不减，因为削弱图里被删键的点积及端点因子都不大于未削弱图的相应量，这是圆周 Ginibre。故平均后的 $T_U^r$ 至少为原图中留盒链的点积质量乘 $2/N$。另一方面 $T_U^r$ 不大于条件全环面核，给 (3) 的上界。

对离盒损失，用[实配对触面式 (6)](../../../ising-to-o-n/work/continuity/real-wick.md#反射图和二阶球谐)。每张盒面取通过它的整点镜及其周期对面，先在大环面作反射，再送体积。离盒必触及其一，故总体损失至多 $6P(2(A-1)d)$。由[轴值比例下降](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)，这至多为 $C A^{-1}P(4d)$。对 $|y-x|_2\ge d$，由[普通二点实空间旋转](../neutrality/transverse.md#结论)、$|y-x|_2\le\sqrt{12}d$ 及 $P(4d)\gtrsim d^{-2}$，有 $G(y-x)\gtrsim P(4d)$。对更短的位移，同一估计在其自身尺度给 $G(z)\gtrsim P(\lceil |z|_2\rceil)$，有限多个小距离用点积严格正。于是取 $A$ 充分大就得到 (3)。各固定盒的 $T_U^r$ 都是连续读数。

## 不丢掉加实场的增压

对充分大的整数 $d$、任意 $h,\mu>0$，有
$$
 \boxed{\quad
    \log\!\left(1+c h^2 d^6 e^{c\mu d}P(d)\right)
             \lesssim d^3 [g(2\mu)+H(2h)].
   \quad}                                                           \tag{4}
$$
取上节的 $U$，令 $s=2Ad+1$，在边长 $n=2^k s$ 的周期盒中按 $U$ 平铺。固定一张零场平面半径表，记 $Z_r(\mu,h)$ 为角度配分，化学势沿第一格轴，实场作用为 $h r_i\cos\theta_i$。有
$$
    \frac{Z_r(\mu,h)}{Z_r(0,0)}
        \ \ge\ \prod_{U'}\frac{Z_{r,U'}(\mu,h)}{Z_{r,U'}(0,0)} .
$$
对 $Z_r(\mu,h)/Z_r(0,h)$ 用[纯虚相位的单调性 (2)](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)，对 $Z_r(0,h)/Z_r(0,0)$ 用圆周加场后的普通点积不减。故删去全部盒间键给出同向的下界。第二个比值保留下来，盒内分母就不需支付实场代价。

每个盒在中心第一轴两侧取两个半径 $\lfloor d/32\rfloor$ 的小立方盒，中心为 $\pm\lfloor d/4\rfloor e_1$ 的相应平移。记其为 $U'_+,U'_-$。角 Fourier 展开中取无场腿一项，再取两枚异号场腿，一枚在每个小盒。两种方向相加，盒内偏移为梯度，故下界为
$$
          F_{U'}=1+c h^2 e^{c\mu d}
                \sum_{x\in U'_-,\,y\in U'_+} T_{U'}^r(x,y).
$$
此读数在三个中面反射下不变。对原零场真实记录平均，用[零场棋盘 (3)](../neutrality/tile.md#先作条件角比较再作零场棋盘)得到 $\mathbb E_n\prod F_{U'}\ge(\mathbb E_n F_U)^{n^3/s^3}$。按 (3) 及上一节的角误差，每个所取点对满足 $\pi T_U^r(x,y)\gtrsim P(d)$。另一方面原始条件配分比在零场记录下的均值正是整个模型的配分比，取对数后除以体积，极限至多为 $[g(2\mu)+H(2h)]/2$，由[联合凸性 (6)](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)。立方盒可以用单步算子范数上界，按[棋盘铺盒末段](../neutrality/tile.md#读出体增压)在迹中留一步。由此得 (4)。

## 参数的选取

在 (4) 取 $2\mu=1/R$，$h=h(d)$。由 $H(2h)\le4 hM(h)$ 及 $h^2=(d^3 C(d))^{-1}$，
$$
      P(d)\lesssim
             \frac{C(d)}{d^3}\exp\big[C a(d/R)^3-c d/R\big].
$$
取 $c_0$ 充分小，指数至多 $-c d/(2R)$。此时 $R\le d\le R/a$，故[实场平台](../neutrality/plateau.md#增压与定荷能)给 $C(d)\lesssim C(R)$。反射将其传至全部方向，得到 (1)。在右端距离取 $d=\lfloor c_0R/\sqrt a\rfloor$，用[轴向割下界](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)即得 (2)。
