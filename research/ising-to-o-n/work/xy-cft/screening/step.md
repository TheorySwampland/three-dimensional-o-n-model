# 一步的普通盒和增长与二点拉普拉斯量

**原格推导，待复核。** 三维最近邻铁磁 XY 取 $\beta_\chi$ 的零场全格自由态。用[同盒亏损](../aperture/drift.md)及[反射正性的牛顿核四点检验](../../continuity/free.md)排除纯牛顿协方差。由质量谱，在任一固定尺度的**一格增量**上就有严格缺口。不需先取伸缩不变的场表或给定全格距极限。

## 结论

置 $G(x)=\langle z_0\bar z_x\rangle$，$Q_r=[-r,r]^3\cap\mathbb Z^3$，$X_r=\sum_{Q_r}G$。$\nabla_{\rm d}$ 用中心一阶差分，$\Delta_{\rm d}f(x)=\sum_{j=1}^3[f(x+e_j)+f(x-e_j)-2f(x)]$，$|x|$ 用欧氏长度。有 $\epsilon>0$ 使所有充分大的整数 $r$ 及充分远的 $x$ 满足
$$
 \boxed{\begin{aligned}
        \epsilon
         &\le r\frac{X_{r+1}-X_r}{X_r}\le 2-\epsilon ,\\
      1+\epsilon
         &\le-\frac{x\cdot\nabla_{\rm d}G(x)}{G(x)}\le C,\qquad
       \epsilon\le\frac{|x|^2\Delta_{\rm d} G(x)}{G(x)}\le C .
       \end{aligned}}                                               \tag{1}
$$
合并[超三半增长 (1)](../aperture/drift.md#结论)，缩小 $\epsilon$ 后
$$
 \boxed{\qquad
    (R/r)^{3/2+\epsilon}\ \lesssim\ X_R/X_r\,
                     \lesssim\ (R/r)^{2-\epsilon}
                              \qquad(1\le r\le R) .
         \qquad}                                                    \tag{2}
$$
特别是沿任意尺度都能用 $G(x)\asymp X_r/r^3$ 于 $|x|\asymp r$，故 $G(Re_1)/G(re_1)$ 夹在常数倍的 $(r/R)^{3/2-\epsilon}$ 与 $(r/R)^{1+\epsilon}$ 之间。(2) 的下幂是区间结论，未将 (1) 中盒和一步的下界提高到三半。

## 每一份聚点的严格不等式

取任意 $r\to\infty$。由[场的紧性与二点收敛 (7)](../../os/field.md#全尺度非退化的等价条件)，可同时取磁场律和位移测度 $X_r^{-1}\sum_x G(x)\delta_{x/r}$ 的收敛子列。位移测度以连续立方体 $[-1,1]^3$ 的质量为一。由已知下幂没有原点接触，按[任意磁二点的质量谱 (4)](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)有径向密度
$$
      C(u)=\frac1{4\pi |u|}\int_{[0,\infty)}
                    e^{-m|u|}\,d\rho(m),\qquad
                  \int\frac{d\rho(m)}{1+m^2}<\infty .
                                                                    \tag{3}
$$
这里把质量平方改写成质量 $m$。

$\rho((0,\infty))>0$。否则实磁分量的协方差为正倍牛顿核，反射正性、矩上界及平移不变性见[原格到磁场](../../os/field.md)。由[牛顿核检验 (1)](../../continuity/free.md#条件和结论)，每个实投影的四阶累积量非负。这与[所有聚点非高斯](../aperture/drift.md)和[四阶判别](../../os/gaussian.md#判别)矛盾。此处只排除质量谱支在单点零，不假设各个聚点已齐次。

记 $M(t)=\int_{[-t,t]^3}C(u)\,du$。在 $t=1$ 处有
$$
 \begin{aligned}
      0<M'(1)
        &=\int_{\partial[-1,1]^3} C(u)\,dS(u)\\
        &=2M(1)-\frac1{4\pi}\int_{[-1,1]^3}\int
                       m e^{-m|u|}\,d\rho(m)\,du<2 .
 \end{aligned}                                                       \tag{4}
$$
第一式来自六面移动，第二式将盒缩回单位大小再微分。允许微分，因为 $v e^{-v}\lesssim e^{-v/2}$ 于 $v\ge0$，所得支配可由 $M(1/2)<\infty$ 积分。对每个 $u\ne0$，还由 (3) 有
$$
    -u\cdot\nabla C(u)-C(u)=\frac1{4\pi}\int m e^{-m|u|}\,d\rho(m)>0,
    \qquad
    \Delta C(u)=\frac{1}{4\pi |u|}\int m^2 e^{-m|u|}\,d\rho(m)>0 .    \tag{5}
$$

## 从位移测度读回一格差分

在每个分离紧集上，$r^3G(x)/X_r$ 以 $x/r$ 为位置的格点值局部一致收敛到 $C$，且每个固定阶的格差乘相应的 $r$ 次幂后收敛到对应导数。具体地，可用有限多片覆盖紧集，使每片有一个正向或反向坐标作为时间，$u_0\ge a>0$。由[联合谱锥 (1)](../../ward/flux/cone.md#联合谱的下界)，取该向单自旋的联合转移测度 $\nu$，在每片插值为
$$
       \frac{r^3}{X_r}\int
          \exp(-r u_0 E+\mathrm i r u_\perp\cdot p)\,d\nu(E,p).
$$
零转移谱对正时间取零。锥使这族在固定复邻域内由
$r^3 G(\lfloor ar/2\rfloor e_1)/X_r\lesssim_a1$ 控制，末项用[轴值上盖 (3)](../../infrared/scale.md#自由态与两个方向的反射)及固定倍率比较。任一局部一致聚点在实部由格点 Riemann 和给出位移密度，故在实开片上只能为 $C$。取较小复邻域用 Cauchy 估计，再作有限差分，得所称收敛。不同片只在格点上使用这些插值。

因而 $r(X_{r+1}-X_r)/X_r$ 沿该列趋于 (4) 的六面积分，棱角重复至多 $O(r)$ 个格点。对任意 $|x|\to\infty$ 取 $r=\lfloor |x|\rfloor$，再令 $x/r\to u$，(1) 的另两项趋于 (5) 对应的比值，$|u|=1$。若 (1) 有任一界不存在，在违反列上作刚才的选择即矛盾。由首项逐格连乘得 (2) 上界。轴值的双边比较由[普通增长历史](../pole/history.md)给出。

只求 (2) 上界时也可以略去全部插值。由 (3) 和正质量，$M(2)<4M(1)$。在任一逼近最坏比值的收敛列上用[盒值换元 (7)](../../os/field.md#全尺度非退化的等价条件)，就有 $\limsup_{r\to\infty} X_{2r}/X_r<4$。

## 各阶拉普拉斯量

对任意固定整数 $k\ge0$，令
$$
         L_j(x)=\frac{|x|^{2j}\Delta_{\rm d}^{\,j}G(x)}{G(x)} .
$$
则当 $|x|$ 充分大时有矩阵序
$$
 \boxed{\qquad
      c_k I\ \le\ [L_{i+j+l}(x)]_{i,j=0}^k\ \le\ C_k I
                               \qquad(l=0,1).
         \qquad}                                                    \tag{6}
$$
由 (2)，对 $t\ge1$，$t^{3/2+\epsilon}\lesssim M(t)\lesssim t^{2-\epsilon}$。因此 (3) 中零质量无原子，正质量支撑又必聚到零，否则 $M(\infty)\le\int m^{-2}\,d\rho(m)<\infty$。以 $r=\lfloor |x|\rfloor$ 按上文取子列，$L_j(x)$ 趋于概率 $e^{-m}d\rho(m)/\int e^{-m}\,d\rho(m)$ 下的 $m^{2j}$ 矩。每个非零多项式在此无限支撑上有严格正的平方积分，插一份 $m^2$ 亦然。按反例列再抽取即得 (6)。阈值和常数均可依赖 $k$，未断言固定一格上同时有所有阶的矩阵正性。
