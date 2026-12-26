# 有向布朗回路上的短距角场

**研究推导，待复核。** [短距角场](vortex.md)只用了全部 Maxwell 代价扣除后的相位振幅。本页将它与[短距物质流和热场](../gauge/soup.md#结论)放在同一个显式概率空间中。[下一页](combined.md)说明原 GG 的短距联合极限确实选中这种耦合。

## 从一个独立共同角开始

记 $\mathcal N$ 为[有向布朗回路](../gauge/loop.md)强度 $\Lambda$ 的 Poisson 随机测度。记 $Z_{d,x}(\gamma)=\exp(i\Phi_{d,x}(\gamma))$ 为[单位制为 $2\pi$ 的单荷相位](holonomy.md#结论)。它对反向取复共轭。独立取均匀角 $\alpha$，定任意参考点 $o$。在 $\eta\in(0,1)$ 处截断，
$$
  V_{d,\eta}^0(x)=\eta^{-\Delta_d}e^{id\alpha}
       \prod_{\eta^2<t<1} Z_{d,x}
       \prod_{t\ge1} (Z_{d,x}\overline{Z_{d,o}}) .
                                                                    \tag{1}
$$
第二积用于处理大回路，改变 $o$ 只移动共同角。两个积均为模一随机量，乘法先在反向对称的有限强度集上做，再按二阶均值取极限。确实两个相位减一的模平方在各自范围对 $\Lambda$ 可积，短时由 $C_d\int_{\eta^2}^1dt/t$，长时由[偶极估计 (5)](holonomy.md#两个连续函数的估计)。反向对称抹掉虚部，按 Poisson 指数公式，扩大截断的两个积之差的二阶矩由所添区域上的模平方积分控制。此证明也在有界根点窗内给可用的联合可测版本。


$\eta$ 减小时 (1) 是鞅，因为新增部分的单荷损失为 $C_d\int dt/t$，被幂次正好抵消。对任意 $\Delta_d<3/2$，它在光滑紧支测试上于任一有限 $L^p$ 收敛。事实上对中性表 $\boldsymbol d$ 有
$$
 E\prod_j V_{d_j,\eta}^0(x_j)=
   \exp\left\{-\int_{\eta^2}^{\infty}
       \left[J_{\boldsymbol d}(x/\sqrt t)-
          \mathbf1_{t\le1}\sum_j C_{d_j}\right]\frac{dt}{t}\right\},
                                                                    \tag{2}
$$
非中性为零。用[分开根点球的下界 (2)](vortex.md#穿过重合点)，对 $t\le1$ 且 $\sqrt t\le\delta_j$ 的第 $j$ 点保留单点项，$\delta_j$ 为其最近距离。所得上界为
$$
        C_{\boldsymbol d}\prod_j(1\wedge(\eta\vee\delta_j))^{-\Delta_{d_j}},
$$
由[有向图积分](vortex.md#穿过重合点)知所有测试后的固定阶偶矩一致有界。二阶鞅收敛再插值即可，局部分布版本亦可按带截断的 Fourier 二阶矩取得。因此极限有[角场 (1)](vortex.md#结论和尺度)的矩和唯一联合律，仍记作 $V_d^0$。

## 同一回路的连续读数

令
$$
        T_*(f)=\int O_f\,d(\mathcal N-\Lambda),
          \qquad K_*(b)=\int\Phi_b\,d(\mathcal N-\Lambda),
$$
$O_f$ 为占时，$\Phi_b$ 为有向 Stratonovich 线积分。取光滑紧支实测试，记 $\Phi_q=\sum_i\Phi_{d_i,x_i}$。


对中性表有
$$
 \boxed{\begin{aligned}
   &E\!\left[e^{iT_*(f)+iK_*(b)}\prod_j V^0_{d_j}(\varphi_j)\right]\\
   &=\int\prod_j[\varphi_j(x_j)d^3x_j]\,e^{-F_{\boldsymbol d}(x)}
       \exp\!\int\!
          \left[e^{iO_f}\cos(\Phi_q+\Phi_b)-\cos\Phi_q-iO_f\right]d\Lambda .
 \end{aligned}}                                                      \tag{3}
$$
非中性仍为零。在 (1) 处用补偿的 Poisson 公式及反向对称，得到该式，其中 $e^{-F}$ 换成 (2)，内积分在 $t<\eta^2$ 处取 $\Phi_q=0$。撤去该截断时，用[光滑联络的回路二次式](../gauge/loop.md#结论)和[占时二次式](../gauge/soup.md#连续积分)控制二次以上余项。交叉项在根点与桥积分的二阶范数中估计，单荷相位减一为 $C_d' t^{3/4}$，$O_f,\Phi_b$ 各至多 $C_{b,f}\min(t,\sqrt t)$，乘 $t^{-5/2}dt$ 后在两端均可积。这些界与荷位置无关。对固定阶求导，只有一次求导时需同样的交叉估计，更高阶用各个槽的高次绝对积分及 Hölder 即可。$b$ 还允许共同 Lipschitz 常数及指数尾的直接逼近，极限见[回路的格点比较](combined.md#无质量行列式的差)。


式 (3) 给[平滑弦相对读数](../gauge/monopole.md#结论)一个联合概率解释。此处以非局部角场乘积、按测试积分后读取该指数。固定荷表、固定点插入本身没有成为有限模长的随机变量。$b=0$ 的相对热源为有磁背景的 Wick 平方，单荷均值与多荷局部系数见同页 (2)–(3)。本页的概率插入总荷始终为零。
