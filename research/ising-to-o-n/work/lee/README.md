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
