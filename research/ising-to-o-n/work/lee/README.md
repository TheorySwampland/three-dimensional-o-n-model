# 正场、相位与电荷谱

以下均为推导笔记。主模型是三维最近邻铁磁单位圆自旋，零场二点取自由极限。尚未证明临界点上的全尺度刚度上界或正场二阶矩体积上界，也未证明两个临界阈值相同。可直接得到的最短非高斯判据是[正场二阶矩长度](volume.md)。另一条经[固定端角度](phase/angle.md)和[化学势压强](potential.md)到四阶亏损。

## 正场

记 $X=\cos\theta$，$Y=\sin\theta$，实场沿 $X$ 方向。$M(h)$ 是齐次场的原点磁化，$K_h(x)=\langle Y_0Y_x\rangle_h$，$C_h(x)=\operatorname{Cov}_h(X_0,X_x)$，$G(x)$ 为零场点积关联。写
$$
 \chi_T=M/h=\sum_x K_h(x),\quad
 \xi^2=\frac{\sum_x x_1^2K_h(x)}{2\chi_T},\quad
 \rho=hM\xi^2,\quad Q=hM\xi^3 .
$$
$\xi$ 是二阶矩长度，$m_T$ 是横向核沿轴的指数衰减率，始终区别 $1/\xi$ 与 $m_T$。

* [逐点 Lee–Yang 响应](response.md)给正源的单点 Stieltjes 表示。若非负探针的标准化第四累积量趋零，则任意固定放大倍数的逐点正向响应都趋近线性值，比较是相对误差。另有 $0\le C_h\le K_h\le G/2$ 和 $M$ 对场轮廓的次可加性。
* [横向核的逐步削弱](transverse.md)给矩阵卷积比较，推出自由磁化率发散时 $M^3\gtrsim h$。零场极限另给第四亏损的树图上界。
* [正场刚度](stiffness.md)给化学势二次响应 $\rho$ 的两个方向比较，$\rho$ 随场和耦合分别不减。[实轴割线](slit.md)给 $m_T(h')\ge \frac2\pi\arcsin(h'/h)m_T(h)$，$0<h'<h$。
* [双份源端配对](partner.md)将 $a=hM'/M$ 读为两套定向配对在同一个源端出发后选中同一终点的概率，将 $h\rho'/\rho$ 读为两个终点位移相关系数的两倍。由 $K_h^2\le C_h(C_h+2M^2)$ 及反射谱，[纵向响应](goldstone.md)给 $Q\to0$ 时 $a\to1$，$Q\to\infty$ 时 $\liminf Qa\ge 1/(16\pi)$。在有序区由此得纵向易感度的 $h^{-1/2}$ 型下界。

## 临界尺度

写 $X_R=\sum_{|x|_\infty\le R}G(x)$，$h_R=(R^3X_R)^{-1/2}$。在 $\beta_\chi\le\beta\le\beta_m$，

* [有限半径与状态方程](equation.md)给 $\mathcal T_R X_R^2/R^3\gtrsim1$。其中 $\mathcal T_R$ 是宽 $8R+1$、长 $2R+2$ 的自由侧边柱上两端固定角的零角曲率。
* [正场二阶矩判据](volume.md)给 $\sup_{0<h\le1}Q(h)<\infty$ 足以排除具有非接触协方差的高斯极限，允许同一极限中可能有接触项。若有此输入，在纪录半径可抽到非高斯重构子列，并有 $M(h_R)\asymp\sqrt{X_R/R^3}$ 和 $X_R\gtrsim R^{3/2}$。
* [端角的实、虚偏移](phase/rayleigh.md)和[两源零点](phase/angle.md)给接线传输的单调性与等价读数。[两源四阶亏损](../os/vector/twist.md)有 $D(F+G)\mathcal T_R\gtrsim\operatorname{Cov}(F,G)^2$，用于支撑分离的非负涂抹。另见[切割角流](phase/flow.md)、[路径前缀](phase/prefix.md)与[首击停时](phase/stop.md)。
* [串联与分片](series.md)给 $\inf_R\mathcal T_R>0$。还给临界区体化学势增压下界 $g_\beta(\mu)\gtrsim|\mu|^3/\log^2(1/|\mu|)$。若曲率上界成立，则 $g_\beta(\mu)\asymp|\mu|^3$。
* [有限截面能量](spectrum.md)、[体化学势](potential.md)、[端点零绕数](../ising-ii/winding.md)和[同号双盖](../embedding/cover.md)给出等价问题。包括 $\sup_R\mathcal T_R<\infty$、$g_\beta(\mu)=O(|\mu|^3)$、每个固定电荷的最低能量在大尺度下具有超线性系数、二进立方环面的绕数方差一致有界。由[正场屏蔽](screen.md)或[刚度估计](stiffness.md)，$\rho(h)\lesssim m_T(h)$ 是充分条件。
* [带标记闭圈](circuit.md)把绕数矩母函数控制在单圈读数的两个函数之间。另有余圈的环流方差比较。[相邻电荷差线](line.md)及[多线共访](contact.md)把固定截面上相邻电荷的谱矩阵元读成访问概率，给出双层响应的充分条件。

## 临界温度

[稀疏整数荷](pressure.md)和[电流 Gram 恒等式](current.md)以一份正场、一份零场的流得到能量增量和角度二次响应差的同一表示。若 $\beta_\chi<\beta_m$，中间闭温区的单位孤立荷电阻只能有对数级的温度积分，且电流协方差增量在垂直截面上的平均须有足够慢的相对衰减。需要能提升这个估计的新输入。

## 正场质量

以下固定三维最近邻自由态的 $\beta_\chi$，$A=1+\chi_T m_T$，$g(k)=G(ke_1)$，$Y_R=\sum_{x_1=0,\,|x|_\infty\le R}G(x)$。

* [整段首达历史](history.md)对任意半径给 $Y_R\le C R^2 M^2+C A^2(1+\sum_{k\le R}g(k))$。无须指数假设，$(\chi_T m_T)M^{1/3}\sqrt{\log(2/M)}\to\infty$。[定量移点](front.md)另给一种以完整前方子图作比较的论证。
* [加权访问矩](moment.md)给任意非负探针的阶乘矩上界。若 $g(r)\le D(1+r)^{-2+\alpha}$，$1/2<\alpha<1$，则 $\sum_{x_1=0}K_h(x)\le C_\alpha D^{1/\alpha} A^{3-1/\alpha}$。若 $g(r)\lesssim(1+r)^{-3/2}$，则 $\chi_T m_T\gtrsim M^{-2/3}/\log^2(2/M)$。
* [单层增长率的递推](marginal.md)给不带指数假设的上极限。每个充分大的 $T$ 内有 $s=\log(1/M)\in[\sqrt T,T]$ 使 $\log(\chi_T m_T)\ge(16/25)s-C s/(\log s)^2$。这一估计只选择部分场强，仍未得到三次增压所需的 $\chi_T m_T\gtrsim(\chi_T M)^{2/3}$。
* [纯接触列](plateau.md)在标准柱曲率有界的条件下，给 $h=t h_R$ 的周期立方体磁场与总扭角配分比的极限乘积，且 $R\rho(t h_R)\to0$、$Q(t h_R)\to0$。此处假定 $X_{\lfloor aR\rfloor}/X_R\to1$ 对每个固定 $a>0$ 成立。

## 电荷与截面

* [跨截面的首投影](cylinder.md)给 $\limsup_{R\to\infty}R^{3/2}\log^{3/2}(2R) E_1(R)>0$。全尺度另有[自选尺度一荷下界](../large-charge/scale.md)。
* [稀疏接缝](sparse.md)给全尺度 $E_1(R)-E_1(3R)\gtrsim R^{-19/3}\log^{-3}(2R)$，并给出相邻两荷各在一根小柱时合入宽柱的能量节省。各荷单层振幅满足 $a_p(w)\ge a_p(x)G_{\rm cyl}((0,w),(0,x))$。
* [横放窄柱](tube.md)给 $\gamma_q=E_{q+1}+E_{q-1}-2E_q\ge (2R)^{-Cq\log(2q)}$，对全部 $R,q\ge1$ 一致。若 $R E_p(R)\le A_0p\log(2R)$，则 $\gamma_q\ge(2R)^{-C_{A_0}q}$ 对 $1\le q\le p$ 一致。这些多项式还不足以说明 $R E_p(R)/p$ 在先取大截面后随 $p$ 无界。
* [单边削弱的镜像反例](mirror.md)给每个 $\beta>0$ 上有限格点子图的一条实际首达历史，保留侧到镜面点的二点函数严格小于削弱侧对应值。仍可考虑对全部前段积分后的比较。

## 电荷扰动

[逐边变分界](density.md)以全格正场与双层压强逐项约束首投影及贯穿轨道的平均占用。[保留余图](erasure.md)把费用缩小为移走开放轨道所损失的增压。进一步的应用见[双层增压](overlap.md)、[三角图](../large-charge/triangle.md)与[平面窗口](sheet.md)。若 $M(h_R)\lesssim\sqrt{X_R/R^3}$，则平面缝和整体温度的窗口分别达到 $\sqrt{p/(R^d B_d(R))}$，其中 $d=2,3$，$B_d$ 为相应维度的平方和。[分离轴值](window.md)对固定荷数还给以 $g(\lfloor aR\rfloor)$ 控制的窗口，在纯接触列上可放宽。

## 末段与激发谱

[截面中心的共同插入](center.md)区分只翻一条末段与同时翻两条。差为二时，只翻一条会留下指数因子 $e^{n\gamma_j}$，不能直接推出相邻两插入的点积和至少为一。该页给出有限连通截面的反例，在临界方柱上改用同一个中心点的乘积下界，并保留带实际乘积的慢模结论。允许两个插入点不同时，一般有限连通截面的激发谱曲率界也得以保留。[共同标记](anchor.md)另给指定点条件下的反向探索估计及与访问次序无关的计数界，尚未由这两项消去曲率递推损失。

## 有序相

以下要求零角磁化 $m>0$。$A_T$ 是纯态横向磁场的牛顿核系数，$\rho=\lim_{h\downarrow0}\rho(h)$。

* [频率微分方程](logistic.md)给终点概率的 Fourier 变换在 $\log h$ 上满足具有一致消失误差的 logistic 方程。
* [弱场预解式](resolvent.md)给任意 $R^{-2} a_R$ 的有界正轮廓下，沿共同子列的横向极限 $m(D+a)^{-1}$，允许格点振荡和部分位置不开场。$D$ 的符号为 $\phi(|k|^2)$，$m/A_T\le \phi(s)/s\le \rho/m$，其比值随 $s$ 不增。在密度一的二进尺度上可用单个 Laplace 倍数，倍数暂可随尺度漂移。
* [角流与弱场](ward.md)给纯态和弱场下，磁窗和体积平方根定标的角流的全阶联合高斯极限。尚未排除角流中与磁窗独立的梯度投影项，也未得 $\rho A_T=m^2$。
* [二阶矩亏损](defect.md)将有序态的终点二阶矩一致可积等价地写成 $\int_{k^2}^{kA(k)}\varepsilon_h(k e_1)\,dh=o(k^2)$，其中 $A(k)\to\infty$ 且 $kA(k)\to0$。被积函数乘 $M(h)^2$ 正是两份独立副本加入逐点连接时同相角曲率的导数。固定任意小于 $\pi/4$ 的正实角，磁化模平方损失的场积分也给出同一个亏损的上下极限。

## 删减过程

[后缀响应](suffix.md)在有限图任意单调删减历史上，使用逐点附加的固定场标签和曲率比较给出后缀响应的加权平方极大估计，权可依赖于整段历史。另给标记开路删减的平均曲率损失上界和高响应点集的容量上界。直接用于临界贯穿仍需估计访问位置的点积核势。
