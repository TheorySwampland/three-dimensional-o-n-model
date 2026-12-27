# 早段在物理终点和较晚标记周围留下完整格盒

**研究推导，待复核。** 用[任意弱端的一访及有序二访](../frame/restart.md#结论)的三维零场最近邻球面、$N=3,4$、偶周期磁化率端点同温周期热力学极限、W、$3/2<\rho<2$ 的宽二荷纪录、向外幂及有效尺度。保留旧路后的合格图 $q$、任意非负弱端 $W$、体窗 $f$，取 $V_q(W,f)=1$。下面只用一次时间的总质量和固定宏观间距的格点上界，不要求可积纪录。

## 结论

在 $\nu=\mu^q_{W,f}$ 下写 $B$ 为物理终点，$x_t$ 为真实桥在时间 $t$ 的位置，二者均用**格点**。积分时间 $t$ 已除以 $m=s^3 b_s$。$D\Subset\{f>0\}$ 为合格内盒。给 $K,K'\Subset D$，$\delta>0$。用
$$
    E_t(y;M)=\{\text{这条弱桥在 }t\text{ 以前曾访问 }y+Q_M\}
$$
表示真正的步列访问，$Q_M=[-M,M]^3$。取整数 $1\le M\le c_{\delta,K,K'}s$，常数充分小使所用加倍盒在 $D$ 内。则
$$
 \boxed{\begin{split}
  &\int d\nu\int dt\
    \mathbf1_{\{x_t/s\in K,\ B/s\in K',\
          |x_{t,1}-B_1|\ge\delta s\}}\mathbf1_{E_t(B;M)}
                                    \ \lesssim_{\delta,K,K'} M^2g_s,\\
  &\int d\nu\int_{t<u} dt\,du\
    \mathbf1_{\{x_t/s\in K,\ x_u/s\in K',\
          |x_{t,1}-x_{u,1}|\ge\delta s\}}\mathbf1_{E_t(x_u;M)}
                                    \ \lesssim_{\delta,K,K'} M^2g_s .
 \end{split}}                                                       \tag{1}
$$
两式中都只在桥寿命内积分。因而只要 $M^2g_s\to0$，两式都趋零，还可以删去高度差限制。特别可取 $M=\lfloor s^\eta\rfloor$，任意 $\eta<1/2$，由[普通增长](../twoplane/regular.md#结论)的 $g_s\lesssim s^{-1}$ 即得。删去高度差使用[一访和有序二访](../frame/restart.md#结论)的极限对等高集合无质量。先固定 $\delta$，再令它趋零。

于是按第一枚真实时间抽样，在两个相应试验中，以趋于全质量的权重，早段的末图在 $B+Q_M$ 或 $x_u+Q_M$ 完整。早段中也包括已在 $x_t$ 付出的停留，因高度差限制下 $x_t$ 不在所论盒中。给定更早的报告时也可用。例如任意真实停法 $\sigma$ 满足
$$
     \nu\left(B/s\in K',\ E_\sigma(B;M),\
           \int_{t>\sigma}\mathbf1_{\{x_t/s\in K\}}dt\ge a\right)
                      =o(1)\qquad(a>0\text{ 固定}),                 \tag{2}
$$
因为可乘末个积分除以 $a$，再在 (1) 去掉高度差后放开限制。

## 有其它桥时将命中换成时间

有限图上设 $\Pi$ 为固定 $k$ 条指定配对普通桥在同表的测度，所有腿非负。$T_j^l$ 是第 $l$ 条桥在 $j$ 的原始时间。若 $q_j>0$，有
$$
  \boxed{\quad
      \int \mathbf1_{\{T_j^1>0\}}\,d\Pi
          \le (1+\kappa)\left(\frac{\kappa}{\kappa-1}\right)^{k-1}
                    \int \frac{T_j^1}{q_j}\,d\Pi,\qquad \kappa=N/2>1 .
       \quad}                                                       \tag{3}
$$
先读完其它桥，在剩余表上读第一条。由[命中后比例 (7)](../traceaxis/slope.md#同一点的时间分布)，左边恰等于
$$
                  (1+\kappa)\int
                        \frac{T_j^1}{q_j-\sum_{l\ge2}T_j^l}\,d\Pi .
$$
每次只去掉一条对分母的影响。固定其余全部桥，设欲去掉的第 $l$ 条开始前预算为 $p\le D_0$，$D_0$ 是把 $T_j^l$ 从当前分母中去掉以后的值。则
$$
       \frac{1}{D_0-T_j^l}\le
                \frac{1}{D_0}(1-T_j^l/p)^{-1}.
$$
给定其余桥，最后读这条的归一律仅有零和 $\mathrm{Beta}(1,\kappa)$ 两种比例，逆尾矩至多 $\kappa/(\kappa-1)$。故在同一份 $\Pi$ 下可将分母改成 $D_0$ 并付该常数。各条依次换序即可，$T_j^1$ 始终留在已给资料中。零质量项直接略去。这就证明 (3)，不需要给任何已经筛过步列的单桥断言相同的比例律。

## 终点落在近盒

把第一刀固定于 $x$，给定终点 $B=y$。由[真实时间切口](../traceaxis/active.md#普通链的绝对时间)，积分就是两条桥 $(W,x),(x,y)$ 的共表测度乘 $f_y/m$，其中 $f_y=f(y/s)/(s^3\sqrt{g_s})$。命中要求只放在第一条上。由最近邻，如果到达 $y+Q_M$ 后走到 $x$，必访问 $y+Q_{2M}$ 中至少 $M$ 个不同点。故在此测度下，用 (3) 后可以替换成
$$
                   \frac{C}{M}\sum_{j\in y+Q_{2M}} T_j^1 .
$$
所有这些点在原图 $q$ 上的预算都为一。该替换只用在固定端点、去掉其它筛选后的积分上。

记 $z$ 为两根实际实色的复组合，$V(a,b)=\langle z_a\bar z_b\rangle_q$，
$$
              B_j(a,b)=\tfrac12\langle z_j^2\bar z_a\bar z_b\rangle_q,
                 \qquad K(j,x)=\langle z_j^2\bar z_x^2\rangle_q .
$$
在 $j$ 切开第一条，得到三条指定桥。将 $(x,y)$ 一条给第三实色，用[一对普通腿的剥取](../larger/ordinary.md#背景与普通响应)，费用至多 $V(x,y)B_j(W,x)$。固定高度差有 $V(x,y)\lesssim_\delta g_s$，由[分离角词](../frame/chamber.md#结论)。另有
$$
       \sum_{j,x} B_j(W,x)\lesssim m s^3\sqrt{g_s},
                  \qquad
       \sum_j B_j(W,f)\lesssim m,                                    \tag{4}
$$
这里 $x/s\in K$，$j/s$ 在 $K'$ 的一座固定内紧邻域。用 $f$ 在这些区域有正底及原弱桥的一访总量即可。对每个 $j$，可能的 $y$ 有 $O(M^3)$ 处，故 (1) 第一行的上界为
$$
       \frac{C_\delta M^3 g_s}{M m s^3 \sqrt{g_s}}
                     \sum_{j,x} B_j(W,x)\lesssim_\delta M^2 g_s .
$$

## 在另一枚真实时间回到近盒

第一刀在 $x$，下一刀在 $y$，按次序给出 $(W,x),(x,y),(y,f)$ 三条同表桥，因子为 $1/m^2$。仍按 (3) 和至少 $M$ 个异点换成第一条在 $j$ 的标记。切开后将 $j,y$ 各两根全取正号，$x$ 两根与 $W,f$ 全取负号，故四条指定桥的权至多
$$
                   \langle z_j^2 z_y^2\bar z_x^2\bar z_W\bar z_f\rangle_q .
$$
这一选择保留了两枚邻近的同号真二荷，不能把 $y$ 与 $j$ 用普通短边配掉。按[同一组标签的共同交换 (1)](../../xy-cft/endpoint/groups.md#共同交换)，把 $j$ 两根一起抽出，得上界
$$
       C\big(K(j,x) B_y(W,f)+ B_j(W,x)B_y(x,f)\big)
                             + (j\leftrightarrow y).
$$
在固定高度差下，$K(j,x)\lesssim_\delta b_s^2$ 及 $B_y(x,f)\lesssim_\delta b_s\sqrt{g_s}$，交换 $j,y$ 后相同，均由分离角词和带窗版本给出。第一项用 (4) 得 $C_\delta M^3s^3 b_s^2 m$，第二项至多 $C_\delta M^3 b_s\sqrt{g_s}\,m s^3\sqrt{g_s}$。除以 $M m^2$，用 $b_s\lesssim g_s$，即得 (1) 第二行。以上先在有限图对固定 $s$ 积分，因配对及时间恒等式使用实际平方半径，可按原定次序通过热力学极限和合格报告。
