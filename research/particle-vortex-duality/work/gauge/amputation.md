# 由模长条件方差识别连续四阶主项

**研究推导，待复核。** 保持[质量稳定窗口](../diagonal/stability.md#结论)中的原反项族，写裸质量平方的增量为 $\sigma e^2\epsilon^2$，$\sigma$ 在固定内闭区间。按[联合响应](../diagonal/response.md#结论)取同一条连续列，场为 $Y=J/c_e$ 与标量密度
$$
T_N(\varphi)=e\epsilon^2\sum_x\varphi(\epsilon x)
\left(\rho_x^2-\langle\rho_0^2\rangle_{N,0}\right).
$$
$T$ 表示它的连续极限，$T^\circ$ 用当前 $\sigma$ 中心化。取 $\mu=\sqrt{8\kappa}$，$G_\mu=(\mu^2-\Delta)^{-1}$，$B_h=(1-\Delta)^{-1}\operatorname{curl} h$。先取热力学极限和连续聚点，后令 $\ell\to\infty$，即电荷 $e\to0$。以下只在此窗口使用质量导数，不需先有固定非零物理质量增量的整段构造。

## 定理

对实 Schwartz 窗 $h,g$、$\varphi\in L^2$，有
$$
\boxed{\quad
-\frac1e\,\operatorname{Cov}(Y(h)Y(g),T^\circ(\varphi))
\ \longrightarrow\,
4\langle B_h\cdot B_g,G_\mu\varphi\rangle .
\quad}\tag{1}
$$
并且[连续窗上界](envelope.md#按网格原点平均)总是取等，
$$
\boxed{\quad
\frac1{e^2}\,\kappa_4(Y(h))
\ \longrightarrow\,
\mathcal T(h)=12\langle |B_h|^2,G_\mu |B_h|^2\rangle .
\quad}\tag{2}
$$
因此[任意有限组 Schwartz 源的整函数展开](generator.md#定理)中，真实四阶项均可换成 $e^2\mathcal T$ 的复极化，误差仍为 $o(e^2)$。收敛对稳定内闭区间与允许聚点一致。对 (1)–(2) 用到的上游输入中，质量反项的常量位移只需[两个参数间的响应差](#只用参数差确定常数)，不需计算单独的反项有限部。

## 模长固定后的正性

先在细环面上给定所有站点的模长 $\rho$，$Y$ 表示任意实线性曲率读数。其条件律仍在反号下不变，且[双副本和差核](duplicate.md#和差核)的真空块仍半正定。确实两组半径相同，角的键相互作用只剩
$2\rho_x\rho_y\cos B_b\cos C_b$，幂级数系数非负。闭整数面表按同奇偶分组的步骤完全不变。因此对
$$
V_\rho(h,g)=\mathbb E[Y(h)Y(g)\mid\rho]
$$
有
$$
\kappa_4(Y(h))=\mathbb E\kappa_4(Y(h)\mid\rho)+3\operatorname{Var}V_\rho(h,h)
\ge3\operatorname{Var}V_\rho(h,h).
\tag{3}
$$
因子三来自条件均值为零及条件二次矩平方，不能只在无条件正核中用一次 Cauchy–Schwarz 替代它。

对任何只读模长的实随机量 $F$，
$$
|\operatorname{Cov}(Y(h)^2,F)|
\le \sqrt{\kappa_4(Y(h))/3}\,\|F^\circ\|_2 .
\tag{4}
$$
两次热力学与格距极限后，(4) 对 $F=T(\varphi)$、其有界连续函数及差仍成立，使用[联合矩与二阶逼近](../diagonal/response.md#连续场和响应)。这里只传不等式，不把给定每个细模长的条件概率直接放到连续极限。对混合 $h,g$，将 $h\pm g$ 极化并自由伸缩两槽，得
$$
|\operatorname{Cov}(Y(h)Y(g),F)|
\le C\kappa_4(Y(h))^{1/4}\kappa_4(Y(g))^{1/4}\|F^\circ\|_2 .
\tag{5}
$$

## 同时截去自由传播子

记 (1) 左侧为 $K_{e,\sigma}(h,g;\varphi)$。由 (5)、[全动量四阶界](harmonic.md#结论)及[标量方差](../diagonal/response.md#结论)，它对 $h,g$ 的固定 Schwartz 半范数和 $\varphi$ 的 $L^2$ 范数有一致界。任意 $\ell$ 趋于无穷的列及所选 $\sigma$ 序列可再取子列，使其收敛到一个三线性分布 $K$。由[连续四阶上界](envelope.md)和[标量自由极限](../diagonal/radial.md#结论)有
$$
|K(h,g;\varphi)|
\le C\,
\langle |B_h|^2,G_\mu |B_h|^2\rangle^{1/4}
\langle |B_g|^2,G_\mu |B_g|^2\rangle^{1/4}
\langle\varphi,G_\mu\varphi\rangle^{1/2}.
\tag{6}
$$
只需证明在三槽分别取 $(1-\Delta)v,(1-\Delta)w,(\mu^2-\Delta)u$ 时，
$$
\mathcal A(v,w,u)=K((1-\Delta)v,(1-\Delta)w;(\mu^2-\Delta)u)
$$
为常数乘 $\int\operatorname{curl}v\cdot\operatorname{curl}w\,u$。下面先取紧支光滑测试。

**一枚矢量在外。** 若 $h=(1-\Delta)v$ 严格在某坐标镜面一侧，则
$$
\|[Y(h)]\|_{\rm OS}=O_v(e).
$$
事实上[协方差与自由型的比较](vector.md#命题)给二阶型误差 $O(e^2)$。质量一的 Proca 乘子乘 $(1+|p|^2)$ 后是多项式，故在互离的两个镜像窗上为零。若另一枚 $g=(1-\Delta)w$ 及标量槽在对侧，对固定有限 $A>0$ 取 $F_A(x)=A\sin(x/A)$。有
$$
\left\|[Y(g)F_A(T(\varphi))]\right\|_{\rm OS}=o(1).
$$
这是由[标量与磁通的联合弱极限](../diagonal/radial.md#结论)，镜像二点在极限中分解为两个独立场的期望，其中自由矢量的因子为零。有限 $A$ 时只需 $Y$ 的一致矩界。反射 Cauchy–Schwarz 使这个三槽矩除以 $e$ 后仍趋零。中心化所减的普通矢量二点除以 $e$ 也趋零，因为两支撑互离。最后 $T(\varphi)$ 的平方由弱收敛及二阶矩收敛一致可积，可用 (5) 在除以 $e$ 后撤掉 $F_A$。另一矢量槽同理。因此 $\mathcal A$ 只能支在两矢量的位置相同处。确实若两位置不同，取一条它们坐标不同的轴，则至少一个矢量位置可与另两点严格隔开。

**标量在外。** 当 $h,g$ 同在一侧，中心化的 $[Y(h)Y(g)]$ 的反射范数为 $O_{h,g}(e)$。平方范数中的两份跨镜配对各自有两个 $O(e^2)$ 的二点，四阶截断量由[连续四阶界](harmonic.md)为 $O(e^2)$。对侧的 $T^\circ((\mu^2-\Delta)u)$ 的反射范数趋于零，因为自由极限的核被乘 $(\mu^2+|p|^2)$ 后只剩局部项。故此时 $\mathcal A=0$。已知两矢量同点，再应用此步，所得核只支在三点全对角。

## 局部形式

由平移不变性，三槽全对角上的分布只含常系数相对导数。可先分部积分使导数全在 $v,w$ 上。总次数恰为二，理由如下。取三窗的共同伸缩 $f\mapsto f(\cdot/\lambda)$。在 (6) 中，$B_h=\operatorname{curl}v$。用三维 Sobolev 对偶
$\langle a,G_\mu a\rangle^{1/2}\le C\|a\|_{6/5}$
时，一枚矢量付 $\|\operatorname{curl}v\|_{12/5}$，按 $\lambda^{1/4}$ 伸缩；用 $\mu^{-1}\|a\|_2$ 时付 $\|\operatorname{curl}v\|_4$，按 $\lambda^{-1/4}$ 伸缩。标量付 $\|(\mu^2-\Delta)^{1/2}u\|_2$，是 $O(\lambda^{1/2}+\lambda^{3/2})$。对 $\lambda\le1$ 用第一种矢量界，对 $\lambda\ge1$ 用第二种，合计始终为 $O(\lambda)$。每个总次数 $k$ 的局部项按 $\lambda^{3-k}$ 伸缩，所以只留下 $k=2$。

两矢量的守恒分别消去梯度。在标量槽无导数的表达中，可逐点任取 $v,w$ 的有限阶数据。因此每个矢量至少一阶，且只读反对称一阶导数。立方群不变性使两个旋度间的矩阵为标量。由此
$$
K(h,g;\varphi)=c\langle B_h\cdot B_g,G_\mu\varphi\rangle .
\tag{7}
$$
先由稠密性把三截肢公式扩到 Schwartz，再对每槽作用相应有质量的逆算子，它们保持 Schwartz。末槽按 $L^2$ 界延拓。尚需确定未知常数 $c$。

## 固定质量区间内的稳定性

以下只用 $h,g$ 为紧支截肢窗。把 $\sigma$ 限在任一固定内闭区间，含欲比较的两个内点。用在 $\sigma=0$ 处取中心的 $T(\varphi)$，以免微分测试本身。当前协方差不受中心选取影响。

先固定紧支实光滑 $\varphi$，在 $K_{e,\sigma}$ 中把标量读数换成 $F_A(T(\varphi))$，$F_A$ 如上。由[质量导数公式](../diagonal/response.md#结论)，所得函数对 $\sigma$ 的导数为
$$
\tfrac12\sum_z \operatorname{cum}\big(
Y(h)Y(g), F_A(T(\varphi)),T(\mathbf1_{Q_z})\big),\qquad Q_z=d(z+[0,1)^3).
\tag{8}
$$
这里 $Y(h)Y(g)$ 当作一个槽。说明有界函数版本。在有限环面上直接对密度求导。固定层时用[固定层支撑的聚簇](../diagonal/response.md#有限差到每点导数)控制求和，$F_A$ 只需有界。取到层律后，远盒的被积函数由联合隙估计按盒距指数衰减，两侧普通二阶范数只需 $Y$ 的固定阶矩、$A$ 和单标量方差。取给定参数两点间的积分形式即可逐次带过两个极限，因而 (8) 至少按积分意义成立。符号与因子来自物理质量平方增量 $\sigma e^2$，每次微分插入 $-e T/2$。

对固定 $A$，每个固定盒的 (8) 在弱耦合下趋于零。由标量与磁通的独立极限，$Y(h)Y(g)$ 与其余两槽独立，取混合矩只需一枚未截标量，Cauchy–Schwarz 加 $Y$ 的统一高阶矩足够。盒指标按 $L^2$ 逼近。远盒的界对 $\ell,\sigma$ 一致，故和趋于零。上述收敛对任意允许的变化参数序列成立。最后再由 (5) 与标量平方的一致可积性撤掉 $F_A$，得
$$
\sup_{\sigma_1,\sigma_2}
|K_{e,\sigma_1}(h,g;\varphi)-K_{e,\sigma_2}(h,g;\varphi)|\longrightarrow0 .
\tag{9}
$$
此处同一 $\ell$ 取[同一列质量响应](../diagonal/response.md#连续场和响应)，若先指定其中一点的磁通聚点，可在原列再取子列延至所需区间。无需认为任意两条不同起始列在固定 $e$ 时相同。

把标量窗换成全空间常量一时，约定 $K_{e,\sigma}(h,g;1)$ 是各盒读数之和。这一和在除以 $e$ **之后**仍有一致指数尾：把两截肢矢量作为中心化的一组，其反射范数 $O(e)$ 已在上面证明，单标量盒范数有统一界。以固定镜面和远盒间的联合隙传播，给所需的额外指数因子。近盒用 (5) 及二阶逼近。故 (9) 也适用于常量一，并可对 (7) 逐盒求和。

## 只用参数差确定常数

对两个固定不同的内点 $\sigma_1,\sigma_2$，有
$$
\frac{Q_{e,\sigma_2}(h,g)-Q_{e,\sigma_1}(h,g)}{e^2}
\longrightarrow
\frac{\sigma_2-\sigma_1}{4\kappa}\int B_h\cdot B_g .
\tag{10}
$$
可用[全动量公式](stieltjes.md#定理)及[二次响应的位移](shift.md#结论)。这里记录只用差的短证。停在任意固定 $i$ 的粗层，$b=d5^{-i}$。在[平面求和 (3)](shift.md#平面求和给粗能量导数)中相减，经典项、径向对数与高斯项都相消。对剩下的每细站相互作用 $P_k$，其中 $k=N-i$，用[标量常量的抽取式 (5)](shift.md#只用最后固定步数的压力余项)及[稳定性 (2)](../diagonal/stability.md#变量和局部界)，得
$$
[c_0^2]\Delta P_k(F_{c_0})=(\sigma_2-\sigma_1)\epsilon/2+o(\epsilon).
$$
用[背景比较 (2)](background.md#在固定高度的比较)中仅关于 $P_k$ 的部分，得到
$(a_{e,\sigma_2}-a_{e,\sigma_1})/e^2
=(\sigma_2-\sigma_1)/(4\kappa)+O(b)+o_b(1)$。
先令 $\ell\to\infty$ 再令 $i\to\infty$。其余动量的形状由全动量公式相减，给 (10)。这一路不需[有限部积分](trace.md)的数值与收敛性。

另一方面，质量响应将 (10) 左端写成
$\tfrac12\int_{\sigma_1}^{\sigma_2}K_{e,\sigma}(h,g;1)\,d\sigma$。用 (9) 和 (7)，这一量沿所取子列趋于
$$
\frac{(\sigma_2-\sigma_1)c}{2\mu^2}\int B_h\cdot B_g .
$$
取一枚旋度不为零的截肢窗代入两槽，得到 $c=4$。这确定每个可能的极限，证明 (1)。

## 三倍方差下界的饱和

在 (4) 取 $\varphi=|B_h|^2$，使用 (1) 和
$\operatorname{Var}T^\circ(\varphi)\to4\langle\varphi,G_\mu\varphi\rangle$，若 $B_h$ 非零，有
$$
\liminf_{\ell\to\infty}\frac{\kappa_4(Y(h))}{e^2}
\ge 3\,\frac{16\langle \varphi,G_\mu\varphi\rangle^2}
              {4\langle \varphi,G_\mu\varphi\rangle}
=\mathcal T(h).
$$
$B_h=0$ 时由守恒读数恒零。合并[连续窗上界](envelope.md)即得 (2)。这个证明经由条件二次矩识别实四次项，因而包括任意源接触构形。
