# 独立球面开链的相遇能量与小尺度聚集

考虑三维零场最近邻铁磁单位球面 $O(N)$，固定整数 $N\ge2$。按[荷二张量矩](tensorhardy.md)取周期磁化率端点 $\beta_*$ 的全空间态，XY 也可取 $\beta_\chi$ 的自由态。写
$$
 z=s^1+\mathrm i s^2,\qquad
 G(x)=\langle z_x\bar z_0\rangle,\qquad K(x)=\langle z_x^2\bar z_0^2\rangle,
 \qquad X_R=\sum_{Q_R}G,\quad Y_R=\sum_{Q_R}K,
$$
其中 $Q_R=[-R,R]^3\cap\mathbb Z^3$，距离一律用最大范数。记 $g(t)=G(te_1),\ k(t)=K(te_1)$。对 $1\le l\le R$ 定义
$$
 D(l)=\sqrt{g(\lfloor l/4\rfloor)},\qquad
 J(l)=\frac{D(l)}{X_l}\sum_{v=0}^l(1+v)^2\sqrt{g(v)k(\lfloor v/64\rfloor)},
 \qquad u_l=l^3 J(l)^2,\qquad
 U=U_R(\epsilon)=\max_{1\le l\le R}(R/l)^\epsilon u_l.
$$

在有限图上按[单链换色](wirebubble.md)的球面配对展开，用非负权 $f_a f_b$ 混合两个第一分量外端 $a,b$，除以 $S_f=\langle(M_f^1)^2\rangle$，其中 $M_f^i=\sum_a f_a s_a^i$。所得概率下有一条开放链，$L_x$ 计它经过 $x$ 的次数，包含两端，零长链计一次。独立按另一个窗 $f'$ 抽第二条链。两窗非零，支撑在 $Q_R$，在全空间态满足
$$
 \|f\|_2^2 X_R\le C_0 S_f, \qquad
 \|f'\|_2^2 X_R\le C_0 S_{f'}.                          \tag{1}
$$
**这里及下文 $\|f\|_2$ 是格点计数测度的二范数。**
例如两窗都可取 $1_{Q_R}$，因为每个 $Q_R$ 内的位移至少有 $(R+1)^3$ 对实现，且 $\langle s_a^1 s_b^1\rangle=G(a-b)/2$。

写 $W_x=L_xL'_x$，$I_A=\sum_{x\in Q_R\cap A}W_x$，$I=I_{Q_R}$。用全空间关联定义
$$
 p_x=\frac{N+2}{S_f}\langle M_f^1 M_f^2 s_x^1s_x^2\rangle,\qquad
 P=\sum_{x\in Q_R}p_x p'_x .
$$
由[拆点公式 (1)](universalwire.md)，$p_x$ 是访问概率的热力学极限，$P$ 是两链共同访问的不同点数的极限期望。先固定 $R$ 和两窗，沿所取态的有限图逼近取极限，记相应上、下极限为 $\limsup_{\rm vol},\liminf_{\rm vol}$。有限图中的窗方差均用有限图读数。

## 结论

任取 $\epsilon>0,\ q>1,\ 0<\delta<1$，以及 $0\le t<\epsilon(q-1)$。令 $\mathcal D_r$ 为边长 $r$ 的轴向格点立方体分格，每边含 $r$ 个点。对一切整数 $1\le r\le R$，
$$
 \boxed{\quad
 \limsup_{\rm vol}\sum_{A\in\mathcal D_r}\mathbb E I_A^q
 \le C P^{1-\delta} U^{q-1+\delta}(r/R)^t .
 \quad}                                                               \tag{2}
$$
这里分格的平移任意。常数只依赖固定模型、$C_0,\epsilon,q,\delta,t$。特别地对 $0\le s<\epsilon$ 有
$$
 \boxed{\quad
 \limsup_{\rm vol}\mathbb E
   \sum_{x,y\in Q_R}\left(\frac R{1+|x-y|}\right)^s W_x W_y
 \le C P^{1-\delta} U^{1+\delta},\qquad
 \liminf_{\rm vol}\Pr(I>0)\ge c(P/U)^{1+\delta} .
 \quad}                                                               \tag{3}
$$
若
$$
 Y_l\le C_1(l/R)^\epsilon Y_R\quad(1\le l\le R),\qquad P\ge c_1Y_R,   \tag{4}
$$
则 (3) 的右端分别可取 $C P Y_R$ 与正常数，允许常数另依赖 $C_1,c_1$。第一项条件可在 $Y_R/R^\epsilon$ 的纪录处取 $C_1=1$。在 (4) 下，即使仅保留互距至少 $cR$ 的两次相遇，二阶矩仍有 $c'P^2$ 下界，取 $c>0$ 充分小即可。这使[单行估计 (10)](oddchannel.md)中任意小幂的损失在这些尺度消失，并定量排除相遇质量集中在一个小盒的情形。

## 两个二点和的用法

以下引用[荷二逐腿权 (2)、轴值和 (6)](tensorhardy.md)。对普通端给 $D$，双荷端给 $J$，每个距离可取到其他端的最近距离（至少一），也可单独向下截短。对固定个数的标签，关联至多是权的乘积乘常数。这里用的是全空间临界定理，其临界输入是 $X_v\gtrsim v$ 和滑动红外 $X_d/X_v\lesssim(d/v)^2$，用于为各个双荷选择普通辅助偶极。下文没有对有限周期盒用增边单调性。

有
$$
 \sum_{j:\,1\le 2^j\le R} u_{2^j}\asymp Y_R,\qquad
 u_l\le C Y_l,\qquad Y_R\le C_\epsilon U,\qquad P\le C Y_R.           \tag{5}
$$
确实，对两枚双荷直接得 $k(l)\le C J(l)^2$，故用 $k$ 递减和轴值和比较即得 $Y_R\lesssim\sum_j u_{2^j}$，其中零点可由固定的 $u_1>0$ 控制。反向注意 $J(v)\ge cJ(l)$ 对 $l/2\le v\le l$ 成立，因为 $D$ 递减、$X_v\le X_l$，而 $J$ 定义中求和的根号部分递减，保留前半段只损失常数。由 $\sum_{v\le l} v^2 J(v)^2\le C Y_l$ 分壳即得前两个结论。将 $u_{2^j}\le U(2^j/R)^\epsilon$ 求和得第三个。最后对任意实权 $h$ 支撑于 $Q_R$，写 $q_x'=s_x^1s_x^2$。由磁窗四阶界及 $\langle q'_x q'_y\rangle=K(x-y)/8$，
$$
 \left|\sum_x h_x p_x\right|
 \le C S_f^{-1}\|M_f^1M_f^2\|_{L^2}
              \left\|\sum_x h_x q'_x\right\|_{L^2}
 \le C\sqrt{Y_R}\|h\|_2 .
$$
此处用了 $Y_{2R}\lesssim Y_R$。对两窗使用二范数对偶即得 $P$ 的上界。

## 多点标记只在双荷处截短距离

固定整数 $m>q$。对互距至少 $l$ 的 $m$ 个格点 $x_1,\ldots,x_m\in Q_R$，令 $B$ 为四个随机外端均距每个 $x_i$ 至少 $l'=\max(1,\lfloor l/3\rfloor)$ 的事件，$1\le l\le R$。则
$$
 \limsup_{\rm vol}\mathbb E\left[1_B\prod_{i=1}^m W_{x_i}\right]
 \le C_m J(l')^{2m}.                                                   \tag{6}
$$
一条链上按[一次换色标记 (4)](wirebubble.md)在每个标记选一次访问，沿链经过该接合就将颜色一、二互换，插入一对异色标签。此估计逐外端成立，故对第一条链可限定 $a,b$ 均避开标记。其期望受下式控制，
$$
 \frac{C^m}{S_f}\sum_{a,b\ {\rm 避开}} f_a f_b
 \left\langle s_a^1 s_b^{\alpha(m)}\prod_i q'_{x_i}\right\rangle ,
 \qquad \alpha(m)=\begin{cases}1&m\text{ 偶},\\2&m\text{ 奇}.\end{cases}
$$
先对有限项取热力学极限。展开 $q'=(z^2-\bar z^2)/(4\mathrm i)$ 及两根普通腿，按逐腿权只把双荷距离截到 $l'$。写 $d(a,b)=\max(1,|a-b|)$，$A(a)=\sum_i D(d(a,x_i))$。靠 $D$ 的递减性，普通端付的两个因子至多为
$$
 [A(a)+D(d(a,b))][A(b)+D(d(a,b))].
$$
轴值和比较给 $\sum_{a\in Q_R}A(a)^2\le C_m X_R$ 以及 $\sup_b\sum_{a\in Q_R} D(d(a,b))^2\le C X_R$。首项乘积对两端求和用两次 Cauchy–Schwarz，混合项先对只有 $D(d(a,b))$ 的一端用同一不等式，平方项用核的行和。四项总共至多 $C_m X_R\|f\|_2^2\le C_m C_0 S_f$。因而每条链的代价至多 $C_m J(l')^m$，由两链独立得到 (6)。这一步免去了将两根普通腿都按 $l'$ 计价所产生的外端损失，允许两外端重合。

此外，由[单点指数矩 (5)](wirebubble.md)，对任意固定 $q\ge1$，
$$
 \limsup_{\rm vol}\mathbb E W_x^q\le C_q p_x p'_x,
 \qquad P\le\liminf_{\rm vol}\mathbb E I
      \le\limsup_{\rm vol}\mathbb E I\le C P .                         \tag{7}
$$

## 逐层保留真实的一阶矩

选整数 $L\ge4$。先在边长依次为 $1,L,L^2,\ldots$ 的嵌套分格上证明。设 $r=L l\le R$，对该层每盒 $A$，令 $T_A$ 为 (6) 左端期望内的随机量对 $A\cap Q_R$ 中所有合格有序组的和。由 (6)，
$$
 \limsup_{\rm vol}\sum_A\mathbb E T_A
 \le C_{m,L}(R/r)^3 u_{l'}^m,                                         \tag{8}
$$
因为非空盒至多 $C(R/r)^3$ 个，元组数每盒至多 $r^{3m}$，且 $l'\ge l/5$。

逐样本置 $h=m+4$。若 $I_A>0$，从盒内按 $W_x/I_A$ 有放回独立抽取 $h$ 次。若至少有一对抽样点距离小于 $l$ 的概率超过一半，则由并集界及每个子盒最多接触含自身的 $27$ 个邻盒，
$$
 I_A^2\le 54 h^2\sum_{A'\text{ 子盒}} I_{A'}^2,
 \qquad I_A^q\le (54h^2)^q\sum_{A'\text{ 子盒}} I_{A'}^q .
$$
第二式用 $I_A\le54 h^2\max I_{A'}$。否则至少半数抽样两两分离，每个外端至多排除一个抽样点，尚余 $m$ 个合格点。枚举抽样槽位给 $I_A^m\le 2 h^m T_A$。与[差方向开迹的分格](encounter.md)相比，两条独立链各自换色，无须寻找共同的经过次序。

令 $\theta=(q-1)/(m-1)$。两种情形合并，包括 $I_A=0$，得到
$$
 I_A^q\le (54h^2)^q\sum_{A'\text{ 子盒}} I_{A'}^q
          +(2h^m)^\theta I_A^{1-\theta}T_A^\theta.
$$
记 $F(r)=\limsup_{\rm vol}\sum_A \mathbb E I_A^q$。对盒的计数测度和概率测度一起用 Hölder，由 (7)、(8) 得
$$
 \begin{aligned}
 F(r)&\le (54h^2)^q F(r/L)
        +C_{m,L}P^{1-\theta}(R/r)^{3\theta} u_{l'}^{q-1+\theta}\\
 &\le (54h^2)^q F(r/L)
        +C_{m,L}P^{1-\theta} U^{q-1+\theta}(r/R)^\gamma,
 \qquad \gamma=\epsilon(q-1+\theta)-3\theta .                          \tag{9}
 \end{aligned}
$$
第一行保留的是每层的局部权 $u_{l'}$。先取 $m$ 足够大，使 $\theta\le\delta$ 且 $\gamma>t$，再固定 $t<t'<\gamma$，最后取 $L$ 使 $(54h^2)^q L^{-t'}\le1/2$。底层 $F(1)\le C_q P$ 已满足 (2) 右侧把 $\delta,t$ 换成 $\theta,t'$ 的界，因为 $P\le C U$ 且 $U\ge u_1R^\epsilon$。按 (9) 归纳即得所有这些层的界。任意 $r$ 用不超过它的最大 $L$ 幂分格，每个盒与至多 $(L+2)^3$ 个小盒相交，反过来每个小盒与至多八个原盒相交。用幂平均比较，再由 $P\le C U$ 把 $\theta$ 增至 $\delta$，即得 (2)。

取 $q=2$ 和 $s<t<\epsilon$。若 $|x-y|\le r$，所在的边长 $r$ 子盒互为邻盒，所以近对总权至多 $27\sum_A I_A^2$。对 $r=1,2,4,\ldots\le R$ 的距离壳乘 $(R/r)^s$ 求和，用 (2) 和 $t>s$。最大尺度剩余的点对用 $r=R$ 时有限个盒的平方和控制。这就证明 (3) 第一式。第二式由 $s=0$ 的结论、(7) 及 Cauchy–Schwarz 得到。在 (4) 下，(5) 给 $U\lesssim Y_R$，(2) 对近对的界为 $C(r/R)^t P^2$，从总二阶矩至少 $P^2$ 中扣除即得所述远对下界。

## 极限中的交集

假设沿无穷列满足 (4)。先对各个固定 $R$ 取两条链在 $Q_R$ 内访问重数的任意共同热力学子列极限，存在性及固定 $R$ 下各阶矩的一致可积性由[单点指数矩 (5)](wirebubble.md)给出。再取 $R\to\infty$，在 $[-1,1]^3$ 上考察随机测度
$$
 \mu_R=P^{-1}\sum_{x\in Q_R} W_x\,\delta_{x/R}
$$
及两条链各自访问点集缩放后的紧集，空集取为孤立点。有限测度用弱拓扑，非空紧集用 Hausdorff 距离。联合律紧，因为紧集空间紧，且总质量的二阶矩一致有界。任意共同极限 $(\mu,F,F')$ 满足
$$
 \Pr\big(\mu([-1,1]^3)\ge1/2\big)\ge c,\qquad
 \operatorname{supp}\mu\subset F\cap F'\quad\text{几乎处处}.
$$
确实，总质量期望由一致可积性至少为一，二阶矩仍一致有界，而支撑包含关系是闭条件。对 $0<s<\epsilon$，先把核 $|u-v|^{-s}$ 截到高度 $H$。当 $R\ge H^{1/s}$ 时，对格点对截后核至多为 $2^s(R/(1+|x-y|))^s$。先传极限再送 $H\uparrow\infty$，(3) 给
$$
 \mathbb E\iint |u-v|^{-s}\,d\mu(u)d\mu(v)\le C_s .
$$
因此在 $\mu$ 非零的事件上，$F\cap F'$ 几乎必然具有至少 $\epsilon$ 的 Hausdorff 维数。具体地，对可数列 $s\uparrow\epsilon$，各自取势函数 $\int |u-v|^{-s}d\mu(v)$ 有界的正质量子集，在该子集上球质量至多为常数乘半径的 $s$ 次方，任意小球覆盖即给维数下界。

对同窗 $f=f'=1_{Q_R}$，若 (4) 第一项成立，还可自动得到
$$
 c Y_R\le R^3 k(R)\le C Y_R .
$$
事实上由 $K(v)\le k(|v|)$，取固定 $\eta>0$ 使 $C_1\eta^\epsilon<1/2$，从半径 $\lfloor\eta R\rfloor$ 以外得到 $k(\lfloor\eta R\rfloor)\ge cY_R/R^3$。由轴值和比较 (6) 及递减性，在其一半距离的轴值至多为 $C_\eta Y_R/R^3$。用轴值对数凸性把这段割线外推到 $R$ 即得下界，上界仍用轴值和比较。小半径调常数。因而对二进的 $R=2^j$，有 $2^{3i}k(2^i)\lesssim Y_{2^i}\lesssim 2^{-\epsilon(j-i)}R^3 k(R)$，自动满足[反对称磁腿 (1)](oddchannel.md)的第二项。

所以如果沿这样的二进半径还有 $X_l/X_R\lesssim(l/R)^\rho$（$1\le l\le R$，固定 $\rho>0$ 可取至多二），且该文 (2) 的分离窗 Wick 误差趋零，则由该文 (2)–(3) 有 $P\gtrsim R^3 k(R)\gtrsim Y_R$，适用上述交集结论。这里没有证明这些增长条件，也没有把两条独立开链的相遇概率等同于四阶亏损。
