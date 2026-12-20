# 偶周期磁化率与体磁化起点

## 问题

三维最近邻单位球面铁磁，固定有限整数 $N\ge3$。写 $G_\beta(x)$ 为零场偶周期立方体极限的点积二点，$\chi(\beta)=\sum_xG_\beta(x)$，$m_*(\beta)$ 为平移不变 Gibbs 态中最大的磁化长度。问题是
$$
 \beta_*=\inf\{\beta>0:\chi(\beta)=\infty\}
 \ \stackrel{?}{=}\,
 \beta_{\rm ord}=\inf\{\beta>0:m_*(\beta)>0\}.
$$
按[切面收缩](../continuity/cut.md)与[磁化率判据](../phase-diagram/susceptibility.md)，这里 $\chi=\infty$ 等价于偶周期磁化率无统一上界。[球面分类](../continuity/sphere.md)及[两个端点](../continuity/boundary.md)给出 $\beta_*\le\beta_{\rm ord}$，两个端点都无自发磁化且二点不可和。**反向不等式尚未证明。** 不能在假设两端点不同后，默认中间所有温度的二点都不可和。

以下各页为研究推导，尚待复核。齐次场 $h$ 直接乘第一坐标和进入指数，$P_\beta(h)$ 为体增压，$M_\beta(h)=\partial_h P_\beta(h)$。双极限一般先取偶周期体积极限，再撤场或撤去附加作用，各页另有明确量词。

## 可直接检验的三种形式

* **零场实耦合。** [三层反射接缝](reflection.md)在三个独立同温层之间加各向同性竖边 $t(s^1\cdot s^3+s^1\cdot s^2+s^2\cdot R s^3)$，上标标层，$R$ 分别取恒等和固定单轴反射。若 $m_*=0$，两种压强之差除以 $t^3$ 在 $t\downarrow0$ 时趋于
  $$
          2\sum_{x,y} K(x)K(y)K(x-y),\qquad K=G_\beta/N .
  $$
  此值无穷当且仅当 $\chi=\infty$。下界先固定振幅，在 Ising 符号图上删去跨块边，再按有限块读三角系数。可和时用切面系数首次达到 $1/2$ 之前的一致指数尾，保留四阶余项。[两组竖边只接第一坐标](seam.md)也给同一极限，另有两层在弱同轴场下的统一估计。若要排除阈值间隙，只需在每个 $\beta<\beta_{\rm ord}$ 控制某列小 $t$ 的三次上界。
* **独立格点场。** [两档方差](variance.md)令 $B_u(h)$ 为各格点各坐标独立的方差 $u$ 高斯场下再加齐次场的平均增压。任一无磁化点都有
  $$
             2[B_{h^2}(h)-B_{2h^2}(h)]\sim h^2M_\beta(h)^2 .
  $$
  所以左侧除以 $h^4$ 趋于 $(\chi/N)^2$。有限磁化率下两种齐次场的局部噪声响应有同一个一阶高斯项；不可和时磁化主项超过这两档噪声造成的三次压强误差。
* **同一温度的两种弱场。** [格点和梯度记录](pair.md)用 $\beta-t$ 的一份零场自旋生成 $Z=u s+\sqrt u\,\xi$ 和 $Y=t\nabla s+\sqrt t\,\eta$，噪声独立。以 $\beta$ 分别测量背景 $Z$ 和 $Z+\nabla^*Y$ 中对齐次场 $h$ 的平均磁化响应。取 $u=h,t=h^{1/6}$，在 $\beta<\beta_{\rm ord}$ 且 $\chi=\infty$ 时，前者与 $M_\beta(h)$ 等价，后者是 $o(M_\beta(h))$。磁化率有限时后者至少为 $c_\beta M_\beta(h)$。两种记录共享生成自旋，叠加的梯度场不独立于格点记录。

## 空间尺度和温度响应

* [短弦计数](chord.md)证明不可和时 $r^2G_\beta(r e_1)\to\infty$ 和 $X_r/r\to\infty$，$X_r=\sum_{|x|_\infty\le r}G_\beta(x)$。还给出弱尺度的计数上界。[盒涨落](field.md)由此推出 $P_\beta(h)/h^{3/2}, M_\beta(h)/\sqrt h\to\infty$ 及倒数的对数积分界。可和时 $P_\beta(h)\le\chi h^2/(2N)$。
* [跨带总变差](strip.md)、[有限格倍增](doubling.md)及[任意铁磁外图的内区](interior.md)给出有限尺度检验，包括固定不可和温度的 $\chi_L\gtrsim L/\log L$。
* [长键](response.md)在假定阈值不同后选取正温度响应的最大点。在 $r\asymp P^{-1/3}$，长键点积增量与 $r$ 倍近邻增量的比必发散。只需在这些点控制一个小于一次对数的损失。[相邻标架](frame.md)、[开链长度](chain.md)、[副本接触](contact.md)与[六边星](star.md)给出相应的输运、删链和局部响应限制。还缺少防止闭路径补偿或局部响应抵消的估计。
* [两窗分解](factor.md)和[三窗估计](triangle.md)适用于余维二的实场、易面耦合与适当的对数凹单点权。[两图的均值](metric.md)及[横向核平方根](transport.md)只用端点图上的核比较场和边。[平方倒数](inverse.md)给出 $\chi^{-2}$ 和 $(h/M)^2$ 的温度 Lipschitz 界，$N=3,4$ 可用[更强的一次倒数](../phase-diagram/reciprocal.md)。

## 梯度记录与副本

* 给定真实记录 $Y=t\nabla s+\sqrt t\,\xi$，以原图逆温度 $\alpha+t$ 和场 $\nabla^*Y$ 取后验。[单星恢复式](recovery.md)是最近邻差的五次多项式。[截断与相对熵](entropy.md)将局部估计传给场的指数矩。[整函数](entire.md)和[有界局部读数](observable.md)允许一般固定窗。对线性自旋，[参考边](edge.md)和[三次方代价](exponential.md)将后验副本差的次高斯方差常数降至 $C(1+t^{-3})$，只要求先验有统一的单点条件下界。
* [三次梯度读数](gradient.md)、[布朗记录路径](filter.md)和[随机测试方向](direction.md)表明不可和时存在弱实场下的异常梯度响应。固定方向的上界不等于对可随记录选择的方向的上界。
* [固定温度与记录长度](radius.md)把上述观测限制在确定球面。取后验温度 $b>\alpha$ 和合适的半径后，球面积分的压强仍然读出 $m_*(\alpha)$ 和 $\chi(\alpha)$。[切向信息](tangent.md)将长度限制分到任意缓慢增大的块上。若两阈值分开，几乎每个中间 $b$ 的零场方向律必须出现大于 $h^{-1/2}$ 量级的熵与切向 Fisher 信息之比。
* [梯度耦合的双副本](replica.md)、[反向场增压](contrast.md)与[固定边缘的输运](balance.md)用正核约束两层差。[九阶差分和复零点](zero.md)给出关于两层梯度耦合变量的必要奇性。其零点结论允许出现在零场或反向实场的两个配分函数之一。

## 独立格边噪声

这里改用与自旋无关的高斯格边向量 $\eta$，场为 $\sigma\nabla^*\eta$。应区分该环境律与真实记录律。

* [空间旋转](quenched.md)、[固定噪声的磁化上界](pin.md)及[单点协变](equivariant.md)说明独立梯度噪声能消去三维平均自发磁化。[同时撤场](weak.md)给出 $h=o(\sigma^{12})$ 与 $\sigma^4=o(h)$ 时的两种极限。
* [两种环境的相对熵](channel.md)及[纯态选择](selection.md)计算四阶熵系数。在 $\sigma\downarrow0,\ L\sigma^2\to\infty$ 的窗口中，自旋边缘熵密度为 $o(\sigma^4)$，随机条件热律的局部极限几乎必为单一纯态。另见[噪声涨落](../continuity/noise-wave.md)。

这些结果尚未给出严格低于 $\beta_{\rm ord}$ 时的响应稳定性。三层接缝的上界和同温度两种弱场的下比较都能直接针对这个缺口。
