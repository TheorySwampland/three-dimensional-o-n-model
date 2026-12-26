# 联合局部律的气体估计与格点反射

**研究推导，待复核。** 沿用[闭整数位移](tilt.md)的共同反项与参数。给定细度 $N\ge1$，在充分大容许正方环面取最细的局部变量

$$
      \rho_x=|z_x|,\qquad
      V_{xy}=\overline z_x U_{xy}z_y,\qquad
      F_p=(db)_p+2\pi m_p .
$$

其中 $U_{xy}=\exp(i b_{xy})$，方向反转取逆。$F$ 是单位电荷联络的实面通量，$V_{yx}=\overline{V_{xy}}$。在幺正规范为 $V_{xy}=\rho_x\rho_y e^{i b_{xy}}$。在任一有限盒，所有站点模长严格正的事件有概率一，故这些变量还读出幺正规范的全部键相位和面整数。

## 结论

记 $d_n$ 为细格环面上的最大范数距离。取固定边长盒中的两个有界 Borel 读数 $A,B$，允许同时使用以上三种变量。以下常数可依赖细度、耦合、盒大小，取 $|A|,|B|\le1$ 后可对所有这类读数共用。

* [体积指数集中 (1)](tilt.md#结论与参数) 对实 $A$ 成立。
* 在原共同反项的容许环面上有
  $$
     |\operatorname{Cov}(A,\tau_x B)|
              \le C\,e^{-m d_n(0,x)/5^N}.                           \tag{1}
  $$
  其中 $m$ 就是[同一层族](../gauge/family.md#共同结论)的数。以 $m$ 兼记整数二形式时，一律由上下文区分。
* 在这些环面的每个联合热力学聚点，所列变量有坐标格面、坐标中键面及面对角格面的反射正性。取时间为任一坐标轴，格距 $\epsilon=\delta_0 5^{-N}$，令 $M_0=m/\delta_0$。在以闭正半格构造的反射空间，单步平移为正自伴收缩，除常向量外谱位于
  $$
                          [0,e^{-M_0\epsilon}].                     \tag{2}
  $$

GG 原来的有隙声明只对曲率字符。此处使用其证明中的真空气体和一般的两个标记估计。下面的读数替换与标记构造都是额外推导。

## 把标量与键放入被保留的区域

把[探针盒](tilt.md#迫使一个探针落在同一个被保留的区域)稍扩大，包含全部站点、所读键端点、所读面四角。作同样的整数轨道平均 $P_x$，同时固定 $z,U$。$V,\rho$ 都不随整数改变，故

$$
   Y_x=\frac{\mathbf1_{E_x}}{P_x\mathbf1_{E_x}}P_x A_x,\qquad
   |Y_x|\le p_*^{-s_A}\|A\|_\infty
$$

仍有[不交盒乘积恒等式 (3)](tilt.md#迫使一个探针落在同一个被保留的区域)，$s_A$ 为盒中第一步块数的上界。所有 $Y_x$ 都可测、规范不变，且在每个相关块的指定面上要求非主支。以下两点使[分量插入公式 (5)](tilt.md#在真空积分公式中插入)逐字适用。

* [第一步换元](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFirst.lean#L32-L40)允许一般最细场与闭整数的函数 $G$，只用可测、绝对可积、规范不变。[结构求和的证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperSumProof.lean#L356-L405)把权乘曲率函数作为 $G$。改乘这里的有界乘积仍有同样的三个条件。其后取最细场的轴规范及逐层以幺正规范求积，所用规范变化保持 $V,\rho$ 与实曲率。
* [保留集上的相等关系](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFactProof.lean#L198-L206)同时包括复标量和两端在该集内的圆周键变量。[族与分量的等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFactProof.lean#L461-L473)对所有被保留的站点与这种键成立。[末端标签的可读范围](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperHeldProof.lean#L716-L731)也对整个相等关系成立。因此在[原有保留面等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L354-L405)旁，可同时把 $V,\rho$ 读自分量场。与原证明一样，$Y_x\ne0$ 时全部读数都在同一个分量。

于是原真空和的相应分量可乘 $1+u_xY_x$，后续收敛、无根盘及着色论证不变。这里得到的集中常数只用到范数和盒大小。[双盖压强比较](cover.md#压强的形状比较)也适用于全部实有界 Borel 读数。因为早已删去所有接触盒边界的倾斜项，比较连续边界变量的格子时不会改变一个留下的读数。由此，原环面与双盖的局部均值误差 $O(\sqrt{(\log n)/n})$ 对固定范围的整个有界单位球一致。

## 以无标记分量承载两个读数

先假设 $d_n(0,x)$ 足够大，两个扩大的探针盒互离，各选一个盒内站点，其末端单位格像分别为 $z_0,z_1$，也互异。只用[给真空准备的同一份展开](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L210-L267)，其中原有预留标记的观测为常数一。对每个**无标记**分量 $c$，记 $T_c\subset\{0,1\}$ 为如下指标集。下标 $i$ 的全部指定面在 $c$ 的第一步违反集中。此时 $z_i\in W(c)$。分离族中不同的 $T_c$ 两两不交。

在[气体的抽象分量及指数数据](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L24-L114)内作下列变换。

1. 分量为 $(c,D)$，$c$ 取全部原无标记分量，$D\subset T_c$，新标记为 $D$，标记盒为 $\{z_i\}$。其余数据 $W,S,H,\Omega$ 由 $c$ 继承。两个副本分离当且仅当原分量分离。相同 $c$ 的不同副本显然不能分离，且有非空共同支撑。故所有分离与相交条件成立。
2. 只改分量因子为
   $$
                  \Phi'_{c,D}=\Phi_c\prod_{i\in D}Y_i .
   $$
   其中用的是本分量的真实读数。二次型、常数、窗口、单分量指数和剩余项均原样保留。多分量连接项把所读的副本投影回原分量，并取对应的积分变量。若所读集合上投影不单射，定义该项为零。在分离族上投影总是单射，故连接条件、所读标签及积分完全保持。对一般输入集合，原连接项只读该集合所列分量的变量，故投影构造也满足全部可读性和可测性要求。
3. 对任意 $I\subset\{0,1\}$，新标记并集恰为 $I$ 的结构和，除以新真空和，等于 $\mathbb E\prod_{i\in I} A_i$，其中 $A_0=A,A_1=\tau_x B$。事实上在原真空展开中插入 $\prod_{i\in I}Y_i$ 后，若某个下标无相应分量，则项为零。否则有唯一分配 $D=I\cap T_c$，给同一个分量积分。再用整数轨道平均即可。新真空和与原真空和完全相同。

核实[收敛和价格条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L184-L246)。取标记价格 $c_i=p_*^{-s_i}\max(1,\|A_i\|_\infty)$。给定原分量的各副本使用原来的分量价格和长度。单分量可积上界至多多出 $\prod_{i\in D}c_i$，联合积分的上界也只多出相应乘积。原来为零的分量因子仍为零，故连接项估计原样适用。固定单位格的分量价格总和至多乘四。因[一次选参数](tilt.md#一次缩小气体的参数)已取 $4\tau\le\tau_1$，新数据满足 $\tau_1$ 所需的全部条件。

现在用[原聚簇证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRtwo.lean#L543-L602)中从这些条件到两个标记比值的步骤。具体地，以同一个 $\tau_1,m$ 的构造，先用 $\mathrm{goodOfBounds}$ 给重标的气体条件，依次用 $\mathrm{theoremB}$ 和 $\mathrm{ZB\_rescale}$ 将三个期望化成共同分母的气体比值，最后用 $\mathrm{cluster\_expansion}$ 控制双标记比值减两个单标记比值之积。标记盒大小均一，得

$$
     |\operatorname{Cov}(A,\tau_xB)|\le
        (C_0 e^\alpha)^2 c_0c_1\, e^{-m d_M(z_0,z_1)} .
$$

$C_0,\alpha$ 是该气体定理的常数。末端距离至少为 $d_n(0,x)/5^N$ 减一个只依赖盒大小和细度的常数。未分离情形用平凡有界性，得到 (1)。这一步没有对任意标量读数直接调用曲率专用的最终声明。

## 中键反射

坐标格面直接按面上全部变量条件分解为模平方。面对角格面用[两镜面双盖](cover.md#辅助环面)，新键上没有跳跃项，面上的原模长与切向键留在条件数据内。所读原面、键、站点可在任一闭半区，只要不读被切穿的胞。为得到单步正性，再在偶正方环面取两张相对的坐标中键面，例如 $x_2=1/2,(n+1)/2$。

把每条被切的正向时间键分为两条半键。角 $b_1,b_2$ 分别用 Haar 测度，中点增加模长 $r$，测度 $r\,dr$。令 $b_1+b_2=b+2\pi k$，$b$ 取主支，未切的键取 $k=0$。固定 $b$ 时 $b_1$ 为 Haar。用两个半键因子替代原跳跃，

$$
 \int_0^\infty\!\! r\,dr\int_{-\pi}^{\pi}
 e^{-|\rho_x-e^{i b_1}r|^2-|r-e^{i(b-b_1)}\rho_y|^2}
                      \frac{db_1}{2\pi}
       =\frac14 e^{-|\rho_x-e^{ib}\rho_y|^2/2} .
$$

此式由二维高斯卷积得到。中点没有额外位能。

每个被切的方形增加一条镜面内的横键，以 Haar 角积分。方形分成两个矩形，整数取 $m_1+m_2=m_p-(dk)_p$。这样两个通量和为 $F_p$。各新横键恰属于一个原方形的切分，对它积分并求和该方形的整数拆分，得到[双盖的同一个一维卷积](cover.md#辅助环面)，仅多常数。每个被切的立方体有一张镜面内横截面，在此面用无能量的整数计数测度。两半胞的一个闭性方程唯一确定它，另一个等价于 $d(m-dk)=dm=0$。新横键在这些无能量横截面上的出现不妨碍各个卷积。全部替换后，镜面上数据逐点不动，两边独立积分给模平方。由此证明中键反射正性。

## 反射空间的谱

有限格点的有界连续读数先按局部弱收敛取极限，镜面对称和正性均传递。面对角用前述双盖均值比较。对 $L^2$ 读数通过有限维逼近延拓。坐标格面反射空间的平移对称，正一步的二次型由中键反射非负。沿面对角法向 $v=e_i\pm e_j$ 作平移 $v$，正一步的二次型使用格面 $v\cdot x=1$，由整数平移也给正性。任一方向的收缩性由反射 Cauchy–Schwarz 反复倍距及普通 $L^2$ 上界得到。

对任意固定的中心化有界连续局部 $A$，支撑取在闭正时间一侧。(1) 传给层极限后给
$$
             ([A],P^{2r}[A])\le C_{N,A}\exp(-2mr/5^N).
$$
其中 $P$ 表示坐标正一步。由于 $P$ 正自伴，这些向量的谱都落在 (2) 内。有限局部读数稠密且 $P$ 有界，故整个中心化反射空间都有 (2)。这里不要求 (1) 的前因子在去格距时有界。
