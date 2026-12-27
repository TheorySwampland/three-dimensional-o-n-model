# 四分之一温度模与有序集的边缘

研究推导，待复核。沿用[长度扫描的温度结论](pilot.md)的三维最近邻模型，写 $M=M_\beta(h)$，$m_\beta=m_*(\beta)$。主要估计只在原有热力学量上作出，允许多个可和或有序分支。

## 真实磁化

对所有有限 $N\ge2$，$0<\delta=|\beta-\beta'|\le1/2$，$0<h\le1$，有
$$
 \boxed{\begin{aligned}
       |M_\beta(h)-M_{\beta'}(h)|
                     &\lesssim\delta h^{-7/9},\\
       |M_\beta(h)^2-M_{\beta'}(h)^2|
                     &\lesssim\delta h^{-2/3}\sqrt{\log(2/h)} .
 \end{aligned}}                                                      \tag{1}
$$
第二行用 $p_{hh}\le M/h$ 和 $M^3 p_{\beta\beta}\lesssim h^{-1/3}\log(2/h)$ 作 Cauchy，再积分。第一行只需 $M p_{\beta\beta}$。因而当 $M_\beta(h)\le C h^\alpha$、$\alpha>0$ 时
$$
                 m_{\beta'}\lesssim
       (\delta\sqrt{\log(2/\delta)})^{3\alpha/(2+6\alpha)}.           \tag{2}
$$
取 $h=(\delta\sqrt{\log(2/\delta)})^{1/(2/3+2\alpha)}$ 即可。特别对于 $N\ge3$ 的任一零磁化点，可用[终点估计 (2)](../anisotropy/combine.md#终点横向磁化率与两种稀疏记录)的任意 $\alpha<7/135$，从而
$$
              \boxed{\quad m_{\beta'}\lesssim_\theta\delta^\theta
                                 \qquad(\theta<7/104).\quad}        \tag{3}
$$
这是对所有候选端点的统一上界，不能决定有序区在哪一侧。在两个任意温度上，对 $N\ge3$，由[斜轴撤场 (1)](../anisotropy/oblique.md#斜轴下的一次撤点与二值探针)有 $M_\beta(h)^2-m_\beta^2\lesssim h^{2/23}$。同一比较用 $\alpha=1/23$ 得
$$
           |m_{\beta'}^2-m_\beta^2|
               \lesssim(\delta\sqrt{\log(2/\delta)})^{3/26}.
$$

## 任意键表

令 $0\le h\le1$，$K_h(\beta)$ 为[共同标量项](../thresholdshell/contrast.md#实方向上的估计)的一加两侧增压二阶商上确界。以 $f_x$ 为改键表 $t$ 在立方体中的十二棱平均。写 $b_e=\partial_{J_e}\log C$，其中 $C$ 为任意固定至多 $n$ 枚标签的非零角矩，场沿平面内第一轴。则
$$
 \boxed{\begin{aligned}
    \int_I\sqrt{K_h(\beta)}\,d\beta&\lesssim |I|^{5/8},\\
    \log \left\langle e^{\sum_e t_e E_e^\circ}\right\rangle
              &\lesssim \sum_e t_e^2+\sum_x |f_x|^{5/4},\\
                \sum_e |b_e|^5&\lesssim_n 1+\log(1/C).
 \end{aligned}}                                                     \tag{4}
$$
第一行取正紧集内的任意子区间。在[真实对数响应 (1)](gradient.md#共同的压强模)中，将压强梯度连续幂换成 $1/4$ 即可。具体说，长度 $l$ 的区间上，跨度不小于 $l$ 的 $K_h$ 商至多 $C l^{-3/4}$。其余跨度由邻近三倍区间内的曲率极大函数支付，弱一范数至多 $C l^{1/4}$。两者开方积分得到首行。再用立方体棋盘和方向差实表界得次行。对角矩的泊松观测沿有限支撑的 $\epsilon\operatorname{sgn}(b_e)|b_e|^4$ 测试，利用单边有界及熵至多 $\log(1/C)$，吸收 $\epsilon^{5/4}$ 项即得末行。

因此对全温区和上述所有场，[真键整盒复窗](../targetclock/holder.md#结论)的逆宽可取 $R^{12/5}$，真键能量的协方差至多 $C(1+r)^{-6/5}$。前者在 (4) 次行用 $R^3(R^{-12/5})^{5/4}=1$，后者由[盒到谱层](trace.md#标量与单边的上界)用于 $R$ 盒平均能量得到。对零磁化点的零场可用[更强的同温估计](leverage.md#两条推论)。
