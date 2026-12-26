# 逐层随机加入球冠给出余张量的次线性矩增长

**研究推导，待复核。** 取[全场空间转动](rotation.md)的临界设定，三维最近邻零场铁磁单位球面，固定有限 $N\ge3$。先在偶周期磁化率端点 $\beta_*$ 取偶周期热力学极限，再在 W 和可积二荷纪录上取共同子列。以下只在连续极限工作。允许任意正 Yukawa 混合磁核 $G$，只用
$$
                G(x)\le C |x|^{-\rho}\qquad(0<|x|\le1),
                              \qquad 1<\rho<3/2 .
$$

## 结论

在每个固定紧盒 $K$ 上，对支在其中的有界实测试 $f$ 和实对称无迹色矩阵 $T$，有
$$
 \boxed{\quad
         \|E_T(f)\|_p\le C_K\|T\|_{\rm HS}\|f\|_\infty
                      \big(p^3\log(2+p)\big)^{\rho/(3+\rho)}
                                \qquad(p\ge2) .
      \quad}                                                        \tag{1}
$$
这里 $E$ 为[独立剩余张量](../frequency/residual.md#等式)。因 $3\rho/(3+\rho)<1$，任意有限表的余张量有所有实指数矩。于是全部磁 Wick 平方的正极点都不能再来自余张量，哪怕质量谱总数无穷。没有从这一矩界直接推出 $E=0$。

取两根正交轴 $a,n$，令 $T=aa^\top-nn^\top$。记
$$
         Z=D_T-\frac\alpha2{:X_a^2:}
                  =E_T-\frac\alpha2{:X_n^2:}.
$$
我们将证明 (1) 右侧也控制 $\|Z(f)_+\|_p$，但这时只用 $0\le f\le1$。由第二个表达式，给定 $E$ 时 $Z(f)$ 的条件均值为 $E_T(f)$，故 Jensen 把正部估计传给余张量。交换两色再得负部。任意实窗拆正负部，矩阵按特征基分解即可。下面用到的读数从光滑窗扩到有界可测窗均可在固定阶范数下完成，例如由[二荷阶乘界 (2)](../frequency/residual.md#阶乘增长)和有界区上 $G^2$ 的局部可积，作一致有界的几乎处处逼近。

## 两种矩代价

对支在固定紧盒的有号 $v$，令
$$
                       H_v=\sqrt{|v|}\,G\sqrt{|v|}.
$$
有
$$
          \|Z(v)\|_p\le C\left(
                    p\|H_v\|_{\rm op}+\sqrt p\|H_v\|_{\rm HS}\right).
                                                                    \tag{2}
$$
先看含实部 $D_T$ 的复二荷 $D_{\mathbb C}$。[平面永久式 (1)](../frequency/permanent.md#一侧全用磁腿另一侧的二荷阶乘界)在 $k$ 正 $k$ 负各点按 $|v|$ 积分，右侧的永久式恰为标准圆复高斯场 $P=(X_a+\mathrm i X_n)/\sqrt2$ 的平方窗 $:P^2:(|v|)$ 的 $2k$ 次绝对矩。去掉对角后取限按[二荷乘积的积分](../polar/moment.md#极限的乘积)，高斯侧也无对角项，因为 $G^2$ 在有界区可积。故
$$
         \|D_{\mathbb C}(v)\|_{2k}
                   \le \sqrt{2\mathrm e}\alpha\,
                           \|{:P^2:}(|v|)\|_{2k}.
$$
每个实高斯中心二次型 $\sum_j\lambda_j(\xi_j^2-1)$ 的 $p$ 阶范数至多为
$C(p\|\lambda\|_\infty+\sqrt p\|\lambda\|_2)$，其中 $\xi_j$ 是独立标准正态。确实在 $|t|\|\lambda\|_\infty\le1/4$ 时，对数矩母函数至多 $C t^2\|\lambda\|_2^2$，用双侧 Chernoff 后积分。高斯平方窗的系数由 $H_v$ 的谱给出，复平方可拆成两轴平方差及旋转后的另一份平方差。有号实高斯平方窗也有同一上界，因在 $L^2$ 算子表示中系数算子为 $H_v^{1/2}\operatorname{sgn}(v)H_v^{1/2}$，其算子范数及 Hilbert–Schmidt 范数都不超过 $H_v$ 的对应范数，后者用 Schatten 范数的 Hölder。按 $Z$ 的第一个表达式即得 (2)。

## 一层上的平方和

平移使 $K$ 落在 $2\le |x|\le C_0$。取充分大的整数 $p$ 和小数 $h$，
$$
               h=(p^3\log p)^{-1/(3+\rho)},\qquad T_*=h^{-\rho}.
$$
在 $1\le r\le C_0+1$ 内取径向层 $r\le|x|\le r+h/4$。单位球面取极大的 $4\sqrt h$ 分离集 $\omega_1,\ldots,\omega_m$，距离用弦长。由面积比较 $m\asymp h^{-1}$。取固定小常数 $\eta>0$，依赖 $C_0$。第 $j$ 份球冠为本层内 $|x/|x|-\omega_j|\le\eta\sqrt h$ 的区域 $B_j$。每份体积至多 $Ch^2$。由
$\omega_j\cdot u=1-|u-\omega_j|^2/2$ 对单位向量成立，$\eta$ 充分小时有
$$
     x\cdot\omega_j\ge r-h/8\quad (x\in B_j),\qquad
     x\cdot\omega_j\le r-h/2\quad
           (x\in \textstyle\bigcup_{i\ne j} B_i\ \text{或}\ |x|\le r-3h/4).
                                                                    \tag{3}
$$

记 $Y_j=Z(f\mathbf1_{B_j})$。则
$$
 \boxed{\qquad
       \left\|\left(\sum_{j=1}^m Y_j^2\right)^{1/2}\right\|_p
                 \le C p h^{2-\rho/2}=:L .
             \qquad}                                                \tag{4}
$$
对实单位向量 $b\in\mathbb R^m$，置 $v=\sum_j b_j f\mathbf1_{B_j}$。有
$$
        \|H_v\|_{\rm op}\le C h^{2-\rho/2},\qquad
        \|H_v\|_{\rm HS}^2\le C h^{5-2\rho}.
$$
为证第一项，只需控制 $\sup_x \int G(x-y)|v(y)|\,dy$，$x$ 限在本层即可。单份球冠在距 $x$ 约 $\sqrt h$ 以内的积分至多为 $C h^{2-\rho/2}$，因为本层落在半径 $s$ 的球内的体积至多为 $C\min(s^3,h s^2)$。这由逐半径的球面面积或球冠公式给出。其余按距离 $d\gtrsim\sqrt h$ 作二进分档，每档至多 $C d^2/h$ 份球冠，各付 $C h^2 d^{-\rho}$。用 $\sum b_j^2=1$，合计费用再按档求和即得上界，因为 $\rho>1$。第二项用 $2|v(x)v(y)|\le v(x)^2+v(y)^2$，$\|v\|_2^2\le C h^2$，再用本层体积界给 $G^2$ 的行和至多 $C h^{3-2\rho}$。这里用到 $2<2\rho<3$。

因此 (2) 右侧至多为 $C p h^{2-\rho/2}$，因为 $p h^{\rho-1}\ge1$。在单位球面取 $1/2$ 网，点数至多 $5^m$，每一向量的模至多为网中最大投影绝对值的两倍。由 $m\lesssim p$，对网中所有点的 $p$ 次矩求和再开根即得 (4)。

另一侧的估计不取绝对值。记 $V$ 为前面各层的读数和，前面只取到半径 $r-3h/4$。令 $S$ 为本层任意一批编号，
$$
                  X_S=V+\sum_{i\in S}Y_i .
$$
当 $j\notin S$ 时，(3) 及[任意分面的单侧预测 (1)](rotation.md#任意方向的单侧上界)给
$$
      \boxed{\qquad
         \mathbb E\big[(X_S)_+^{p-1}Y_j\big]
             \le C h^{2-\rho}\,
                         \mathbb E (X_S)_+^{p-1}.
         \qquad}                                                    \tag{5}
$$
这里取 (3) 两个切向高度之间的中面，$G$ 在相应正距上的代价至多为 $C h^{-\rho}$。使用 $f\ge0$，且可先截断非负测试再用高矩放开。所有常数对本层的共同旋转和以前的选择一致。

## 按个数平均

用 $\mathbb E_k$ 表对 $m$ 个编号中均匀 $k$ 元子集的平均，令
$$
             R_k=(\mathbb E_k\mathbb E (X_S)_+^p)^{1/p}.
$$
在 $0\le k<m$ 时，
$$
 \begin{aligned}
 R_{k+1}^p-R_k^p\le{}&
       C p h^{2-\rho} R_k^{p-1}\\
     &+ C p^2 L^2
             \left(\frac{R_k^{p-2}}{m-k}
                         +\frac{R_{k+1}^{p-2}}{k+1}\right).
 \end{aligned}                                                      \tag{6}
$$
确实先均匀选 $S$，再从补集均匀选 $j$。对 $(X_S+Y_j)_+^p$ 作 Taylor 展开，一次项按 (5)。余项以
$$
     p^2 Y_j^2\big((X_S)_+^{p-2}+(X_{S\cup\{j\}})_+^{p-2}\big)
$$
上控。第一份在给定 $S$ 时对补集求和，故除以 $m-k$。第二份在给定 $S'=S\cup\{j\}$ 后，$j$ 在 $S'$ 上均匀，故除以 $k+1$。两次都能在相同的 $X$ 下使用整个平方和 (4)，再作 Hölder。这一步保留两端，即使 $Y_j$ 为负也不用比较删去它和保留它时的两个概率律。

取充分大的固定 $C_1$，令
$$
                   k_0=\left\lceil C_1 p^2 L^2/T_*^2\right\rceil .
$$
对于大 $p$ 有 $1\le k_0<m/2$，因为
$p^2 L^2/T_*^2\asymp p^4 h^{4+\rho}$ 趋于无穷且
$p^4 h^{5+\rho}=o(1)$。在 $k_0\le k<m-k_0$ 且 $R_{k+1}>\max(T_*,R_k)$ 时，以 $R_{k+1}^p$ 除 (6)，
$$
     1-(R_k/R_{k+1})^p
       \le\frac{C p h^{2-\rho}}{R_{k+1}}
         +\frac{C p^2 L^2}{R_{k+1}^2}
                        \left(\frac1{m-k}+\frac1{k+1}\right).
$$
由 $p h^2=o(1)$ 及 $k_0$ 的选取，右侧至多为 $1/2$。在此范围有
$1-x\le 2(1-x^p)/p$，$x=R_k/R_{k+1}$。故
$$
  \max(T_*,R_{k+1})-\max(T_*,R_k)
       \le C h^{2-\rho}
               +\frac{C p L^2}{T_*}\left(\frac1{m-k}+\frac1{k+1}\right).
$$
先前未涵盖的大小关系也自动满足。

本层最初和最后各 $k_0$ 个编号直接整批使用 (4)，有
$$
     |R_{k_0}-R_0|+|R_m-R_{m-k_0}|
                  \le 2\sqrt{k_0}L\le C p L^2/T_* .
$$
只需在每一个子集上用 Cauchy 界住添入或删去的和，再用正部的 Lipschitz 性。于是
$$
       \max(T_*,R_m)\le \max(T_*,R_0)
                  +C h^{1-\rho}+\frac{C p L^2}{T_*}\log p.
$$
径向各层的起点相隔 $h$，层数至多 $C/h$。在完整一层之后再开始下一层，以零为初值便有
$$
      \left\|\left(\sum_{\text{所有所取球冠}}Y_j\right)_+\right\|_p
               \le C\big(T_*+p^3 h^{3-\rho}(\log p)/T_*\big)
               \le C' T_* .                                       \tag{7}
$$

## 填回空间

在 $h\mathbb Z$ 上加一份 $[0,h]$ 内的均匀平移，取其中落入 $[1,C_0+1]$ 的点作为各层起点。另把角分离集作一次均匀旋转。于是 $K$ 中每个位置入选的概率都是同一个数 $q_h\gtrsim1$，径向费用是 $1/4$，角向概率由 $m\asymp1/h$ 和单份面积 $\asymp h$ 得到。该随机化与场独立。把 (7) 中的和先对这些选择平均，在随机分布的二阶空间恰得 $q_h Z(f)$，由线性及 (2) 的有界逼近即可。故由 Jensen 得 $\|Z(f)_+\|_p\le C T_*$。这就证明了 (1)。有限多个小阶数直接用 (2)。

由 (1) 对每个 $1<\sigma<(3+\rho)/(3\rho)$ 有
$\mathbb E\exp\{t |E_T(f)|^\sigma\}<\infty$，其中 $t$ 可任意固定。这是极限律的结论，未在增长的矩阶上与格距极限交换。
