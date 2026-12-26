# 两侧成块的完整远记录与整面转角

**条件推导，待复核。** 取三维临界自由 XY，假定标准柱曲率有界，在[同缝极限](central.md)的密度一尺度上工作。令 $X=X_0$ 为第零层全部真实角，$S_\pm$ 为[两侧插入](separation.md)中的各自整个区域，$Y$ 为两侧的联合自旋记录。允许取任意子记录。$\tau_u$ 是第零层按 $u f(x/R)/\sqrt{M_R}$ 平移，$f$ 为固定实光滑紧支函数。记 $K(x,dy)=\Pr(Y\in dy\mid X=x)$。

## 结论

对每个固定实 $u$，有
$$
 \boxed{\begin{aligned}
  \mathbb E\|K(\tau_u X,\cdot)-K(X,\cdot)\|_{\rm TV}&\longrightarrow0,\\
  \mathbb E\left|\left.\partial_u
            \log K(\tau_u X,Y)\right|_{u=0}\right|^2&\longrightarrow0 .
 \end{aligned}}                                                     \tag{1}
$$
对数取相对于不依赖 $X$ 的固定参考律的密度。第二行即条件 Fisher 信息在**未归一化**的角速度 $f(x/R)$ 下为 $o(M_R)$。原面本身的信息为 $4M_R\int|\nabla f|^2+o(M_R)$。还可在 $Y$ 以外无偿读入第零层的一切对所用平移不变的记录 $H(X)$。对于任意固定有限张测试的整面得分向量 $\mathbf Z$，若 $H$ 对这些测试的转动都不变，$g$ 为有界连续函数，则
$$
  \boxed{\qquad
    \mathbb E[g(\mathbf Z)\mid Y,H(X)]
             =\mathbb E g(\mathbf Z)+o_{L^2}(1).
  \qquad}                                                           \tag{2}
$$
例如可读尽第零层测试支撑外的一切真实角。此处两侧各有固定倍数的横向范围，未给出两侧同时为整个无限半空间时的断言。

## 用分隔面把任意远端核变成有界记录

由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，给定 $X$ 后两侧独立，且各条件核的得分均值为零。故 (1) 的两行分别只需对 $S=S_+$ 证明，另一侧用反射。取包围 $S$、距它至少 $c'R$、仍在时间 $t\ge c'R$ 的有限分隔面 $B$，其直径至多 $C'R$。给定 $B$ 后，$S$ 内记录与 $X$ 条件独立。

由[分离对齐估计 (1)](../../ising-ii/annulus/twist.md#有限图定理)，有 $S,B$ 两组的概率参考律 $\nu,\lambda$ 满足
$$
           \Pr(Y_+\in dy,X_B\in dz)\le C_0\nu(dy)\lambda(dz) .       \tag{3}
$$
具体地，在两组的互不相交的 $c''R$ 邻域取自由边界，分别在其内部取边缘律。所需正交代价由各组分片到固定小比例的盒并用标准柱界控制，常数依赖 $c,C$。这一步不要求参考律就是实际边缘。

写 $p=d\Pr(X_B\in\cdot)/d\lambda$。给定 $z$ 后 $Y_+$ 的密度记为 $h_y(z)$，参考律取 $\nu$。在 $p(z)\ge\epsilon$ 上 (3) 给 $0\le h_y(z)\le C_0/\epsilon$，而 $\Pr(p(X_B)<\epsilon)\le\epsilon$。于是 $K_+(X,dy)$ 在好集上的贡献是
$$
    \mathbb E[h_y(X_B)\mathbf 1_{\{p(X_B)\ge\epsilon\}}\mid X]\,\nu(dy).
$$
固定 $\epsilon$ 后，对各个 $y$ 用[有界预测不变性 (1)](invariance.md#结论)，再按 $\nu$ 积分，知好集贡献的平移差趋零。坏集未平移时的总质量期望至多 $\epsilon$，平移后的总质量期望由换元和 Cauchy 至多 $C_u\sqrt\epsilon$，因为[平方根似然](likelihood.md#凸性和换元)有一致四次矩。送 $\epsilon\downarrow0$，得第一行。

## 从总变差到条件 Fisher 信息

本节改用[半图归一化](../screen/boundary.md#半图归一化)的参考律 $\mu$。先作对称有限自由盒，$\mu$ 取该半图的 $Y_+$ 边缘。记
$$
 r_y(X)=\frac{dK_+(X,\cdot)}{d\mu}(y),\qquad
 A_y(s)=L_s\,r_y(\tau_s X),\qquad L_s=L_R(s).
$$
这里 $K_+$ 是只取正侧的核。若中央层平方根密度为 $\Omega$，则 $\Omega r_y=N^{-1}p_y$ 恰为半图给定远角 $y$ 的面向量。因此[逐频率上界 (1)](../screen/boundary.md#面上的向量)给出每个固定 $j$ 的界
$$
   \int\mathbb E\sup_{|s|\le2}|A_y^{(j)}(s)|^2\,d\mu(y)\le C_j .
                                                                        \tag{4}
$$
先对每个 $s$ 用平移后的 Haar 二阶范数和 Parseval，再用上一阶导数的一维 Sobolev 界取上确界。尺度因子由 $M_R\asymp\log R$ 抵消。$L_s$ 也同样有界。

为说明 (4) 在无限层适用，固定 $R$ 取半图边缘的一个弱极限 $\mu$。有限组远自旋边缘相对 Haar 的密度由局部 Gibbs 公式一致正、有界且等度连续，故可取一致收敛。对每个有限盒，$r_y(X)$ 可在 $y$ 上以光滑局部窗的平均逼近，误差固定 $R$ 时一致于外盒。这是因为给定 $X$ 及再给定 $Y_+$ 之外的自旋后，$Y_+$ 的局部 Gibbs 密度有同样的界。局部窗的预测按[半图逼近](../screen/boundary.md#无限整面的实际读数)收敛，固定参数平移仍收敛。因此 $A_y(s)$ 的有限参数律在 $X,\mu$ 的乘积下收敛。由 (4) 的全阶紧性及下半连续性，(4) 在极限仍成立。各平移轨道有光滑版本，亦可由局部 Gibbs 密度比的条件平均得到。

对 $|s|\le2$ 固定，(1) 第一行与 $L_s^2$ 一致可积给
$$
    \int\mathbb E|A_y(s)-r_y(X)L_s|\,d\mu(y)\to0 .
$$
左端函数之差记为 $B_y(s)$，即 $A_y(s)-r_y(X)L_s$。由 (4) 及 $\int r_y(X)d\mu(y)=1$，任意固定阶导数的上确界在乘积律下有一致一阶矩。于是
$$
   \int\mathbb E\sup_{|s|\le1}|B_y^{(j)}(s)|\,d\mu(y)\to0
                                                     \quad(j=0,1,2).  \tag{5}
$$
对零阶先用固定网格和一阶导数，再送网格步趋零。对高阶用固定步长差商和上一阶导数的 Taylor 余项，逐次略缩区间。

对 $[-1,1]$ 上正的光滑函数 $a$，有
$$
       \frac{a'(0)^2}{a(0)}\le
               C\left(|a'(0)|+\sup_{|s|\le1}|a''(s)|\right).          \tag{6}
$$
沿下降方向走 $\min(1,|a'(0)|/\sup |a''|)$ 即得。对 $a=A_y$ 用 (4)、(6)，得 $A_y'(0)^2/r_y$ 在乘积律下二阶矩一致有界。而
$$
  \int \frac{B_y'(0)^2}{r_y}\,d\mu(y)
        =\int\frac{A_y'(0)^2}{r_y}\,d\mu(y)-L'_0{}^2 ,
$$
故左端作为 $X$ 的非负函数有一致二阶矩。由[似然的局部光滑收敛](likelihood.md#真实角的统计试验)，可以删去任意小概率的 $X$ 使 $1/L_s$ 的前两阶导数及自身在 $[-1,1]$ 上一致有界。在余下的 $X$ 上将 (6) 用于
$a(s)=r_y(X)+B_y(s)/L_s=r_y(\tau_s X)$，积分后由 (5) 趋零。删去的部分由上述一致二阶矩控制。此即 (1) 第二行。

## 保留任意不变的面记录

取任意 $|F(Y,H)|\le1$，令 $r(X)=\mathbb E[F(Y,H)\mid X]$。由 $H$ 不变与 (1) 第一行，$r\circ\tau_u-r$ 在 $L^1$ 一致趋零。换元故给
$$
          \mathbb E[L_R(u)^2 F(Y,H)]=\mathbb E F(Y,H)+o(1).
$$
用[真实角的似然展开](likelihood.md#真实角的统计试验)以及似然平方的一致可积性，任意 $0\le F\le1$ 和得分联合子列极限中，按 $F$ 加权后的得分矩母函数等于原高斯矩母函数乘权的期望。因而对 $g$ 的条件均值有 (2) 的 $L^1$ 收敛，按有界性得 $L^2$ 版本。
