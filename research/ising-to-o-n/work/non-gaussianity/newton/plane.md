# 触面质量至少收回对侧半空间的线性预测

**研究推导，待复核。** 延续[一对镜像磁窗](../onset/gap.md)，仅在对侧开半空间放体积势。这样薄起窗只需普通磁幂小于二，二荷幂可以大于二。还可在单层投影外保留一份额外的非负项，它在多质量极限上严格为正。

## 范围与结论

三维最近邻零场铁磁单位球面，固定整数 $N\ge3$，先取[偶周期磁化率端点](../../continuity/endpoint.md)的周期热力学极限。假设 W，即按自身方差归一的所有子列极限的磁四点均满足 Wick 式。选[普通磁纪录](magnetic.md) $R\to\infty$，指数 $1<\ell<2$，
$$
              X_l/X_R\lesssim(l/R)^\ell\qquad(1\le l\le R).
$$
$R$ 取二进数。于是对某个 $3/2<\rho<3$ 有二荷纪录。沿[磁链](../tensor/apply.md)共同子列，记用 $g_R=G_{\rm lat}(0,R e_1)$ 定标的磁核极限为 $G$，磁链系数为 $\alpha>0$。$G_{\rm lat}$ 用 $z=s^1+\mathrm i s^2$ 的平衡二点。$b_R^2$ 为同距二荷二点。

固定非负非零光滑紧支切向窗，取高度 $-1/4$ 上的相应概率 $f$，在格上用高度 $-R/4$ 上的概率 $f_R$。以 $\theta$ 表关于 $\Sigma=\{x_1=0\}$ 的反射，$U=\{x_1>0\}$。在原磁单位记 $H_R$ 为 $f_R\to f_R$ 的[普通桥](../traceaxis/active.md#普通链的绝对时间)触及真格面 $\Sigma$ 的未归一质量，先用有限方片取热力学下极限再放大方片。定义
$$
 \begin{gathered}
     \mathcal F=G(f,f),\quad \mathcal B=G(f,\theta f),\\
     \mathcal L=\sup_{a\in C_c^\infty(\Sigma)}
                          [2G(f,a)-G(a,a)],\qquad
     \mathcal L_+=\sup_{a\in C_c^\infty(U)}
                          [2G(f,a)-G(a,a)] .
 \end{gathered}
$$
两个上确界均允许带号实窗。则
$$
 \boxed{\qquad
      \mathcal B\ \ge\ \limsup_R H_R/g_R
           \ \ge\ \liminf_R H_R/g_R
           \ \ge\ \mathcal L_+
           \ \ge\ \mathcal L+
               \frac{(\mathcal B-\mathcal L)^2}
                    {\mathcal F-\mathcal L} .
      \qquad}                                                       \tag{1}
$$
分母严格为正。若磁质量谱有至少两种质量，则 $\mathcal B>\mathcal L$。特别对于[双向回归](tangent.md#第一种选择两端双向回归)的 $\beta<2$ 分支有严格增益。

## 分开普通端和时间位置

设 $v\ge0$ 是支在 $U$ 内的光滑紧支函数。先说明
$$
      \frac1{g_R}\int\exp\left(-\sum_i
                \frac{v(i/R)T_i}{R^3 b_R}\right)d\mu_{f_R f_R}
       \ \longrightarrow\
        G(f,f)-\left\langle \sqrt{\alpha v}\,Gf,
           (I+\sqrt{\alpha v}\,G\sqrt{\alpha v})^{-1}
                                      \sqrt{\alpha v}\,Gf\right\rangle .
                                                                    \tag{2}
$$
此处用[薄端与时间位置分离的证明](../replica/roughend.md#所有时间位置离开纵源时)，只须分别记录普通端与二次标记的距离成本。为了给出准确的适用范围，列出所需改动。

* 在普通端只用 $\gamma=3-\ell<2$。确实 $a_R\asymp g_R$，由 (1) 前的普通纪录及轴值盒和比较，在固定紧区内
  $$
       \frac{G_{\rm lat}(i,j)}{g_R}
             \lesssim 1+\left(\frac{|i-j|+1}R\right)^{-\gamma}.
  $$
  $f_R$ 在定标半径 $d$ 的球内质量至多 $C(d+1/R)^2$。故舍去磁端近对的费用至多 $C(d+1/R)^{2-\gamma}$。与[无时间标记的输入](../replica/roughend.md#无时间标记的输入)相同，固定光滑化的二阶误差在迭代极限消失，全部磁矩、磁指数及添撤固定纵场均可使用。逐点磁权平方和至多 $C/(R^2g_R)\lesssim R^{\gamma-2}\to0$。
* 取以此面窗为端窗及纵源的形状。时间位置均支在与它有正间隙的一个紧区。对[分离系数 (1)](../offdiagonal/separate.md#只取各变量至多一次的系数)，二次标记各按最近标记的定标距离 $d_i$ 付 $C d_i^{-\rho}$，截于一格及单位距离。普通磁位置各按到其它普通磁位置的距离付同型的 $\gamma/2$ 次幂，来自[分离多点](../twoplane/envelope.md#分离多点)中普通腿的实际磁权。后者的平方核在面上行和有界，稍增 $\gamma$ 仍然成立。因而普通端的乘积费用一致可积，按所引薄端证明的树与环求和即可。两类位置互相之间没有小距离。
* [真实时间高矩](../offdiagonal/separate.md#真实时间的高阶界)中的取样点和递推胞只对体积势的支撑使用，故可用 $m(3-\rho)>3$。零场高矩也可直接在两枚固定端腿外放奇数枚交替标记，将两端按上一条平均，再用同一分格递推。底层 $R^\rho b_R\gtrsim1$ 来自二荷纪录。高磁阶截尾用同一面窗在固定倍场强下的磁指数界。[经验抽取](../offdiagonal/extract.md#经验时间)、[此前缀之后的新桥](../polar/independent.md#对另给的整条桥一致)和[撤场](../saturation/zero.md#用已走路径的总变差)只用前两条的普通端矩、分离时间系数及这里的最大胞估计，正是[分离支撑证明](../replica/roughend.md#所有时间位置离开纵源时)到投去全部旧桥为止的步骤。两端的实际位置不作时间标记，故不需对单格面上的真实时间用 $2-\rho>0$。

得到 (2)。这里没有把[一格厚的面钟](../replica/membrane.md)移到这些较宽的纪录。

## 对侧预测

有正剂量的路径必须从起窗穿越零层。固定 $R$ 时，若未在给定方片内碰到零层，则要走出相应大盒，周期绕行也一样。由[六面出盒界](../twoplane/cut.md#总代价)先取热力学上极限，再令方片扩大，此项趋零。因此 (2) 的右端与 $G(f,f)$ 的差的绝对值给 $H_R/g_R$ 的下极限一个下界。对任一 $a\in C_c^\infty(U)$，使 $v$ 在其支撑上为正，用 $a/\sqrt{\alpha v}$ 在逆算子的变分式中试探，得
$$
         \liminf_R H_R/g_R
               \ge 2G(f,a)-G(a,a)-\int_U a^2/(\alpha v).
$$
再令该支撑上 $v$ 的下界趋于无穷，即得 $\mathcal L_+$。另一侧的上界 $\mathcal B$ 直接由[真面反射](../../continuity/real-wick.md#反射图和二阶球谐)给出。

最后在 $G$ 的线性测试 Hilbert 空间内，记 $P$ 为到零层闭线性跨度的正交投影。由 $\gamma<2$，零层面窗与 $\theta f$ 都可在磁范数中以 $U$ 内光滑体窗逼近。反射在零层逐点固定，所以 $P\theta f=Pf$。在零层投影后再加入一维方向 $\theta f-Pf$，其范数平方为 $\mathcal F-\mathcal L$，与 $f$ 的内积为 $\mathcal B-\mathcal L$，得到 (1) 末项。由[逐横频投影 (4)](../onset/gap.md#硬命中至少收回线性预测)，$\mathcal L\le\mathcal B$，谱不止一个质量时严格。此处面核的局部可积性和薄窗逼近均由 $\gamma<2$ 给出。$\mathcal F>\mathcal B$ 由 $G$ 的严格径向下降可知。

在[原来的格点单层投影](../onset/gap.md#结论)中仍有 $L_R/g_R\to\mathcal L$，因为该文对投影本身的两向比较只需普通端的面行和及分离收敛。故在这些普通纪录上，若 $H_R\le L_R+o(g_R)$，则磁极限只能有一个质量。这里只从一份非负起窗取得必要条件。
