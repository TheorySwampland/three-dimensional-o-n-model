# 两次坐标反射与分离报告的二阶散度

**研究推导，待复核。** 对[两坐标次序](corner.md)，可以把角域外的预测条件换成一项关于弱高斯报告的信息量条件。用到的真实自旋只在一侧的坐标半空间上。另一侧只保留固定剂量的报告，报告盒与这张真平面之间还有空带。以下证明归约，尚未证出所需的散度上界。

## 只给定一张坐标平面

采用[角域的结论](corner.md#结论)的模型、两个开关及二荷纪录，$N=3,4$ 在偶周期磁化率端点 $\beta_*$，也允许该处指定的 XY 自由磁化率端点选择。写 $\mu$ 为零场原图，
$$
   n=R^3,\qquad b=b_R,\qquad Y=n b^2,\qquad
   \rho=1+\eta,\qquad 0<\eta\le 10^{-3}.
$$
取 $z$ 为 $1/R$ 至一的二进数，$\kappa=1/200,\ \theta=1/10$，
$$
        h=\lfloor c_0 R z^{1+\kappa}\rfloor,\qquad
        l=\lfloor c_1 R z^{1+\theta}\rfloor .
$$
$c_0>0$ 固定充分小，只需取到能使用[删边与空带](#删边与空带)。$c_1>0$ 还可以在下面的假设成立后缩小。

设 $h\ge 1$。允许平移坐标，写 $x=i_1,\ y=i_2$，$\Theta_x,\Theta_y$ 表关于 $x=0,y=0$ 的两个反射，$\mathcal A=\sigma(s_i:x\le0)$。取在
$$
                   x\ge h,\qquad y\le-h,\qquad |i|_\infty\le C_* R
$$
内的一座格点长方体 $B$，$C_*$ 固定充分大，能容纳下文的测量盒。给出 $B$ 和 $\Theta_y B$ 的两份报告，剂量 $\tau_0>0$ 固定，
$$
              O_i=\sqrt{\tau_0/Y}\ q_i+Z_i .
$$
原图读数 $q_i$ 为开关试验的第一块平方振幅减其零场均值，$Z_i$ 独立标准高斯，与自旋独立。按 $B$ 编号，第二份报告另用镜像位置。写 $p(a,c\mid\mathcal A)$ 为两份报告给定 $\mathcal A$ 的联合 Lebesgue 密度。由[整面 Markov 性](../../ising-ii/plane.md#整层-markov-性)，给定 $x=0$ 的全部自旋即可。

若存在 $\tau_0,c_1>0$ 及有限 $C,\alpha$，使在每个 $l\ge1$ 的档和上述每座 $B$ 上都可取严格正概率密度 $\pi$，满足
$$
 \boxed{\qquad
       J=\mathbb E_\mu\iint
                \frac{p(a,c\mid\mathcal A)^2}{\pi(a)\pi(c)}\,da\,dc
                                 \le C z^{-\alpha},
        \qquad}                                                       \tag{1}
$$
则在这列纪录上 $\liminf D>0$。其中 $D$ 为[开关试验](switch.md#两个相反方向的开关)的磁四阶亏损。$\pi$ 可随 $B,R,z$ 改变。$\log J$ 是包含真平面记录的联合律相对于其真平面边缘与两份 $\pi$ 的乘积的 Rényi 二阶散度。此处要求至多对数级散度，不要求它趋零。

## 消矩和两张镜面

取目标 $j$，满足 $j_1,j_2\ge h$，只用 $l\ge1$ 的档。令 $m$ 为下文选的固定大整数，缩小 $c_1$ 使 $2ml\le h/10$。用[消矩平均](difference.md#消去格点-laplace-的低阶项)的 $P_r,G_r,L$，置
$$
 \begin{gathered}
        A_{j,r}=\big((I-(I-P_r)^m)q\big)_j,\quad A_{j,0}=q_j,\qquad
        q_j-A_{j,r}=(G_r^m L^m q)_j,\qquad r\ge1,\\
        U_r=A_{j,\lfloor r/2\rfloor}-A_{j,r},\qquad
        M=b(R/h)^\rho .
 \end{gathered}
$$
$A_{j,r}$ 的系数模至多 $C_m r^{-3}$，支撑半径至多 $2mr$。对 $1\le r\le l$，由[盒矩及分离差分](../symmetric/chart.md#点上的界)有
$$
 \begin{aligned}
       \|U_r\|_4 &\lesssim_m M(h/r)^\rho,\\
       \|\mathbb E_\mu[U_r\,\Theta_x U_r\mid y\le0]\|_2
                       &\lesssim_m M^2(r/h)^{4m}.                    \tag{2}
 \end{aligned}
$$
第一行对 $r=1$ 用 $bR^\rho\gtrsim1$。第二行的条件是所有 $y\le0$ 真自旋。平方恰为四个象限内各一份 $U_r$ 的乘积期望，由整面 Markov 性及反射。四份读数用 $G_r^m L^m$ 和较小半径的同式展开，各付 $O_m(r^{2m})$ 的卷积绝对和。四点中心的互距至少为 $h$，每个 $L^m$ 给 $2m$ 阶差分，故矩至多 $C_m M^4 (r/h)^{8m}$。这里使用零场原图的分离四点，没有对已给真自旋的 Gibbs 律用反射正性。

给定原自旋时，$B$ 上的报告密度记为 $f_a$，它是 $B$ 上自旋的正函数。令
$$
      W=\int f_a\,\Theta_x f_a\,\frac{da}{\pi(a)},\qquad
      p_a=\mathbb E_\mu[f_a\mid\mathcal A],\qquad
      u_a=\mathbb E_\mu[U_r f_a\mid\mathcal A].
$$
先在 $x=0$ 反射，再在 $y=0$ 反射，得到
$$
 \begin{aligned}
       \mathbb E_\mu\int \frac{|u_a|^2}{\pi(a)}\,da
         &=\mathbb E_\mu[U_r\,\Theta_x U_r\, W],\\
       \|\mathbb E_\mu[W\mid y\ge0]\|_2^2
         &=\mathbb E_\mu[W\,\Theta_y W]=J .                          \tag{3}
 \end{aligned}
$$
确实末项将 $W$ 展开，$f_a\Theta_y f_c$ 的 $\mathcal A$ 条件均值正是 $p(a,c\mid\mathcal A)$。对正函数可先截断再单调取极限，由 (1) 也有 $\mathbb E_\mu W\le\sqrt J$，故第一行的带号积分存在。$W$ 是 $y\le-h$ 的函数，而 $U_r\,\Theta_xU_r$ 只读 $y>0$，故按 $y=0$ 真平面分离，(2)、(3) 给
$$
          \mathbb E_\mu\int \frac{|u_a|^2}{\pi(a)}\,da
                           \lesssim_m M^2 (r/h)^{4m}\sqrt J .       \tag{4}
$$

## 换回报告自己的密度

写 $\mathcal G=\mathcal A\vee\sigma(O_i:i\in B)$，这里只给第一份报告。$\|\mathbb E[U_r\mid\mathcal G]\|_2^2$ 为 (4) 左侧把分母换成 $p_a$。令 $t=(h/r)^{200}$。在 $p_a\ge\pi(a)/t$ 上至多付 (4) 的 $t$ 倍。其余部分在真实报告律下的概率至多 $1/t$，按四阶范数估计，得
$$
      \|\mathbb E[U_r\mid\mathcal G]\|_2^2
         \lesssim_m M^2\left[t(r/h)^{4m}\sqrt J
                                  +t^{-1/2}(h/r)^{2\rho}\right].
$$
由 $h/r\gtrsim z^{-(\theta-\kappa)}$，预取 $4m>280+\alpha/(2(\theta-\kappa))$，此式至多为 $C_m M^2(r/h)^{80}$。此后缩小 $c_1$ 不改变 $C_m$。与 (2) 第一式按 $9/10,1/10$ 插值，逐级从 $l$ 减半求和，得
$$
         \|\mathbb E[q_j-A_{j,l}\mid\mathcal G]\|_{40/19}
                          \lesssim_m M (l/h)^{35}.                  \tag{5}
$$
$35<36-\rho/10$ 即足够。这一步先分解至每个小半径，故小似然比部分的估计没有无界的 $R$ 次幂。

## 删边与空带

沿用[两坐标激活次序](corner.md#激活次序和时钟)，作两处调整。

* 在每级每个二进方块的两条低侧边各删去开头 $2h$ 个位置。只测量保留下来的 $I_*$，空时段仍可保留。各档删除比例之和至多 $C c_0\sum_z z^\kappa$，预先选 $c_0$ 足够小，$|I_*|\gtrsim n$。测量母盒可固定为坐标长方体 $I$，其第一坐标下端到磁窗的间距至少 $c_*R$，再要求 $4c_0<c_*$。
* 目标 $j$ 的子方块 $J_0$ 边长为 $zR$，坐标下端为 $u,v$。到开始读 $J_0$ 以前，全部已读点至少满足 $i_1<u$ 或 $i_2<v$。取 $x=i_1-\max(u,\min_{k\in I}k_1-h)$，$y=i_2-(v+h)$。若 $u<\min_{k\in I}k_1$，则所有已读点都满足 $i_2<v$。

在第二条中，若取 $x=i_1-u$，则 $x>0$ 的已读点都满足 $x\ge2h$。这是因为所有同级二进方块的第一坐标低侧同时删去。在 $x$ 的原点改为 $\min_{k\in I}k_1-h$ 时，全部测量都满足 $x\ge h$。因此 $x>0$ 的已读点在 $x\ge h$，同时 $i_2<v$，故 $y\le-h$。此时 $j_2$ 在新坐标中仍至少为 $h$。第一坐标同样有 $j_1\ge h$，且磁窗全部在 $x\le0$。故已读点中 $x>0$ 的部分可用一座 (1) 中的长方体 $B$ 覆盖。若无此类点，可用空报告，$J=1$。对 $z=1$ 以上的固定有限档，$h,l$ 按 $z=1$ 取。

## 用确定报告控制可预测时钟

取[原时钟 (4)](corner.md#激活次序和时钟)，将活跃点限于 $I_*$，取 $\tau\le\tau_0/2$。用 $\mathcal F_*$ 表一个较早兄弟块测完时的全部报告历史。对每个所涉目标 $j$，$\mathcal F_*$ 可以由 $\mathcal G$ 加独立种子生成。确实对 $x\le0$ 直接知道真自旋。对 $x>0$，给每个确定报告另加独立标准布朗桥，得到一段
$$
                  dD_k=\lambda_0 q_k\,ds+\sqrt{\lambda_0}\,dW_k,
                                   \qquad \lambda_0=\tau_0/Y ,
$$
终值为 $\sqrt{\lambda_0}O_k$。以新的独立布朗运动 $W_k'$，按原时钟将实际报告增量改写为
$$
           \frac{\lambda_k}{\lambda_0}\,dD_k+
                   \sqrt{\lambda_k(1-\lambda_k/\lambda_0)}\,dW_k'.
$$
它有原来的条件漂移和二次变差，异坐标互变差为零，故给出原报告律。给定原图后可用布朗运动的鞅刻画；在固定有限位置表上，活跃时的速率有正下界，系数为当前报告与累计剂量的局部 Lipschitz 函数，按时段可解。这里的模拟只用于比较联合律，实际时钟没有使用新增资料。

写 $V=q_j-A_{j,l}$。给定 $\mathcal G$ 和开关 $P,Q$ 后，开关先验相对零场的权只读 $x\le0$ 的自旋。因此由 (5)、独立种子和开关自旋边缘密度的二十阶界，
$$
      \|\mathbb E_\nu[V\mid\mathcal F_*,P,Q]\|_2^2
        \lesssim_m M^2(l/h)^{70}
        \lesssim_m b^2(c_1/c_0)^{70} z^4 .                           \tag{6}
$$
末步使用 $70(\theta-\kappa)-2(1+\kappa)\rho>4$。

这里 (6) 只控制报告末值，不把这份末值当作时段开始前的原图读数。对 $T=P$ 或 $Q$，写该兄弟块时段内 $X_s=\widehat V_s,\ Z_s=\widehat T_s,\ U_s=\widehat{TV}_s$。三者都是鞅。因
$$
         K_{T V k}=c_{TV,k}-Z_s c_{V,k}-X_s c_{T,k},
$$
该段的 $\mathbb E_\nu\int\sum_k\lambda_k |K_{T V k}|^2 ds$ 至多为
$$
      3\mathbb E_\nu\left([U]_{\rm seg}+[X]_{\rm seg}
                                  +\int_{\rm seg}|X_s|^2\,d[Z]_s\right)
                       \lesssim \|\mathbb E_\nu[V\mid\mathcal F_*,P,Q]\|_2^2 .
$$
前两项由末值控制，后一项按[二阶替换的停时论证](corner.md#只需二阶的替换)，任一停时条件下剩余的 $[Z]$ 增量均值至多一即可。这里没有使用该段时钟给的额外小因子。

按目标及兄弟块求和，(6) 的总费用至多 $C_m Y(c_1/c_0)^{70}$。取 $c_1$ 足够小使这一项在除以 $Y$ 后小于收回两开关所需常数。对 $A_{j,l}$ 本身仍用[整柱并估计](corner.md#一条整柱并上的积分)到该文 (8)，删去部分位置不增点数、先验行和及支撑绝对权上界。$l=0$ 的档直接保留 $A_{j,0}=q_j$。这些项合计为 $C_{m,c_1}\tau Y$，这时再取固定 $\tau$ 充分小。最后按[收回两枚开关](corner.md#收回两枚开关)，仍有正比例的被测目标保留两份响应，得到 $\liminf D>0$。
