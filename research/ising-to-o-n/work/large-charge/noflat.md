# 三维临界 XY 的轴向磁谱不能全列平坦

三维零场最近邻铁磁 XY，边权 $\exp[\beta\cos(\theta_x-\theta_y)]$，$z_x=e^{i\theta_x}$。固定 $\beta=\beta_\chi$，即全格自由态磁化率首次发散点。记
$$
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,
 \quad H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle,
 \quad g(l)=G(le_1),\quad k(l)=K(le_1).
$$
令 $Q_l=[-l,l]^3\cap\mathbb Z^3$，$X_l,Y_l$ 分别是 $G,K$ 在 $Q_l$ 中的和。对[可和高温侧任一固定子列的轴谱极限](exponent.md#轴向谱的单步降幅) $F$，写
$$
 S_j=2(1-\cos(2^{-j})) F(2^{-j})\asymp X_{2^j}/2^{2j}.
$$

**定理。** 采用以下列明的格点研究稿输入，有
$$
 \boxed{\qquad \liminf_{j\to\infty} S_{j+1}/S_j<1 .\qquad}            \tag{1}
$$
特别地存在固定 $\eta>0$ 和无穷多个 $j$，使 $S_{j+1}\le(1-\eta)S_j$。由于 $S_j$ 不增，这也给出 $X_R=o(R^2)$ 及 $G(x)=o(1/|x|)$，并且排除了[红外振幅定理](residuezero.md)留下的全列平坦分支。以下证明不依赖该定理。

核心是[可逆链的三阶矩引理](crossingmoment.md)。它只用四个分离时间层，得到按当前距离的荷二二点定标的预测矩。整个荷二和 $Y_R$ 不进入这一估计。这使得双副本界面上的一个六点响应同时具有趋零上界与正常数下界。

## 反设与所需输入

反设 $S_{j+1}/S_j\to1$。由[平坦磁谱 (4)](projectionlimit.md)及[界面预测的尺度选择](interfaceprediction.md#尺度与半空间)，$Y_R/\log R\to\infty$，$Y_R=R^{o(1)}$。后一条使用[荷二增长的非高斯判据](chargecriterion.md)和[平坦时的无质量自由场极限](exponent.md)。故 $w_i=2^{3i}k(2^i)$ 无界且 $w_i=2^{o(i)}$ 的上界成立。前者用 $K(v)\le k(|v|_\infty)$ 分壳，后者用 $K(v)\ge k(|v|_1)$。从任一发散纪录 $w_n$ 出发，在 $i\ge n$ 上最大化 $2^{-(i-n)/4}w_i$，可取到 $j$。于是沿所选列，
$$
 R=2^j\to\infty,\qquad w_j\to\infty,\qquad
 w_i\le 2^{|i-j|/4} w_j\quad(i\ge0).
$$
令 $x=Re_1,y=-x$，$a=X_R/|Q_R|,\ b^2=k(2R)$。有 $R^3 b^2\asymp w_j$，由 $k(R/2)\le C k(R)$ 与对数凸性得到。以下常数在所选列上一致。

取界面 $\Pi=\{v_1=0\}$ 上的等权磁窗
$$
 M=f\sum_{i\in\Pi\cap Q_R}z_i,\qquad \langle|M|^2\rangle=1,
 \qquad f>0.
$$
这个归一使用全空间自由态。以下只需两条磁矩输入。

* 由[平坦磁谱的三点消失 (2)](projectionlimit.md)，对每个固定 $0<c<D$，
$$
 \sup_{cR\le |u-x|_\infty,|v-x|_\infty\le DR} H_{uv}(x)=o(ab).         \tag{2}
$$
这是因为该文取 $n=2j$ 时的加权壳和与 $w_j$ 可比。允许 $u=v$，也可互换 $x,y$。
* 由[界面磁窗 (6)](interfaceprediction.md#界面磁窗)，
$$
 f\asymp(R^2\sqrt a)^{-1},\quad g(2R)\asymp a,\quad
 u_x=\langle z_x\bar M\rangle=u_y\asymp\sqrt a,\qquad
 \langle |M|^2 z_x\bar z_y\rangle=g(2R)+u_xu_y+o(a).                 \tag{3}
$$
这里使用的是固定两端与平面窗的四点式。所引证明先用坐标与对角位置比较将平面窗加厚，再由反射正性在镜面条件均方中把固定端换成小盒，从三维磁窗 Wick 极限得到 (3)。临界性用在高温侧可和逼近、临界二点尺度控制及磁场极限。一般有序相缺少这些前提。

## 下界

记 $J=\langle |M|^2 z_x^2\bar z_y^2\rangle$。由[六点交换 (5)](chargecriterion.md#六点交换给出的下界)，
$$
 b^2\langle |M|^2 z_x\bar z_y\rangle
 \le g(2R)J+
    \langle z_x^2\bar z_y\bar M\rangle\langle z_y^2\bar z_x\bar M\rangle .
$$
该式适用于任意非负权。具体地对 $|M|^2$ 展开的 $z_i\bar z_l$，在两份源 $2x-2y$ 与 $x-y+i-l$ 的差方向从 $x$ 抽路。接到 $y$ 或 $i$ 的输出给右侧两项，舍去接线限制即为上界。由 (2)，末项为 $o(ab^2)$，因为 $\sum f=O(a^{-1/2})$。代入 (3) 得
$$
 \boxed{\qquad J/b^2-1\ge c>0 .\qquad}                              \tag{4}
$$

## 同一个响应在奇偶链上趋零

按[自由侧壁的正转移](walshchain.md)，先固定横截面 $[-m,m]^2$ 取自由圆柱的无限长度极限，$m\ge R$。记单副本柱期望为 $\langle\cdot\rangle_m$，第二份独立副本加撇。仍用全空间归一的 $f$。取 $q_v=\cos(2\theta_v)$，记 $[D]$ 为在右侧插入 $D$ 的切面向量，即用除以首特征值的柱转移把该插入作用于首向量后推到零面，再作双角符号 Walsh 变换。$Z=[1]\ge0$，参考测度 $d\sigma$，$d\nu=Z^2d\sigma$。置
$$
 T=b^{-1}[q_x+q'_x],\quad U=b^{-1}[q'_x-q_x],\quad
 D=|M'|^2-|M|^2,\quad D_*=\Re((M')^2-M^2).
$$
用 $\mathcal M_D$ 表示界面乘 $D$ 在变换后的算子。定义
$$
 t=b^{-1}P^R(q_0+q'_0),\qquad
 H=\frac{\mathcal M_D U}{Z}\quad(Z>0),
$$
其余处将 $H$ 置零。$P$ 为该文的可逆转移，$q_0+q'_0$ 是振幅函数。故 $T=Zt$，特别在 $\{Z=0\}$ 上 $T$ 为零。由 Parseval 和独立性，
$$
 \begin{aligned}
 \int tH\,d\nu
 &=\langle T,\mathcal M_D U\rangle_{L^2(\sigma)}\\
 &=b^{-2}\mathbb E_m^{\otimes2}
       [(q_y+q'_y)(q'_x-q_x)(|M'|^2-|M|^2)]\\
 &=b^{-2}\big(\langle |M|^2 z_x^2\bar z_y^2\rangle_m
       -\langle |M|^2\rangle_m\langle z_x^2\bar z_y^2\rangle_m\big).
 \end{aligned}                                                       \tag{5}
$$
最后一步用整体旋转，$\langle q_yq_x |M|^2\rangle_m=\frac12\langle z_x^2\bar z_y^2 |M|^2\rangle_m$，各只含一枚 $q$ 的中性磁窗项为零。故先让 $m\to\infty$ 后，(5) 恰为 (4) 左端。极限顺序合法，因为对每个固定有限位置的物理 Fourier 矩，先加长自由柱再加宽与全空间自由极限相同，见[自由态单调性](../infrared/scale.md)。

需要两个界面权估计，
$$
 \limsup_{m\to\infty}\|H\|_2\le C,\qquad
 \limsup_{m\to\infty}\|H\|_1=o_R(1),                                \tag{6}
$$
范数取 $\nu$。第一式由 $\|\mathcal M_D U\|_{L^2(\sigma)}$ 上界。平方后用 Parseval 得双柱物理矩，除以 $b^2$ 前至多为 $C b^2$。详述如下。两个双荷各距磁窗及对方至少 $R$，由[逐腿权 (1)](hardycharge.md)和[分离层矩的逐点估计](aspect.md#逐点权的可和性)各付 $C b$。每根普通腿到其余普通腿的最近距离截在 $[1,R]$ 后为 $d$ 时，付 $C\sqrt a(R/d)^{9/16}$，用全列平坦给出的 $g(u)\le C a(R/(1+u))^{9/8}$。这个上界同样适用于分属不同副本的标签，把最近距离取得更小只增大所用的幂上界。四个平面位置平均时最近邻有向图逐叶求和，二环也只有 $9/8<2$ 的奇性，故平均后的四只幂因子乘积有界。权 $f$ 抵消每腿 $\sqrt a$。这证明第一式。

为证第二式，写 $M=X+iY$。在双角 $\theta=\alpha+\gamma,\theta'=\alpha-\gamma$ 中，$q'_x-q_x=2\sin(2\alpha_x)\sin(2\gamma_x)$ 有非负符号系数，故 $U\ge0$。同理
$$
 X'-X,\quad X'+X,\quad Y-Y',\quad Y+Y'
$$
的界面乘法在 Walsh 基中均逐项非负。$D$ 是前两者的积减后两者的积，$D_*$ 则把减换成加。因此
$$
 |\mathcal M_D U|\le\mathcal M_{D_*}U,\qquad
 \int |H|\,d\nu\le \langle Z,\mathcal M_{D_*}U\rangle
 = b^{-1}\langle z_x^2\bar M^2\rangle_m .
$$
先取柱宽极限，再用 (2) 和 $\sum f=O(a^{-1/2})$ 得 (6)。

最后取横向半径 $\lfloor\delta R\rfloor$ 的正方形均匀概率权 $p$，令 $t_\delta$ 是把 $t$ 中横向起点改为 $p$ 平均所得的预测。由[正转移 (3)–(4)](walshchain.md#壳上平滑的用处)，
$$
 \limsup_m\|t-t_\delta\|_2\le C\sqrt\delta,\qquad
 \|t_\delta\|_3\le C/\delta .
$$
于是对每个固定 $0<\delta<1/8$，
$$
 \left|\int tH\,d\nu\right|
 \le \|t-t_\delta\|_2\|H\|_2+
      \|t_\delta\|_3\|H\|_1^{1/3}\|H\|_2^{2/3}.
$$
依次令 $m\to\infty$、所选 $R\to\infty$、$\delta\downarrow0$，右侧上极限为零。与 (4)–(5) 矛盾，证毕。

## 与非高斯性的距离

(1) 排除的是所有二进尺度都渐近平坦。尚未得到谱降幅具有正下密度，也没有排除任意长的局部平坦区间。更重要的是，非平坦的二点谱仍可能对应广义高斯场。要用同一办法排除这种情形，还需替代 (2) 的三点消失或用其他格点约束反驳该混合三点保持正量级。本文不声称已经证明非高斯性、扭转上界或任意分量推广。
