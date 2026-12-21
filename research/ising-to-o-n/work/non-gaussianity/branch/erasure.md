# 删去任意固定条普通桥后保留全部二荷分离矩

**研究稿，待复核。** 在三维最近邻铁磁 XY、临界零场自由态工作。令 $z_x=e^{{\rm i}\theta_x}$，格点轴向一荷、二荷二点分别为 $g(r),b(r)^2$，即
$$
       g(r)=\langle z_o\bar z_{re_1}\rangle,\qquad
       b(r)^2=\langle z_o^2\bar z_{re_1}^2\rangle .
$$
先取自由盒穷竭，以下在涉及路径时也先在有限盒计算，再使盒子趋于无穷。取[二荷合格半径](../../embedding/association/residence-power.md) $R\to\infty$，即对某个固定 $3/2<\rho<3$ 有
$$
                b(s)\le C_0(R/s)^\rho b(R)\qquad (1\le s\le R).
                                                                    \tag{1}
$$
可先取二进 $R$，固定倍率调整只改常数。假设这些尺度的普通磁场有高斯极限。若只知道[磁窗 Wick 条件 W](../spectrum/transfer.md)，可先取子列。只用一荷二荷的分离词一起取极限，由[分离解析图](../../embedding/association/harmonic-array.md#解析图)及合格性可行。以下各阶均指固定有限阶。

## 模型和结论

取两个固定有界开盒 $A,B\subset\mathbb R^3$，可用一张坐标面以正空隙分开。格点窗位于按 $R$ 放大的盒中。以固定非零非负光滑 $f$ 支在 $A$ 中，取
$$
 M=\sum_u f_u z_u,\quad f_u=c_R f(u/R),\quad
 \langle |M|^2\rangle=1,\quad X=\sqrt2\,\Re M .
$$
在有限盒以当时的协方差选 $c_R$。由合格性 $g(R)\asymp R^{-3}X_R$，$X_R=\sum_{|x|_\infty\le R}\langle z_o\bar z_x\rangle$，故 $c_R\asymp(R^3\sqrt{g(R)})^{-1}$。在 $B$ 内取有限个非负光滑探针 $\phi_i$，支撑两两正距，置
$$
   Q_i=\frac1{R^3 b(R)}\sum_x\phi_i(x/R)\cos(2\theta_x),
   \qquad Q_I=\prod_{i\in I}Q_i .
$$
不需要 $Q_i$ 作为随机变量有一致二次矩。

用[同图普通桥](../../large-charge/rejoining.md#在一个副本里分配访问份额)的 $\Pi_k$。在**一份**有向流上放 $k$ 对普通端，指定每对为一条从正到负的开链，两端都按 $f_u$ 求和。所有普通链按标签区分，允许重合。记第 $j$ 条在点 $x$ 的实际时间为 $T^j_x$，即该链在该点每次配对所获单纯形份额之和，包括端点配对。写
$$
   T^{[k]}_x=\sum_{j\le k}T_x^j,\qquad p_x=(1-T^{[k]}_x)^{1/2},
   \qquad
   T^j_i=\frac1{R^3 b(R)}\sum_x\phi_i(x/R)T_x^j,\quad
   T^{[k]}_i=\sum_{j\le k}T^j_i.
$$
下标 $i$ 专指探针标签，$x$ 指点。$\Pi_k$ 只除真空配分，其总质量是 $\langle |M|^{2k}\rangle/k!=\langle X^{2k}\rangle/(2k-1)!!\to1$，$\Pi_0$ 为无开链情形。用 $\langle F_p\rangle_p$ 表示在剩余耦合 $p_xp_y J_{xy}$ 下求真空矩，每个一荷标签另乘 $p_x$，二荷乘 $p_x^2$。标量权仍以原图归一。

对任意固定 $k,I$ 有
$$
 \boxed{\begin{aligned}
    \int\!\left(\langle Q_I\rangle-
                     \langle(Q_I)_p\rangle_p\right)d\Pi_k&\longrightarrow0,\\
    \int\!\left(\langle X^2 Q_I\rangle-
                     \langle X_p^2(Q_I)_p\rangle_p\right)d\Pi_k
                                                     &\longrightarrow0 .
 \end{aligned}}                                                      \tag{2}
$$
两个被积量逐样本非负并可逐个 Fourier 荷型取出。因此也能把两枚普通端改成任意规定符号和受 $C f_u$ 支配的各自权。特别 (2) 包含任意给定的两枚异号二荷，这两个点可以相隔任意固定正距离。该文的 $k$ 无需随 $R$ 增长，证明会在取极限以后用到任意大的整数 $k$。

[前缀损失](../speed/prefix.md)已给出单条普通磁桥对 $G,H$ 的定量控制。这里增加任意多二荷，结论为定性。保留的是有间隙的磁窗与二荷探针，不能直接把活动端当作一个外加探针。

## 份额和剩余真空

在有限盒有精确公式
$$
 \frac{\langle X^{2k} Q_I\rangle}{(2k-1)!!}
   =\int \sum_{J\subset I}
       \left(\prod_{i\in J}T^{[k]}_i\right)
                   \langle(Q_{I\setminus J})_p\rangle_p\,d\Pi_k .      \tag{3}
$$
此处 $\Pi_k$ 已经积分剩余真空，只保留开链及其份额。说明两种等价的计数方式。先在无向的球面配对展开中，$2k$ 枚第一色外腿必须配成 $k$ 条链，各端等权，故可固定配对并除去 $(2k-1)!!$。每条第一色链有两个 $\sqrt2$ 外端因子，恰将单链的 $G/2$ 单位改为 $G$。每根链定向，闭圈两色改成两个方向，所得是 $\Pi_k$。关于单纯形，每点的总配对数为 $d$，对 $d$ 份时间非负且总和至多一的均匀分配给出局部阶乘 $1/d!$。先定开链份额，余下单纯形把其余半边各乘 $p_x$，见[首链披露 (4)](../../large-charge/rejoining.md#只披露首链)。故给定已读链，剩余的是改图上的同类实验，新增链的相对份额乘 $p_x^2$ 才是原图绝对时间。

逐点写 $\cos(2\theta_x)=1-2\sin^2\theta_x$。第二色腿不进入第一色开链，因而每枚 $\sin^2$ 只在余图上留 $p_x^2\sin^2\theta'_x$。按[普通臂的振幅恒等式 (4)](../../xy-threshold/dormant/residence.md#从完整单臂留下的真空读取奇矩)同一积分，$1-2p_x^2\sin^2\theta'_x=T^{[k]}_x+p_x^2\cos(2\theta'_x)$。对探针展开得 (3)。也可直接使用[带符号的切口公式](cumulant.md#带符号的格点恒等式)，对每对普通腿及每个二荷求和两种符号。

另有两个事实。

* 对任意固定 $h\le k$ 条指定链，$\Pi_k$ 的相应边缘相对于 $\Pi_h$ 的密度是剩下 $k-h$ 条链在改图中的质量，各端另付剩余半径。它在 $[0,1]$ 中，上界用 Ginibre 和复 Wick 各项非负。又两个总质量都趋于一，故在变差下相差 $o(1)$。
* 对任意固定 $m<\infty$，
$$
                  \int\Big(\sum_i T^{[k]}_i\Big)^m d\Pi_k\le C_{m,k}.
                                                                    \tag{4}
$$
常数允许依赖固定盒子及探针。故上项边缘比较可带任何固定次的探针时间多项式，余项仍趋零。

### 时间矩的界

第一项边缘比较说明 (4) 只须对 $\Pi_1$ 证明。这里给适合 (1) 全部范围的证明。取奇数 $q\ge m$ 足够大，使 $(3-\rho)q>3$。在 $RB$ 内互距至少 $d$ 的 $q$ 个点，$1\le d\le R$，由 (3) 及余图偶次二荷余弦矩非负，
$$
         \int\prod_{j=1}^q T^1_{x_j}\,d\Pi_1
                  \le \langle X^2\prod_j\cos(2\theta_{x_j})\rangle
                  \le C_q b(R)^q(R/d)^{\rho q}.                      \tag{5}
$$
最后一步在两盒间取坐标镜面，磁侧用四点 Wick 上界。二荷侧反射后得到 $2q$ 个互距至少 $c d$ 的点，直接用[任意多二荷行和 (1)](../../embedding/association/harmonic-row.md#结论)，取其中的偶极长度为 $d$ 的足够小固定倍数，常数可依赖 $q$。有界小 $d$ 时用 $b(R)R^\rho\gtrsim1$。可先在关于此面反射对称的有限盒算，再用固定有限组位置过极限；对任意充分大的自由盒也可用 Ginibre 放大至全格正矩。此处的 (3) 在插入**点**而非窗时不作二荷定标。

具体分格如下。只在 $RB$ 中的点上计时间，$S(C)=\sum_{x\in C\cap RB}T^1_x$。固定充分大的整数 $L$，在边长 $d=L^a\le R$ 的嵌套格子上写 $F(d)=\sum_C\int S(C)^q d\Pi_1$。逐样本在一个 $C$ 中按时间权抽 $q$ 个点。若两点距离小于 $d/L$ 的概率至少一半，则某一直接子格占有 $\ge c_q S(C)$。这是按碰撞的两枚标签取并集，再注意相邻子格数有界。反之至少一半的幂由分离项支付。用 (5) 得
$$
 F(d)\le C_q F(d/L)+C_{q,L}\,R^3 d^{3(q-1)}
                          b(R)^q(R/d)^{\rho q}\qquad (d\ge L).
$$
有 $F(1)\le C R^3$。选 $L$ 使 $C_q<L^{(3-\rho)q-3}$，迭代到尺度与 $R$ 可比，用底层的 $b(R)R^\rho\gtrsim1$ 和最上层只有固定多个格子，得 $\int S(RB)^q d\Pi_1\lesssim(R^3 b(R))^q$，即证 (4)。

## 以链数为变量的多项式

固定任意 $I$。令 $B_{I,R}=\langle Q_I\rangle$，$B_I=\lim B_{I,R}$。对每个 $k$，
$$
 P_I(k)=\lim_R\frac{\langle X^{2k}Q_I\rangle}{(2k-1)!!}
      =\sum_{j=0}^{|I|}
              \frac{2^j(k)_j}{(2j)!}
                     \lim_R \langle{:X^{2j}:}\ Q_I\rangle ,
             \qquad (k)_j=k(k-1)\cdots(k-j+1).                     \tag{6}
$$
$(k)_0=1$。这是关于非负整数 $k$ 的同一多项式。将 $X$ 按真实方差一作 Wick 排序，低阶抽配给出上式系数。高于 $2|I|$ 的系数在极限为零，由[有限磁阶数 (1)](../../embedding/association/harmonic-chaos.md#结论)，不需二次交换或向内复返。这里该文的磁两尺度核上界取 $\gamma=\rho<3$，在 (1) 下由[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)得到；使用的固定标签只到荷二。其非对称源证明中的所需固定词反射界已由[两类标签的分离解析图](../../embedding/association/harmonic-array.md#反射范数)给出。普通窗近碰撞误差在反射后只需 $\gamma<3$，故可包括在同一非负磁窗中的全部磁端。若 $B_I=0$，仍使用该文允许非中性 $P$ 的结论，然后对有限多个符号作线性组合。

先沿任意子列，再对全部整数 $k$ 及所取探针的时间乘积对角抽取，使所需时间矩都有极限。这由 (4) 保证。可始终先取盒极限的聚点，也可先固定 $R$，取盒足够大使已经出现的自旋矩逼近全格值，最后沿对角列取极限。以下每个有界性和每个极限都对这样的选择适用。

由边缘比较，对任意 $J\subset I$，
$$
            D_J(k)=\lim_R\int \prod_{i\in J}T^{[k]}_i\,d\Pi_k
$$
是次数不超过 $|J|$ 的多项式。将每个 $T^{[k]}_i$ 展开为单链时间，按分到同一条链的探针分块。对分成 $j$ 个块的一项，极限系数等于 $\Pi_j$ 下的对应乘积矩，选择链号的数量为 $(k)_j$。特别 $D_\varnothing=1$，非空 $J$ 有 $D_J(0)=0$。

按 $|I|$ 归纳证明 (2) 首项。空集直接成立。对 (3) 的每个非空 $J$，余下的真空读数可换成 $B_{I\setminus J,R}$，积分误差为 $o(1)$。确实它在零及此一致有界的原矩之间，由 Ginibre 和非负 Fourier 系数，按归纳假设其差的一阶积分趋零，结合 (4) 即得。故
$$
 \lim_R\int\langle(Q_I)_p\rangle_p\,d\Pi_k
                =P_I(k)-\sum_{\varnothing\ne J\subset I} D_J(k)B_{I\setminus J}.
$$
这个多项式对**全部非负整数** $k$ 介于零与 $B_I$，因而恒等于其在零处的值 $B_I$。这证明首项。不必同时控制随 $R$ 增长的链数。由于结论与所取聚点无关，得到原列上的收敛。

## 在余图再加入一条链

对 (2) 第二项左侧涉及的改图读数，给定先前 $k$ 条链，应用单链版 (3)。用全图绝对时间，得
$$
   \int \langle X_p^2 (Q_I)_p\rangle_p\,d\Pi_k
      =\int \sum_{J\subset I}
       \left(\prod_{i\in J}T^{k+1}_i\right)
                \langle(Q_{I\setminus J})_{p'}\rangle_{p'}\,d\Pi_{k+1},
                                                                    \tag{7}
$$
$p'$ 是全部 $k+1$ 条链留下的半径。每个新标记在旧图中的 $p_x^2$ 恰把新链相对时间换为绝对时间。在右侧用已经证明的首项以及 (4) 替换所有余图矩，随后把第 $k+1$ 条链的边缘换成 $\Pi_1$。再按首项在 $\Pi_1$ 上恢复余图读数，反用 (3)，得 $\langle X^2 Q_I\rangle+o(1)$。这就证明第二项。整个论证对 (2) 的两项也能保留任意前缀，只需沿特定样本按半径逐点单调性比较。
