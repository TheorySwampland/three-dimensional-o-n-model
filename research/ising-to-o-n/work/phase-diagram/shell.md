# Q1　立方体能量的绝对响应与跨尺度平方和

考虑三维最近邻单位球面铁磁，固定 $N\ge3$，$\beta$ 在正紧区间中，纵向场 $0<h\le1$。先取无限体积，写 $p=p(\beta,h)$ 为每点压强，
$$
 M=p_h,\qquad \chi=p_{hh},\qquad V=p_{\beta\beta},\qquad
 H(x)=\operatorname{Cov}(X_0,X_x),\qquad K(x)=\langle Y_0Y_x\rangle .
$$
$X$ 沿场，$Y$ 垂直。以 $x$ 为最小顶点的单位立方体有十二条棱，定义
$$
 U_x=\tfrac14\sum_{d\text{ 为该立方体的棱}} C_d,\qquad
 F(x)=\operatorname{Cov}(X_0,U_x).
$$
每条键在 $\sum_x U_x$ 中总权一。令 $R_j=2^j$，$f_j=\sup_{R_j\le |x|_\infty<2R_j}|F(x)|$，$j\ge0$。有
$$
 \boxed{\begin{aligned}
  \sum_{j\ge0} R_j^4 f_j^2&\le C V,\\
  \sum_x |F(x)|&\le C\sqrt{V\chi},\\
  \sum_x |x|_\infty |F(x)|&\le C\,\sqrt V/h .
 \end{aligned}}                                                     \tag{1}
$$
常数只依赖紧区间和 $N$。中式将压强 Hessian 的 Cauchy–Schwarz 界推进到局部合并后再取绝对值的和。末式是改进远端截断的关键。

[正场极限](../ising-ii/positive.md)给出局部收敛及 $K$ 的指数加权行和。[三分量](../os/vector/qubit.md)与[更高分量](../os/vector/energy.md)两窗界保证 $X,U$ 的各自及交叉协方差也指数可和，在远离 $h=0$ 的紧集上一致。故周期图二阶压强导数收敛，由积分得
$$
 V=\sum_x\operatorname{Cov}(U_0,U_x),\quad \chi=\sum_x H(x),
 \qquad p_{\beta h}=\sum_x F(x).
$$
此外 $V,\chi$ 均有一致正下界。有限偶环面上条件于一个奇偶类，另一类条件独立。单点条件密度相对均匀律有一致正下界，故任一单位投影条件方差有一致正下界。对总能量在偶点处要乘以六个奇邻点自旋和的模方，其均值至少六，由正场坐标幂展开知任意两邻点的点积均值非负。总纵向自旋则直接使用条件方差。除以体积并取极限即可。

## 转移表示与动量范围

对 $A=X,Y,U$ 令 $C_A(x)=\operatorname{Cov}(A_0,A_x)$，$S_A$ 为其 Fourier 变换。沿第一坐标取时间，$x=(r,y)$，$y\in\mathbb Z^2$。令 $w=0$（单点）或 $w=1$（立方体）。则
$$
 C_A(r,y)=\int e^{-(r-w)E+ip'\cdot y}\,d\nu_A(E,p'),\qquad
 r\ge w,\quad E\ge c|p'|_\infty.                                    \tag{2}
$$
允许 $E=\infty$，零次幂取一。为避免与压强混用，横向动量写成 $p'\in[-\pi,\pi]^2$。

给出这里所需的[谱锥论证](../ward/flux/cone.md)的两点版本。齐次场保持坐标整面、半整面与面对角面的反射正性。整面及面对角面可在镜面对称的自由盒上条件于镜面自旋，半整面用跨面核的正幂展开，再取正场局部极限。关于 $x_1=0$ 作反射内积，时间正移为正自伴收缩，横移为交换的酉算子。收缩性也可由 $\|Tf\|^2\le\|f\|\|T^2f\|$ 及局部词所有平移反射范数有界迭代得到。立方体关于整面反射后恰好占据 $[-1,0]$，给出 (2) 的位移 $w$。面对角方向 $e_1+e_2$ 的整步转移同样为正自伴收缩，因为中间反射面 $x_1+x_2=1$ 仍穿过格点。

具体证明谱支撑限制。对充分大整数 $t$ 考虑
$$
 B(j,k)=C_A((t+j+k)e_1+k e_2).
$$
在 $|j|,|k|\le L=\lfloor\epsilon t\rfloor$ 内，分别固定另一个整数，沿 $e_1$ 或 $e_1+e_2$ 的正转移都留下至少 $c_0t$ 步空隙。因而每个单变量有半径 $4L$ 的有界解析插值。事实上把两端局部词放在间隙两侧，留下的转移幂 $T^{l+s}$ 在 $\Re(l+s)>0$ 为收缩，端向量范数至多为局部词上确界。对角方向的奇偶余量可直接留在端点位置。这里 $\epsilon$ 取足够小的绝对常数。

为说明离散插值精度，在 $[-L,L]$ 中取 $D+1$ 个整数节点使 Vandermonde 绝对值最大，$D=\lfloor L/2\rfloor$。每个 Lagrange 基函数在整数点模至多一，因可替换对应节点。各变量 Taylor 截断误差 $O(4^{-D})$，故张量插值在整格误差 $O((D+2)^2 4^{-D})$。限制到 $j=-k$ 得单变量多项式 $P$，次数至多 $2D$。要在中心小复盘保持一致有界，可对次数参数从 $1$ 到 $D$ 逐级插值并对相邻结果之差应用[格上范数控制](../ward/flux/chart.md#中心复盘的格上范数控制)式 (2)。即次数至多 $2d$ 的差在 $|z|\le\eta L$ 上至多为格上误差乘 $C(1+d)^3 e^{C\eta d}$，取 $\eta$ 小后可求和。于是 $P$ 在该盘有界，在格上逼近 $C_A(t e_1+k e_2)$ 至 $O(e^{-ct})$。

对 $1\le l\le c_1t$ 取中心 $2l$ 阶差分，Cauchy 估计及逐次积分给
$$
 \int e^{-(t-w)E}|2\sin(p'_1/2)|^{2l}\,d\nu_A
 \le C[(Cl/t)^{2l}+4^l e^{-ct}].
$$
限制到 $|2\sin(p'_1/2)|\ge b$，$0<b\le2$，取 $l=\lfloor c_2bt\rfloor$ 并除以 $b^{2l}$。由 $b\log(2/b)$ 有界，取 $c_2$ 足够小得到 $C e^{-c_3bt}$。送 $t$ 到无穷，先对有理 $b$ 再对两个横向坐标应用，得 (2)。

## 可和谱密度的轴向估计

证明
$$
 \sum_{j\ge 2} R_j^3 C_A(R_j e_1)\le C S_A(0).                      \tag{3}
$$
$\nu_A$ 在横向动量上的边缘绝对连续，由 $C_A(w,y)$ 可和。相对于归一 Haar 测度写 $d\nu_A=d\nu_{A,p'}(E)\,dp'$。$E=0$ 无质量。置 $z=e^{-E}$，对 $r\ge1$ 求和后，$S_A(t,p')$ 等于零层贡献加
$$
 2\int z^{1-w}\frac{\cos t-z}{1-2z\cos t+z^2}\,d\nu_{A,p'}(E).
$$
可先加 Abel 因子。核随 $\cos t$ 不减，其导数含非负因子 $1-z^2$。由对称性及连续性，非负的 $S_A$ 随三个坐标绝对值各自不增。

取 $q=2^{-j}$ 充分小。$q/2\le E<q$ 上，上式的核从 $t=q$ 到 $t=q/2$ 增量至少 $c/q$，由分母 $\asymp q^2$ 和 $\cos(q/2)-\cos q\asymp q^2$ 直接得出。由 (2)
$$
 q^{-3}\nu_A\{q/2\le E<q\}
 \le C q^{-2}\int_{|p'|_\infty\le C_0q}
 [S_A(q/2,p')-S_A(q,p')]\,dp'.                                    \tag{4}
$$
令 $s(t)=S_A(t,t,t)$。按 $\min(q/2,|p'_1|,|p'_2|)\asymp 2^{-l}q$ 分层，$l\ge1$，每层面积至多 $C 2^{-l}q^2$，被积差至多 $s(c2^{-l}q)-s(C_1q)$。故对 $j$ 求和时望远镜上界为 $C(l+1)S_A(0)$，再乘 $2^{-l}$ 求和。高能量部分只需 $\|\nu_A\|=C_A(w e_1)\le C_A(0)\le S_A(0)$。最后用 $\sum_{j\ge2}R_j^3 e^{-(R_j-w)E}\le C(1+E^{-3})$ 即得 (3)。

## 横向核的二阶矩

有
$$
 h^2\sum_x x_1^2 K(x)\le C,\qquad
 \sum_{j\ge2}R_j^5 K(R_j e_1)\le C/h^2.                              \tag{5}
$$
先在环面令各点场在 $XY$ 面转角 $s f_x$，对数配分在 $s=0$ 的二阶导为
$h^2\sum_{x,y} f_x K(x-y) f_y-h M\sum_x f_x^2$。以逐点旋转消去场角，二阶导为一项非负方差加键的二次变分，故至少 $-\beta\sum_{x\sim y}(f_x-f_y)^2$，边无向只计一次。取 Fourier 模并用 $h\sum K=M$，取极限得
$$
 h^2(S_Y(0)-S_Y(t e_1))\le 2\beta(1-\cos t).
$$
取二阶系数即第一式。

对 $q=2^{-j}$，$R=1/q$，每个 $R\le r<2R$，由 (2) 与 $K\ge0$ 逐项成立，
$$
 \nu_Y\{q/2\le E<q\}
 \le C\int_{|p'|_\infty\le C_0 q}\sum_y K(r,y)e^{-ip'\cdot y}\,dp'
 \le C q^2\sum_y K(r,y).
$$
第一步因该能带上 $e^{-rE}\ge e^{-2}$，其余谱为正。对 $r$ 平均，乘 $q^{-5}$ 后至多 $C\sum_{R\le r<2R,y}r^2 K(r,y)$。求和并如 (3) 回到轴向转移即得第二式。

## 混合响应

对 $R_j\le |x|_\infty<2R_j$，$j\ge3$，沿最大坐标在两支撑中间取整面作反射 Cauchy–Schwarz。由 (2) 的轴向不增性，令 $r_j=R_j/2$，有
$$
 f_j^2\le C_X(r_j e_1) C_U(r_j e_1),\qquad
 0\le C_X(r_j e_1)\le K(r_j e_1).
$$
后式用[纵横支配](../ising-ii/lorentz.md)。且 $C_X(r_j e_1)\le C/r_j$，这是[反射范数比较](../continuity/prediction.md)式 (1) 对中心化单点的应用。该证明只用混合、立方反射正性与谱锥，[正场纯态](../continuity/face.md)具有这些性质。结合 (3) 对 $U$ 的估计得 (1) 第一式。每壳至多 $C R_j^3$ 个点，故
$$
 \sum_{j\ge3}R_j^3 f_j
 \le \left(\sum_{j\ge3} R_j^3 C_X(r_j e_1)\right)^{1/2}
      \left(\sum_{j\ge3} R_j^3 C_U(r_j e_1)\right)^{1/2}
 \le C\sqrt{\chi V}.
$$
将左侧改为 $R_j^4 f_j$，右侧第一因子的 $R_j^3$ 改为 $R_j^5$，用 (5) 控制。初始有限层由有界性和 $V,\chi$ 的下界补入。(1) 证毕。

## 用于磁化逐次减半

令 $m=m_*(a)>0$，$m_*(b)=m/2$，$m_*(\beta)\ge m/2$ 于 $[a,b]$，$\delta=b-a$，令 $u$ 为零场最近邻点积均值。写
$$
 T=\frac{\sqrt{\delta [u(b)-u(a)]}}m .
$$
取 $h$ 充分小后有
$$
 \boxed{\qquad
 \int_a^b\sum_{L\le |x|_\infty<U} \frac{F(x)}{M}\,d\beta
       \le-\tfrac12\log2,\qquad
 0\le L\le c\max\{\delta^{-1/(3-\eta_N)},1/T\},\quad
 U\ge CT/h,\quad U>L .\qquad}                                       \tag{6}
$$
$L,U$ 为整数，$\eta_N$ 见[逐键相对响应](kernel.md)。对随后充分大的偶环面也成立。

事实上，$M\ge m_*(\beta)$ 由压强凸性得到，$M\to m_*(\beta)$ 于每个固定端点。由[零场分类](../continuity/sphere.md)与局部收敛，
$$
 \int_a^b V\,d\beta=p_\beta(b,h)-p_\beta(a,h)
 \longrightarrow 3[u(b)-u(a)]>0.
$$
严格性由前面 $V$ 的一致正下界。故 $m^{-1}\int_a^b\sqrt V\le C T$。由 (1) 第一式和 $\sum_{R_j<L}R_j^2\le C L^2$，$L\ge1$ 时内盒绝对积分至多 $CLT$。另由逐键界，内盒还可用 $C\delta L^{3-\eta_N}$。此处立方体所有键距原点至多 $3L+3$，权数有限。外部绝对积分由 (1) 末式至多 $CT/(hU)$。全和积分趋于 $-\log2$，故适当选择常数留出严格余量即得 (6)。固定 $h$ 后指数尾对周期盒一致，因而能同时传回所有 $U$，距离用最短周期代表。取极限的顺序是先固定减半区间，再定小正场，最后选大体积。

外半径中的系数 $T$ 依赖区间。与[原环带](annulus.md)的 $h^{-1}\log(2/h)$ 相比，对固定区间送 $h\downarrow0$ 时这里可去掉对数。立方体到原键的权均非负，所以仍可从留下的加权环带扣掉条件符号项。上述绝对值界不能直接应用到扣除后的单独一项，也没有排除增长环带上许多微小负贡献的累积。
