# 一次定荷的正交轴差与一张全层测试

研究推导，待复核。取零场有限连通横图，横竖边正耦合，竖边强 $\beta$，按层重复。固定 $3\le N<\infty$。写 $z=X+\mathrm i Y$，$U$ 为第三根正交轴，$d=X+\mathrm i U$。用[严格荷凸性](../../../ising-to-o-n/work/continuity/charge-face.md)的 $\lambda_j,E_j$，取任意 $q\ge1$，$\psi_q$ 是第 $q$ 荷的单位首态。下列读数只在一层上取，测度是 $|\psi_q|^2$ 乘原先验。令
$$
    D_q(f)=\langle X_f^2-U_f^2\rangle_q,\qquad
    X_f=\sum_i f_i X_i,\qquad
    F(f)=\langle \exp(d_f)\rangle_q .
$$
用 $e_i$ 表位置指标的单位向量。$D_q(e_i)\ge0$，且
$$
 \boxed{\quad
       \left(\sum_i f_i \sqrt{D_q(e_i)}\right)^2\le q D_q(f)
                         \qquad(f_i\ge0).
       \quad}                                                       \tag{1}
$$
这给[实一荷过点](density.md#一个实首向量)的同层下界一个含荷数的版本。无需向 $\psi_q$ 加实场选择方向。该式只比较非负窗，对一般 $q$ 未得到[一荷核 (1)](bridge.md#核的上下界)那样的单一秩一扣除。

## 端点与零平方方向

$F(f)$ 恰为次数不超过 $2q$ 的偶多项式，系数非负，$F(\mathrm i f)$ 实稳定。先用很长的有限自由柱，两端同一水平位置 $a,b$ 分别插入 $z_a^q,\bar z_b^q$，在中层加 $d_f$ 源，以零源的带标签积分归一。作实球面配对，每条边传递单位矩阵。因 $d,z,\bar z$ 三个内部向量的双线性自乘都是零，任何两枚 $d$ 标签不能相连，其它非零内积均正。每枚 $d$ 必须接到端点，两端各接到同样多枚，故得次数和系数断言。由[实锥场的多项式逼近 (1)](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)，可对三种方向 $z,\bar z,d$ 同时施加独立的右半平面源。确实每一种方向都为 $X+\mathrm i V$，$V$ 为一根实横轴，代入时间坐标 $\mathrm i p$、空间坐标 $\mathrm i pV$ 满足闭锥代换。先补正实 $X$ 场，再取极限。对两端源各作 $q$ 次微分后特化为零，保留稳定性。非零常数项排除了恒零。取 $f\mapsto\mathrm i f$ 时利用偶性即可。将两头各自送远，首态投影给 $F$，次数一直有同一上界，故这些性质传到极限。$\psi_q$ 的模平方在 $U$ 反号下不变，因此二次项就是 $D_q(f)/2$。

## 一阶倒根和

对非负窗 $f$ 写
$$
         F(t f)=\prod_{j=1}^q (1+\lambda_j(f)t^2),\qquad
         \lambda_j(f)\ge0,\qquad L(f)=\sum_{j=1}^q\sqrt{\lambda_j(f)} .
$$
实稳定性和 $F(0)=1$ 给出这个分解，缺少的次数补零。在非负锥上有
$$
 \boxed{\quad
      L(f+g)\ge L(f)+L(g),\qquad
      \sqrt{D_q(f)/2}\le L(f)\le\sqrt{qD_q(f)/2}.
       \quad}                                                       \tag{2}
$$
后两式只用二次项。前式蕴含 (1)，还允许先按多种小窗算倒根再相加。

为证第一式，将 $F(\mathrm i x f+\mathrm i y g)$ 齐次化到该二元多项式的实际总次数，以 $(x,y,s)=(1,1,0)$ 为双曲方向。常数情形直接成立。顶次项在此方向非零，因为其系数同号。沿此方向有实根性来自稳定性，齐次参数 $s=0$ 用连续性。按[三元确定行列式表示](../resample/determinant.md#每张源表可以分别带符号)所引的 [Helton–Vinnikov 定理](https://arxiv.org/pdf/1411.1661#page=1)，可取实对称矩阵 $A,B,C$ 使
$$
       F(\mathrm i x f+\mathrm i y g)
                 =\frac{\det(C+x A+y B)}{\det C},
             \qquad A+B=I,\quad A,B\succeq0.
$$
后一个条件因为正象限在顶次项的同一非零分支。由常数项 $C$ 可逆。于是
$$
   2L(f)=\operatorname{tr}|A^{1/2} C^{-1}A^{1/2}|,\quad
   2L(g)=\operatorname{tr}|B^{1/2} C^{-1}B^{1/2}|,\quad
   2L(f+g)=\operatorname{tr}|C^{-1}|.
$$
例如第一式只用 $\det(I+x C^{-1}A)=\det(I+x A^{1/2}C^{-1}A^{1/2})$ 及原多项式的正负配根。以 $C^{-1}$ 的正部、负部分开做迹范数三角，第一式右端至多是 $\operatorname{tr} A|C^{-1}|$。另一个相加即得 (2)。

## 荷间距与单点读数

写
$$
       u_q=(E_{q+1}-E_{q-1})/2,\qquad
       \gamma_q=E_{q+1}-2E_q+E_{q-1}>0 .
$$
则
$$
     \sum_i D_q(e_i)
             \le \frac{q\cosh u_q}{2\beta(1-e^{-\gamma_q/2})}.       \tag{3}
$$
事实上[带偏移的层差 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/spacing.md#一复旋转后的高斯平移)用偏移 $u_q$ 及 $X_f$，在首向量取二阶项得
$$
  2\langle X_f\psi_q,(1-P_{u_q})X_f\psi_q\rangle
                     \le (\cosh u_q)\|f\|_2^2/\beta.
$$
$X_f\psi_q$ 仅在相邻荷，故
$D_q(f)\le\|X_f\psi_q\|^2\le(\cosh u_q)\|f\|_2^2/[2\beta(1-e^{-\gamma_q/2})]$。
在 (1) 取 $f_i=\sqrt{D_q(e_i)}$ 即得。这里的偏移范数和间距正性均不需有序性。

在周期截面 $D=L^2$ 上若 $u_q$ 留在正紧区间的有界邻域，(3) 给出 $D_q(e_i)\le C q/[D(1-e^{-\gamma_q/2})]$。尤其在 $D\gamma_q/q\to\infty$ 的稀荷列上单点正交轴差趋零。对量级为 $D$ 的荷，单有 (3) 不能控制局部响应。
