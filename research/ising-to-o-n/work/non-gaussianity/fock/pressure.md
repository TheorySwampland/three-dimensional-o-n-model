# 四分量二次势在无色圈上的重整

**研究推导，待复核。** 三维零场最近邻单位球面，$N=4$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度的周期热力学极限，取[二次势窗口](../frame/sector.md#短表)的 $3/2<\rho<2$ 二荷纪录。以下无需 W。与[分离级数](tensor.md)的区别是这里使用**真实格点势**，先在格点处理近对。

设 $s=(x_1,x_2,y_1,y_2)$，$z=x_1+\mathrm i x_2$，$w=y_1+\mathrm i y_2$。令 $v$ 为非负连续紧支窗，$v_i=v(i/R)/(R^3b_R)$。取
$$
   V=\sum_i v_i(|z_i|^2-|w_i|^2),\quad S(t)=\langle e^{tV}\rangle,
   \quad L_\gamma=\sum_i v_i T_i^\gamma,\quad S_j=\sum_\gamma L_\gamma^j .
$$
$T^\gamma$ 是[无色圈](../insert/sample.md#真空圈的大小)的实际时间。以 $\mathbb P_0$ 为零势圈律，$\mathbb P_t$ 为加势后的无色边缘，$\mathbb E_t$ 为其期望。按[独立染色](../coloring/limit.md#给定颜色)，
$$
  \frac{d\mathbb P_t}{d\mathbb P_0}
       =\frac{\prod_\gamma\cosh(tL_\gamma)}{S(t)},\qquad
                \langle V^2\rangle=\mathbb E_0 S_2 .
$$
则有固定 $c>0$，在 $|t|\le c$ 上
$$
 \boxed{\begin{aligned}
   \operatorname{Var}_t S_2+\mathbb E_t(S_3^2+S_4)&\le C,\\
   |\log S(t)-t^2\langle V^2\rangle/2|
        +D_{\rm KL}(\mathbb P_t\Vert\mathbb P_0)&\le C t^4 .
 \end{aligned}}                                                     \tag{1}
$$
有限体积上各估计只要求固定 $R$ 后周期充分大。沿[共同编号](../nullcone/wide.md#共同编号与单圈的测度)的任意圈极限，以下用 $\ell_\gamma$ 表极限 $L_\gamma$，以 $\mathcal L_\gamma$ 表相应的极限占用测度。定义
$$
    A_\delta=\sum_\gamma\iint v(x)v(y)
       \mathbf1_{\{|x-y|_\infty>\delta\}}\,d\mathcal L_\gamma(x)d\mathcal L_\gamma(y),
       \qquad Z_2=\lim_{\delta\downarrow0}(A_\delta-\mathbb E A_\delta).
$$
此极限在二阶范数中存在。置
$$
   H(t)=\tfrac{t^2}2 Z_2+
      \sum_\gamma\left(\log\cosh(t\ell_\gamma)-\tfrac{t^2}2\ell_\gamma^2\right).
$$
则
$$
 \boxed{\quad \log S(t)-t^2\langle V^2\rangle/2
                         \longrightarrow\log\mathbb E e^{H(t)} .
       \quad}                                                       \tag{2}
$$
加势后极限圈律也恰为零势极限乘 $e^{H(t)}/\mathbb E e^{H(t)}$。这里只断言实剂量的小区间。

## 给两枚不同的圈分平面

先在有限周期图计算。不妨 $t\ge0$。对任意逐项非负表 $a_{ij}$ 记
$$
    A_\gamma=\sum_{ij}a_{ij}T_i^\gamma T_j^\gamma,\qquad
    A=\sum_\gamma A_\gamma,\quad
    Y=\sum_\gamma A_\gamma\tanh(tL_\gamma).
$$
则
$$
    \boxed{\quad
      \operatorname{Var}_t A\le
            \mathbb E_t\sum_\gamma A_\gamma^2+\operatorname{Var}_t Y .
          \quad}                                                    \tag{3}
$$
确实 $A\pm Y$ 的均值分别是按 $a_{ij}$ 求和的 $\langle z_i^2\bar z_j^2\rangle_t$ 和 $\langle w_i^2\bar w_j^2\rangle_t$。给一枚圈的两点时间开口，固定其走第一或第二平面，原来的二倍裸圈强度变为一倍，势因子分别从 $\cosh(tL)$ 变成 $e^{\pm tL}$。按[指定圈 (2)](../insert/sample.md#真空圈的大小)，两条开桥的两个配法恰好再给二倍，故乘子正是 $1\pm\tanh(tL)$。同点也按两枚时间标记计算。两份物理读数的乘积期望，对应于 $(A+Y)(A-Y)$ 只保留圈编号相异的项，因为正交平面的腿不能相接。按[同势平面的振幅 FKG](../frame/sectorpair.md#先按同势的两轴分面)，给出振幅后两个角图独立，两份角均值单调方向相反，故此期望不超过两均值之积。整理并用 $1-\tanh^2\le1$ 得 (3)。

## 三次和的二阶矩

对相对边长 $r\in[1/R,1]$ 的盒 $Q$，写 $L_\gamma(Q)$ 为只保留盒内的时间，$S_j(Q)=\sum L_\gamma(Q)^j$。对任意固定偶数 $k\ge4$ 和正整数 $p$，
$$
                \|S_k(Q)\|_{p,t}\lesssim_{p,k} r^{k(3-\rho)} .       \tag{4}
$$
直接用[高次和 (1)](../nullcone/wide.md#带圈编号的分格)的分格证明。确实展开 $p$ 次幂中每个不同编号均有偶数个标记，在相应圈上把 $\cosh(tL)$ 放大到 $e^{tL}$，把标记按循环次序交替染为 $z^2,\bar z^2$。在分离点上，所得整组指定桥是[短表 (2)](../frame/sector.md#短表)的非负分项，位置单价仍为 $C B(d)$，$B(d)\le C b_R(R/d)^\rho$。这是原分格递推唯一需要改变的输入，递推吸收仍用 $k(3-\rho)>3$。盒子可放大固定倍。

$L_\gamma>1$ 的三次和用 $S_4$。其余各圈展开三次和，按三点最大间距的二进档 $r$ 分组，最小档 $r=1/R$ 包括重合。每档用 $O(r^{-3})$ 个固定倍 $r$ 盒覆盖全部三点表，每盒中至少有一对点距离 $\gtrsim r$，最小档免此要求。取
$$
 B_\gamma=\sum_{i,j\in RQ,\ |i-j|_\infty\gtrsim rR}
                     v_i v_j T_i^\gamma T_j^\gamma .
$$
由上节第一平面两点及短表，$\mathbb E_t\sum B_\gamma\lesssim r^{2(3-\rho)}$。并且
$$
     \left\|\sum_{L_\gamma\le1}B_\gamma\right\|_{2,t}
                     \lesssim r^{2(3-\rho)} .
$$
同圈部分用 (4) 的 $S_4(Q)$。异圈部分在两圈都短时，乘子 $1+\tanh(tL)$ 及 $1-\tanh(tL)$ 均有正下界，故可用 (3) 证明中的异平面乘积上界，两个均值都至多 $C r^{2(3-\rho)}$。

取 $0<\epsilon<6-3\rho$，令 $\tau=r^{3-\rho-\epsilon}$。$L_\gamma(Q)\le\tau$ 的部分另付 $3\tau$，其余用 $\tau^{-1}S_4(Q)$。故本盒三次和的二阶范数至多 $C r^{3(3-\rho)-\epsilon}$，按盒、档求和收敛。由 (3) 取 $a_{ij}=v_iv_j$，此时 $0\le Y\le t S_3$，即证 (1) 首行。

## 配分与实剂量

令 $U_t=\sum_\gamma L_\gamma\tanh(tL_\gamma)$，有 $|U_t-t S_2|\le C t^3 S_4$。因此
$$
        |\partial_t\mathbb E_t S_2|
             =|\operatorname{Cov}_t(S_2,U_t)|\le C t ,
        \qquad \partial_t\log S(t)=t\mathbb E_0 S_2+O(t^3) .
$$
各次微分在固定格盒合法，总时间有确定上界。由 $\log\cosh u\le u^2/2$，
$$
       D_{\rm KL}(\mathbb P_t\Vert\mathbb P_0)
                     \le t^2\mathbb E_t S_2/2-\log S(t).
$$
积分即得 (1)。

在零势 (3) 有 $Y=0$。取 $a_{ij}=v_iv_j\mathbf1_{\{|i-j|_\infty\le\delta R\}}$，则该近对和的方差上界在先取格距极限、再送 $\delta\downarrow0$ 时趋零。确实右端至多同圈四访中前两点靠近的质量，按[高次和的共同极限](../nullcone/wide.md#共同编号与单圈的测度)及无原子性即得。远对和有[分离两窗的全部固定矩](../blocktilt/cluster.md#分离的两窗二次和)并取到 $A_\delta$，可用有限覆盖，截断边界由分离二点的绝对连续性略去。于是 $Z_2$ 如述存在，且 $S_2-\mathbb E_0 S_2$ 连同全部圈占用一起收敛，二阶矩也收敛。

最后 $\log\cosh u-u^2/2=O(u^4)$，故 $H(t)$ 的格点版依分布收敛到 $H(t)$。其指数的期望由 (1) 有正上下界，按 (1) 的熵界，这些指数一致可积。由此得到 (2) 及圈律的换权。这里没有把发散的 $\mathbb E_0 S_2$ 直接替换成连续核的积分。
