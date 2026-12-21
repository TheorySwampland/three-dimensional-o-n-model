# 体化学势的零增压区间与横向质量

三维最近邻铁磁单位球面模型，固定 $0<\beta<\infty$，整数 $2\le N<\infty$。固定内部平面 $X,Y$，$z=X+\mathrm iY$。沿第一格轴加入绕此平面的纯虚角，实参数记为 $\mu$。允许齐次实磁场 $H$ **垂直于该平面**，包括 $H=0$。故 $N=2$ 时只取零场。本页为研究证明，待复核。

写 $h=|H|$。用[多个电荷与实场](charge-direction.md)中的一个平面，单位体积压强减去无场无偏移的压强记为 $\mathcal P(\mu,H)$。记
$$
   p(h)=\mathcal P(0,H),\qquad g_H(\mu)=\mathcal P(\mu,H)-p(h),\qquad
   e_H(x)=\sup_\mu\{\mu x-g_H(\mu)\}.
$$
设 $\nu_H$ 为无偏移的平移不变态。$h>0$ 或零场最大磁化 $m=0$ 时取[唯一平移不变态](face.md)。若 $H=0,m>0$，取磁化 $mn$ 的平移遍历态关于球面 $n$ 的均匀混合。它是唯一同时平移不变且内部不变的态，见[等长及分类](sphere.md)。写
$$
 K_H(x)=\nu_H(X_0 X_x)=\tfrac12\nu_H(\bar z_0 z_x),\qquad
 \chi_H=\sum_x K_H(x),\qquad
 \tau_H=-\lim_{n\to\infty} n^{-1}\log K_H(n\mathbf e_1).
$$

## 定理

在上述所有温度和场，
$$
 \boxed{\quad
   \lim_{L\to\infty}E_{L,H}(1)
       =\tau_H=e_H'(0+),\qquad
   g_H(\mu)=0\ \Longleftrightarrow\ |\mu|\le\tau_H .
 \quad}                                                              \tag{1}
$$
$E_{L,H}(1)$ 是横截面为边长 $L$ 的**周期**正方形、纵向无限的柱上，未加偏移时一荷首能量减真空能量。$\tau_H>0$ 当且仅当 $\chi_H<\infty$，其中 $h>0$ 总满足此条件。若 $|\mu|<\tau_H$，还精确有
$$
 \boxed{\quad
   \mathcal P(\mu,H+t X)-p(h)
       =\frac{t^2}{2}\sum_{x\in\mathbb Z^3} e^{\mu x_1} K_H(x)
          +O(t^4).
 \quad}                                                              \tag{2}
$$
$H+tX$ 中的 $X$ 表示对应单位向量。误差对 $\mu$ 的内紧集一致。

这给出[圆周模型的零压区](../lee/potential.md#零压区与一个温度判据)在任意分量的版本。这里不用加边的化学势单调性，也不交换体极限与凸函数在零密度处的单侧导数。关键是对固定层数的矩阵元从下估计其**每单位面积**的对数，再使用整个体压强的凸性。

## 一　柱上的一荷能量

记 $K_{L,H}$ 为周期截面柱上平稳真空态的相应二点，$A=L^2$。柱可由纵向有限周期取极限，故 $L\to\infty$ 时任一局部聚点都有上述平移与内部对称性，等于 $\nu_H$。在 $H=0$ 沿全部整数宽也如此。以 $T$ 表示含垂直场且层内作用各半的时间转移，$T$ 除以其首值作归一化，$\psi$ 为单位真空向量。写 $T_\mu$ 为它在荷 $q$ 上再乘 $e^{\mu q}$，选择 $z$ 为正一荷。因 $H$ 垂直于平面，实场乘子保持各荷。按[扇区拼接](density-energy.md#一扇区和横截面的拼接)，
$$
         g_H(\mu)=\lim_{L\to\infty}A^{-1}\log\|T_\mu\| .
$$
该证明的切边、强制增长及固定密度收敛均原样成立，故 $e_H$ 也是固定密度的体能量。

有
$$
  E_{L,H}(q)\ge |q|E_{L,H}(1),\qquad
  E_{L,H}(1)=-\lim_{n\to\infty}n^{-1}\log K_{L,H}(n\mathbf e_1).
                                                                    \tag{3}
$$
说明外场的范围。[柱顶的正性](charge-face.md#转移和接触直线)在角 Fourier 基上逐项成立，垂直场只给额外的正乘子。乘 $z_v^q$ 的真空向量与对应首向量有非零重叠。对有限柱中两端的 $p z_v,\ r\bar z_v$ 插入，[双荷源](cone-source.md#两个独立荷源及定向作用)允许任意实的平面外场。其关于 $pr$ 的负实根逼近仍给出系数对数凹，见[仿射因子 (2)](charge-face.md#余轴的仿射因子)的无额外乘子情形。先取无限柱的固定距离读数，再取距离的负对数率即给荷凸性，阶乘不影响。此处只用非严格凸性。

平稳柱的轴向二点是 $[0,1]$ 上正谱矩，全格亦然。二点逐项非负，由坐标符号或角展开。轴向邻点二点严格正，例如给定除 $X$ 外的投影，符号 Ising 的该边二点至少为该边耦合的双曲正切，振幅几乎处处正。故 $\tau_H$ 存在、有限，且
$$
   \limsup_L E_{L,H}(1)\le\tau_H,\qquad
       K_H(x)\le K_H(0)e^{-\tau_H|x|_\infty}.
                                                                    \tag{4}
$$
第一式可用任一固定 $n$ 的 $K_{L,H}(n\mathbf e_1)/K_{L,H}(0)$ 下界首谱值的 $n$ 次幂，再令 $n\to\infty$。第二式先由正谱矩控制轴向，在柱上横移一端后用 $T^n$ 二次型 Cauchy，再取全格极限，用立方对称。

## 二　有垂直实场的切面与四点

在有限图上给各点只加同一平面外的实场 $H$。写 $K_{ai}=\langle X_a X_i\rangle$。允许点重合。由[切面证明 (1)–(2)](cut.md#两个交叉配对)的同一个半正定矩阵有
$$
 \left|
 \langle z_a z_b\bar z_i\bar z_j\rangle
               -4(K_{ai}K_{bj}+K_{aj}K_{bi})
 \right|
   \le 8\sqrt{K_{ai}K_{aj}K_{bi}K_{bj}}.                            \tag{5}
$$
确实，另加 $t f X$ 后 $Y$ 仍为空轴，[实场协方差比较 (1)](real-wick.md#被标记的一条路)给
$\langle Y_aY_b\rangle_t-\operatorname{Cov}_t(X_a,X_b)\ge0$，零处取等。取二次变分只用 $XY$ 平面的转动与反号不变，故原矩阵不变。其对角估计用到的两色矩非负，取场方向为第三轴后按非负幂展开即可。复乘积仍为所用两个两色矩之和的四倍。固定有限支撑时可取无限柱和全格极限。

同样只转动这个平面，垂直场没有导数。由[割上分部积分 (6)](cut.md#只用两种荷源的切面证明)及 (5) 得
$$
 K_{ab}\le C_\beta\sum_{\substack{i\in D,\ j\notin D\\i\sim j}}
                       (K_{ai}+K_{aj})(K_{ib}+K_{jb})
                   \qquad (a\in D,\ b\notin D).                     \tag{6}
$$
若 $\chi_H<\infty$，取充分大固定立方割，第一因子之和可任意小，迭代即得 $\tau_H>0$。若 $h>0$，[加权旋转](../ising-ii/positive.md#加权旋转)已给 $\chi_H<\infty$。反向用 (4)。

若 $0<s<\tau_H$，在 (6) 两边乘 $e^{s d_\infty(a,b)}$，右端逐项按三角不等式分给两只核。这里 $d_\infty$ 在周期方向用最短距离。由 (4)，全格中可取固定半径 $r$ 使第一因子加权后的系数和小于 $1/2$，局部收敛使充分宽的周期柱上也小于一。对 $b$ 还在割外的项迭代，初始远余项可先用 $K\le1$ 在每个固定 $a,b$ 将未加权读数作路径展开，未停下的余项无权时几何趋零。对已停项重新配权，终段只付 $e^{s(r+1)}$。故
$$
          K_{L,H}(x)\le C_s e^{-s d_\infty(0,x)}                    \tag{7}
$$
对所有充分大的 $L$ 成立。由 (3) 和 (4)，柱能量收敛到 $\tau_H$，包括 $\tau_H=0$ 的情形。因此 $|\mu|<\tau_H$ 时，充分宽的柱上 $\|T_\mu\|=1$，给出 (1) 的零区包含，由连续性包括端点。

## 三　固定层数的双荷源

置 $\mathsf X=\sum_{y\in B_L}X_y$ 为截面乘法算子，
$$
   S_t=e^{t\mathsf X/2} T_\mu e^{t\mathsf X/2},\qquad
   D_{L,n}(t)=\langle\psi,S_t^n\psi\rangle,\qquad n\ge1 .
$$
这是使用**未加偏移**的真空作两端。当 $t\ge0$ 时 $S_t$ 在平面角的 Fourier 基和剩余坐标上有非负核，因为乘子也有非负 Fourier 系数。若 $t>0$，核几乎处处严格正，故首向量与 $\psi$ 有正重叠。于是
$$
  \frac{\log D_{L,n}(t)}{An}
    \le\frac{\log\|S_t\|}A
    \ \xrightarrow[L\to\infty]{}\ \mathcal P(\mu,H+t X)-p(h).
                                                                    \tag{8}
$$
固定 $L,t>0$ 时左端随 $n\to\infty$ 趋于中项。右端压强公式由 $H$ 的层乘子保持各荷得到。$t<0$ 用内部反号。

以 $u=(u_1,y)$ 记时空点，$0\le u_1\le n$。端层权 $b_u=1/2$，其余层权一。在原未偏移平稳柱中有恒等式
$$
 D_{L,n}(t)=\left\langle e^{tF}\right\rangle,\qquad
 F=\tfrac12\sum_u b_u
               (e^{\mu u_1}z_u+e^{-\mu u_1}\bar z_u).
                                                                    \tag{9}
$$
将每步的 $e^{\mu Q}$ 依次向右移到真空，$Q$ 为荷算子。严格地可先作实转角，等式两边再解析延拓，或逐项按各层荷守恒求和。

将 (9) 限于任一有限图近似。[双荷源 (3)](cone-source.md#两个独立荷源及定向作用)对 $t$ 的右半平面给无零点，左半平面用反号。柱极限由固定支撑上的整函数紧一致收敛保留此性。$D_{L,n}$ 是偶整函数、指数型，$D_{L,n}(0)=1$，故有乘积 $\prod_j(1+\lambda_j t^2)$，其中 $\lambda_j>0$，和有限。用 $x-x^2/2\le\log(1+x)\le x$，对所有实 $t$ 得
$$
  \frac{t^2}2 V_{L,n}-\frac{t^4}{8} B_{L,n}
             \le \log D_{L,n}(t)\le \frac{t^2}2 V_{L,n},             \tag{10}
$$
其中
$$
 \begin{aligned}
       L_{ai}&=e^{\mu(a_1-i_1)}K_{L,H}(a-i),\\
       V_{L,n}&=\sum_{a,i}b_a b_i L_{ai},\\
       B_{L,n}&=\sum_{a,b,i,j}\sqrt{L_{ai}L_{aj}L_{bi}L_{bj}} .
 \end{aligned}
$$
这里 $L_{ai}$ 用两点下标区别于边长 $L$，各和限于所取 $n+1$ 层。确实 $\langle F\rangle=0,\ \langle F^2\rangle=V_{L,n}$，四次项只有两正两负，故
$$
 \left|\langle F^4\rangle-3V_{L,n}^2\right|
     \le (6/16)\cdot8 B_{L,n}=3B_{L,n}
$$
由 (5) 即得。除以 $4!$ 就是左端的误差系数。

现在设 $\chi_H<\infty$。由 (7)，**对每个固定 $n,\mu$**，无论 $|\mu|$ 与 $\tau_H$ 谁大，都有 $B_{L,n}\le C_{n,\mu}An$。若 $|\mu|<s<\tau_H$，还可对一切 $n\ge1$ 取 $B_{L,n}\le C_{\mu,s}An$。事实上后一情形中每个平方根因子 $\sqrt{L_{ai}}$ 的行列和及上确界一致有界。四条边留三条成树，第四条取上界，从叶子向根求和即可。前一情形只须另付固定的 $e^{2|\mu|n}$。

## 四　零区的另一面及响应

仍有 $\chi_H<\infty$。先取 $|\mu|<\tau_H$。在 (10) 除以 $An$，固定充分大的 $L$，先令 $n\to\infty$。由 (7) 及时间平移不变性，
$$
     \lim_n \frac{V_{L,n}}{An}
          =\sum_{x\in\mathbb Z\times B_L} e^{\mu x_1}K_{L,H}(x).
$$
再送 $L\to\infty$，(7) 给一致尾界。连同 (8) 和上节第二种误差界得到 (2)，误差对内紧集一致。特别在 $\mu=0$ 时实场增量的二次系数正是 $\chi_H/2$。

反过来假定 $g_H(\mu_0)=0$，其中 $\mu_0>0$。固定 $0<\mu<\mu_0$，取 $a=\mu/\mu_0$。由[联合凸性](charge-direction.md#一有限体积及下界)，
$$
   \mathcal P(\mu,H+tX)-p(h)
    \le (1-a)\big[\mathcal P(0,H+tX/(1-a))-p(h)\big]
    =\frac{\chi_H t^2}{2(1-a)}+O_a(t^4).
$$
对 (8)、(10) **固定 $n$ 先送 $L\to\infty$**，再除 $t^2/2$ 并令 $t\to0$。第一种误差界已经足够，所以
$$
   \frac1n\sum_{r,s=0}^n b_r b_s
            \sum_{y\in\mathbb Z^2}e^{\mu(r-s)} K_H(r-s,y)
                         \le\frac{\chi_H}{1-a}.
$$
每个固定时差所得归一化权趋于一，故由非负性和 Fatou 得 $\sum_x e^{\mu x_1}K_H(x)<\infty$。只读正轴就有 $\mu\le\tau_H$。令 $\mu\uparrow\mu_0$ 即证所需包含。此处没有对极限压强在临界偏移处求导。

最后若 $\chi_H=\infty$，则 $H=0,\ \tau_H=0$。当 $m>0$，由[全局二次下界](pressure-reverse.md#定理)知 $g_0(\mu)>0$ 对 $\mu\ne0$ 成立。当 $m=0$，用[体电荷能量的无条件下界](density-energy.md#四三次量级的下界出现频率)。说明其范围。由 (6) 不可能有严格收缩，全格零场盒和 $S_R\ge cR$。反射铺满给 $\chi(b_R)\gtrsim S_R$，$b_R=(R^3 S_R)^{-1/2}$，其中 $\chi$ 是加实场后垂直于该**实场**的响应。故 $\chi(u)\gtrsim u^{-1/2}$。按[最大相关](maximal.md)，小正场的二点满足统一 $C/(1+|x|)$ 上界，故二阶矩长度 $\xi(u)^2\gtrsim\chi(u)$。在所引文 (6) 让实场落在化学势平面内，取 $u=\epsilon\mu^4$，$\epsilon>0$ 充分小，得到 $g_0(\mu)\gtrsim|\mu|^6$ 于零附近。此论证只用固定温度的零磁化及不可和性，不要求温度为哪个区间的端点。于是零增压区间在不可和时退化为单点。由 $g_H$ 偶凸、$g_H(0)=0$，共轭函数在零处的次梯度即该区间，完成 (1)。
