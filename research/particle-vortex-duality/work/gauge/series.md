# 深 Higgs 长波响应到二十点的树项

**研究推导，待复核。** 固定 $\kappa,d$ 与[末层局部输入](expansion.md#附加的已有输入)。$Y=J/c_e$，$c_e=e/(2\pi)$，$e=\exp(-\ell)/\sqrt d$，$\mu=\sqrt{8\kappa}$。先在每个弱电荷的任一连续聚点上取长波极限，再对系数取 $e\to0$。这里沿用 [`L3T` 给出的 $e^{-20\ell}$ 局部精度](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGlow.lean#L269-L281)，没有假设全阶微扰展开收敛。

## 结论

对固定偶数 $m=2k$，$1\le k\le10$，存在实系数 $a_m(Y)$ 使
$$
\operatorname{cum}_m(Y(h(\cdot/L)))
=L^{3-m}\left[
 a_m(Y)\int_{\mathbb R^3}|\operatorname{curl} h|^m
 +O_{e,h}(L^{-2})\right]
\tag{1}
$$
对任意实 Schwartz 窗成立。$a_2(Y)=\chi/c_e^2$，$a_4(Y)$ 即[四阶系数](coefficient.md)的 $a_4/c_e^4$。则
$$
\boxed{\qquad
a_{2k}(Y)=
(2k-2)!\binom{3k-3}{k-1}
\left(\frac{e^2}{4\kappa}\right)^{k-1}
+o(e^{2k-2}) .
\qquad} \tag{2}
$$
例如 $a_6(Y)\sim45 e^4/(2\kappa^2)$。单位流的系数为 $a_m(J)=c_e^m a_m(Y)$。长度换算和整体场因子都不改变下式的比值，
$$
\boxed{\quad
\frac{a_{2k}a_2^{k-2}}{a_4^{k-1}}\longrightarrow
\frac{(2k-2)!\binom{3k-3}{k-1}}{6^{k-1}},\qquad 2\le k\le10 .
\quad}
$$
第一个非常数检验是 $a_6 a_2/a_4^2\to10$。这里 $a_m$ 是截断量的系数，若在对数特征函数中读数，须加入 $i^m/m!$。对[整段物理质量](../diagonal/segment.md#结论)的固定紧区间，按[参数重标](../diagonal/exchange.md#上界和子列) $e'=e/\sqrt\lambda$、$Y(h_L)=\lambda^{-3/2}Y'(h_{\lambda L})$，(2) 主项再乘 $\lambda^{4-6k}$，上述比值不变。

## 连续首项的形式

[四阶的连续 Fourier 定义 (2)–(3)](quartic.md#守恒与四动量)可逐字用于 $m$ 槽，固定末槽的单位分片，其余 $m-1$ 槽由共同隙的指数聚簇保证绝对收敛。各阶导数对实动量一致有界。动量和为零时，任取 $m-1$ 枚独立动量，每枚至少一次，因为任一槽移到零时由守恒消失。同时反演消去总次数 $m-1$ 和 $m+1$。故总次数 $m$ 的齐次多项式给 (1) 主项；尚需说明其形式。

把最后一槽的导数全部移走，其余 $m-1$ 个槽取 $h$。每个槽的梯度不变性消掉其零次数据和完全对称导数，只剩一次旋度 $B=\operatorname{curl}h$ 及一个槽的 $\partial_j B_k$。于是作用在末槽的向量为
$K_i=A_{ijk}(B)\partial_j B_k$，$A$ 为 $m-2$ 次齐次。末槽守恒给 $\operatorname{div}K=0$。按[局部形式的证明](quartic.md#总次数四时的局部形式)，消去 $\delta_{jk}$ 项后
$K_i=\epsilon_{ij\ell}C_{\ell k}(B)\partial_j B_k$，其中 $C_{\ell k}$ 关于 $B$ 是闭一形式。所用无迹矩阵的余子式张成性质与次数无关。此处原函数取
$G_\ell=C_{\ell k}(B)B_k/(m-1)$。故主项为 $\int B\cdot G(B)$，唯一性由振荡窗取 $\cos^m$ 的非零平均得到。[全旋转](../diagonal/rotation.md#结论)将其化为 $a_m\int|B|^m$。

在[倒格像公式 (4)](coefficient.md#倒格像不改首项)取 $m$ 个 $(1,2)$ 面，动量沿时间第 $2$ 轴交替为 $\pm u$。若有 $j\ge1$ 个非零倒格像，每个付 $O(u^2/n_i^2)$，其余 $m-j$ 个零像动量可取为独立变量，每个因守恒再付 $O(u)$。各导数对实动量一致有界，故所有非零倒格像对 $u^m$ 的系数无贡献。因此粗每点截断量的轴向 $u^m$ 系数为
$$
d^{3-5m/2}\,a_m(Y) .
\tag{3}
$$
所有角测试都取同一粗格，不需在任意不齐的格点上同时作展开。

## 固定高阶的末层误差

说明为何可把[二次阶的内盒递推](expansion.md#有限递推)延至所需阶数。取 $m\ge4$，$p=m-2\le18$，$E_0=e^{-\ell}$，$O_*$ 允许乘 $\ell$ 的固定多项式。

* 对 $j=1,\ldots,p$ 的形式顶点取
  $$
  W_j(x)=\frac1{(j+2)!}U_{j+2}(x^{j+2})+\frac1{j!}R_j(x^j).
  $$
  记号 $x^a$ 表示重复插入 $a$ 次。$U$ 为经典能量，$R$ 含径向对数，均如[二阶修正](self.md)。[全纯归零差](expansion.md#附加的已有输入)给任意固定次数的单项式系数在固定一槽后绝对和至多 $C_j E_0^j$，并有一致指数尾。对作用导数的余项为 $O_*(E_0^{p+1})$。设每个模板至多 $m$ 个面，系数有界，粗直径 $\le c_m\ell^2$，$c_m$ 充分小。聚集中心附近的内标签积分对任一原矩单项式都可沿用[盒内分部积分](expansion.md#内盒的分部积分)。
* 具体地，每个带 $W_j$ 的步使累计次数增加 $j$，单项式次数至多增 $j$；普通高斯收缩降二。故累计次数 $\le p$ 时至多 $p+(m+p)/2$ 步。从每个原指标只保留距它不超过 $r_I/(16(m+p+1))$ 的新指标，所需指标均保留在内盒深处，超过者的累积误差为 $O_*(e^{-c\ell^2})$。累计次数首次超过 $p$ 时用窗口上界，即付 $O_*(E_0^{p+1})$。比较到同阶形式积分的常数与环面体积无关。`L3T` 的内盒密度误差乘任何固定矩的窗口代价都仍小于所需精度。双向 Jensen 倾斜的原矩次数增至 $m$ 也只多付固定多项式。
* 对真实面角，用[逐步小角恒等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L32-L66)的同一事件，改以[高斯支配](source.md#极限和全阶界)直接估计尾。在高度 $i$ 的未缩放累计面平均是原曲率的线性表，系数平方和至多 $5^{N-i}$，由[一步线性平均](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L69-L148)迭代，或用一次平均的对偶在 $125$ 个偏移块上作平方和。乘细格电荷后的方差代理至多 $E_0^2 5^{-i}$。在该高度需要检查的面数至多 $12\cdot125^i$，见[角点下面的计数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L220-L245)。故全部失效概率至多
  $$
  C\sum_{i\ge0}125^i\exp[-c\,5^i/E_0^2]\le C'\exp[-c'/E_0^2].
  $$
  主值面读数再截在 $4\ell^4$ 以上，真曲率的相应尾亦超出任何固定小参数阶。故改回真曲率没有八次矩的阶数限制。
* 形式积分中全部顶点按共同平移不变。对 $U$ 直接用经典构形，或用[笛卡尔局部数据](cartesian.md#笛卡尔标签的局域界)在幺正规范上的限制。对 $R$，由[`Loc.trans`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L33-L42)及小数据解在粗平移下的唯一性。后一个性质也可从 `IsLan` 的唯一性看出：两份均值提升之差的曲率为零，Landau 条件如[常背景证明](background.md#两条背景曲线)消去梯度。`GKer.C` 是该二次型在均值零、树键零方向的逆，唯一，故细方程在整块平移下不变。径向对数项本身逐站相同。因此原矩的平移平均就等于单个模板的形式矩，误差 $O_*(E_0^{p+1})$。各固定原矩的公式可以直接组成截断量。

## 最大源次数的递推

引入形式参数 $s$，令 $K_s(j)$ 是以
$\exp(-x^\mathsf T Hx/2-\sum_{a=1}^p s^a W_a(x))$
为权的归一对数矩母函数，源为 $j$，在 $s^{p+1}$ 前截断。原点只作高斯形式运算。对指数源作分部积分，
$$
H\nabla_j K_s=j-\sum_{a=1}^p s^a
\left(
\frac{U_{a+2}(\,\cdot\,,\mathbb E_{j,s}x^{\otimes(a+1)})}{(a+1)!}
+\frac{R_a(\,\cdot\,,\mathbb E_{j,s}x^{\otimes(a-1)})}{(a-1)!}
\right).
$$
按矩与截断量的分拆式，$s^b$ 的 $K_s$ 系数关于 $j$ 次数至多 $b+2$。由归纳看，右边一个含 $k$ 枚 $x$ 的矩在 $s^{b-a}$ 中，若分成 $l'$ 块则次数至多 $b-a+2l'-k$。取到 $b+1$ 只能选 $U$ 项且每块一枚。因此最高源次数只由经典方程
$$
D U(x)=j
$$
的原点幂级数决定。特别地，$m$ 次截断量至 $s^{m-2}$ 为止，只留经典 Legendre 驻点值的负号导数。它是局部张量 $U_a$ 与 $C=H^{-1}$ 的树收缩。每次接入非线性顶点都带上述指数尾，且 $C$ 行和与指数尾一致，故固定一槽后的所有相对位置有指数绝对和界 $C_m E_0^{m-2}$。可直接按递推连接相邻指标的距离作卷积，有限次卷积减小固定指数即可。

真实场的相对位置和超过 $c_m\ell^2$ 时，固定阶隙聚簇给 $O_*(e^{-c'\ell^2})$，与使用末层展开的内部截断相容。故即使对相对位置乘 $m$ 次多项式，真实粗面截断核与树收缩的误差仍是 $O_*(E_0^{m-1})$。这里先在有限环面给所留位置的比较并补树尾，过到连续场后才补真实场的尾。

## 均匀键源

在 (3) 使用的轴向上，粗面符号为第 $1$ 键的 $-(e^{iu}-1)$，相反频率配对后为 $2-2\cos u$。因此树项的 $u^m$ 系数只需取键截断量的全零动量值。它等于末层每站的第 $1$ 键平均对均匀键源 $z$ 的 $m-1$ 次导数。与[零频二点的求和](shift.md#平面求和给粗能量导数)相同，亦可在实空间对 $m$ 个差分作分部求和，周期外端误差由指数尾消去。

在[常量矢量背景 (1)](background.md#两条背景曲线)中，取 $l=5^N,\ \epsilon=d/l$。每站的键标签 $a$ 和所需源 $z$ 为
$$
a=\frac{d}{E_0}t,\qquad
z=\frac{d^3}{E_0}Q(t)^2\,\frac{\sin(\epsilon t)}{\epsilon},\qquad
Q(t)^2=1-\frac{1-\cos(\epsilon t)}{2\kappa\epsilon^2}.
$$
确实均匀实键总和通过粗平均成为细格键总和乘常数，针残差为零，唯一需平衡的导数来自每细站 $\rho^2 Q(t)^2(1-\cos(\epsilon t))$，$\rho=\epsilon/(e\sqrt\epsilon)$。每粗站有 $l^3$ 个细站，对 $t$ 求导再除以 $da/dt$ 即得 $z$。这些等式在每个有限环面的原点附近成立，计算有限阶逆级数只需要一阶导非零。

送 $\epsilon\to0$，$z E_0/d^3=t-t^3/(4\kappa)$。对于 $y=t-t^3/(4\kappa)$，Lagrange 反演给
$$
[y^{2k-1}]t=
\frac{1}{2k-1}[x^{2k-2}](1-x^2/(4\kappa))^{-(2k-1)}
=\frac{1}{2k-1}\binom{3k-3}{k-1}(4\kappa)^{1-k}.
$$
于是 $d^{3-5m/2}a_m(Y)$ 的树项为
$$
\frac{d}{E_0}
\left(\frac{E_0}{d^3}\right)^{m-1}
(m-2)!\binom{3k-3}{k-1}(4\kappa)^{1-k}.
$$
用 $E_0=e\sqrt d$ 即得 (2)。$m=2$ 也可直接用[二阶公式](vector.md)。以上未将取长波之前的任意二十个分离点核识别为树图，亦未把计数上限延伸到任意阶。
