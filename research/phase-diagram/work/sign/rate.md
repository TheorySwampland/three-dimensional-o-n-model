# 三分量单轴外图的中心磁化幂界

**研究推导，待复核。** 三维最近邻单位球面，$N=3$，$m_*(\beta)=0$。沿用[任意点集输运](../sampling/sparse.md)中的齐次增压界 $H(t)\le C t^{1+\alpha}$，记 $\theta=\alpha/(1+\alpha)>0$。在 $Q_R=[-R,R]^3\cap\mathbb Z^3$ 内取原格零场作用，外部只要求沿一根轴 $e$ 是[非负场铁磁符号图](../interface/free-axis.md#外符号的条件)。它允许任意闭半球外自旋，也允许给定垂直投影后还有隐藏的外符号。对所得任意概率 $\mu$，有
$$
 \boxed{\qquad 0\le \mu(e\cdot s_0)\le C R^{-\kappa_3},
           \qquad \kappa_3=\frac{\theta^2}{30+2\theta} .\qquad}       \tag{1}
$$
特别地，[接触边比较 (1)](contact.md#结论)中的 $a_e(Q_R,0)$ 可取这个幂界。这加强了[单轴外图的极限识别](hemisphere.md#获得两个前提)中磁化趋零的结论。证明只将参考正边界的单点磁化由平均转到定心，实际图不要求方向对齐或平移不变。

## 正边界与实际方向

先记 $M(R)$ 为全同向外自旋的本模型中心磁化。它满足
$$
                             M(R)\le CR^{-\theta} .                  \tag{2}
$$
事实上取 $D=Q_{\lfloor R/2\rfloor}$。由[两方向块的嵌套](../../../ising-to-o-n/work/center-plane/twoblock.md#正边界的任意聚点)，$D$ 内每点的同向外界磁化都至少是 $M(R)$。对该方向在 $D$ 加场 $t>0$，每点平均磁化乘 $t$ 至多是每点增压。与全格参考 $\pi$ 在 $D$ 的边缘作比较只付 $CR^2$ 的对数密度差，故由[棋盘增压 (3)](../sampling/sparse.md#在指定位置加场)，
$$
                        t M(R)\le C/R+C t^{1+\alpha}.
$$
取 $t=R^{-1/(1+\alpha)}$ 得 (2)。

写 $s_i=X_i e+r_i v_i$，$X_i=e\cdot s_i$，$v_i\in S^1\subset e^\perp$，$x_i=r_i^2=1-X_i^2$。外部记录及混合指标可先给定，实际外部的 $e$ 符号允许继续求和。给定 $X$ 及外部记录后，内区 $v$ 是耦合 $\beta r_i r_j$ 的圆周图，外角已知。用 $m_i$ 表示这张圆周图保持各边强、只把外角全换零时的磁化。

实际 $x$ 的分布被外自旋全在 $e^\perp$ 内同向的三分量图的 $x$ 分布随机支配。这是[长度密度导数](plane.md#有限窗的密度比)在有限盒上的直接应用，符号块给非负场下的自由下界，圆周块给逐荷上界。外邻圆周长度可再提升到一，$r_i m_i$ 对内长度递增。因此对 $i\in Q_{R/2}$，
$$
                           \mu(r_i m_i)\le C R^{-\theta} .           \tag{3}
$$
右边先是同向三分量图的单点磁化，再用嵌套和 (2)。

另一方面，令 $K_{ij}$ 是上述给定 $X$ 的实际圆周图在 $Q_R$ 内的标记核，$G_{ij},g_{ij}$ 分别为其全零角及实际方向二点。由[逐路投影 (3)](sweep.md#给定一部分坐标)及[单可用轴的有限路上界](hemisphere.md#获得两个前提)，
$$
                   \mu(r_i r_j K_{ij})\le\mu(X_i X_j)\le1 .
$$
投影只处理内部路，外邻的半径保留实际值。这里对外部符号混合的上界可直接在完整三分量图上作。每次逐点削弱后 $X_iX_j$ 的均值仍非负，故球面递推的未完成项非负。把[圆周二点亏损 (1)](deficit.md)乘 $r_i r_j$，用 Cauchy 和 (3)，得
$$
         \mu[r_i r_j (G_{ij}-g_{ij})]\le C R^{-\theta/2},
                         \qquad i,j\in Q_{R/2} .                    \tag{4}
$$

## 单点的更新误差

取 $U=Q_L$，$L+1\le R/2$，$n=|U|$。记 $p$ 是 $\mu$ 的 $x_U$ 律，$q$ 是 $U$ 外邻全固定为 $e$ 的三分量图的 $x_U$ 律。相对于乘积先验 $\prod_i dx_i/(2\sqrt{1-x_i})$，仍以 $p,q$ 表示密度。记 $P_i$ 为 $q$ 在点 $i$ 的单点条件平均算子。对取值 $[0,1]$ 且逐坐标不增的测试 $F$，有
$$
                       pF\le p(P_i F)+C R^{-\theta/2}.               \tag{5}
$$

对比[有限窗的两个方向导数](plane.md#有限窗的密度比)。实际图的 $X$ 符号二点不超过 $q$ 的全正外号值，给定外号使用部分接线或全正上界即可。对 $q$ 的圆周块，内边二点是 $U$ 上的自由角值，跨边项为零。它们均不超过给定整份 $X$ 后在 $Q_R$ 上的 $G_{ij}$，跨边处比较的是零与 $r_j G_{ij}$。故
$$
       (-\partial_{x_i}\log(p/q))_+
              \le \frac\beta2\sum_{j\sim i}
                   \mu\left[\frac{r_j}{r_i}(G_{ij}-g_{ij})
                                              \mid x_U\right] .
$$
对每份单点条件分布，$p_i,q_i$ 相对于单点先验的密度都在两个固定正常数之间。因为去掉接触 $i$ 的原作用只改有界的倍数。给定其它坐标，写 $u=p_i/q_i$，则
$$
 \begin{aligned}
       p_i F-q_i F
        &=\int_{a<b}(F(a)-F(b))(u(a)-u(b))\,dq_i(a)dq_i(b)\\
        &\le \int_0^1 q_i([0,t])q_i([t,1])(-u'(t))_+\,dt\\
        &\le C\int x_i(1-x_i)(-\partial_{x_i}\log(p/q))_+\,dp_i .
 \end{aligned}
$$
最后一步用两尾概率之积至多 $C t\sqrt{1-t}$。补回其它坐标并用 (4) 得 (5)。因子 $x_i$ 恰好使积分中不再出现小半径的倒数。

## 参考长度图的扫描

$q$ 满足 FKG 格条件，所以 $P_i$ 保持不增性。以下给出所需的多项式次扫描上界。对 $q$ 有
$$
     \operatorname{Var}_q F
                \le C n\sum_i q\big[ |\partial_{x_i}F|^2 \big] .     \tag{6}
$$
事实上沿隐藏轴 $e$ 在 $U$ 内另加 $1/n$ 的正场，总密度只改有界倍数。对可见平面投影 $z_i=r_i v_i$ 使用[单符号投影的方差式 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/center/transport.md#一非局部势)，在该式取无额外扰动、所有点权 $1/n$。$x_i=|z_i|^2$ 的梯度至多二，撤回附加场即得 (6)。

再有 $|\partial_{x_j}\log q|\le C$，常数不随 $n$ 改变。将 $j$ 点两块方向先积分，其依赖 $x_j$ 的因子为
$$
                I_0(A\sqrt{x_j})\cosh(B\sqrt{1-x_j}),
                      \qquad 0\le A,|B|\le6\beta .
$$
两因子的对数导数在闭区间有界。对其余方向平均仍有同一界。故 $i\ne j$ 时，
$$
 \|\partial_{x_j}P_i F\|_{2,q}
       \le\|\partial_{x_j} F\|_{2,q}+C\|F-P_i F\|_{2,q},
 \qquad \partial_{x_i}P_i F=0,
$$
由微分条件均值而得，额外项是条件协方差。

取任意次序将各点恰更新一次，依次写 $F_0=F$、$F_l=P_{i_l}F_{l-1}$，$P F=F_n$。每一根偏导在其位置被更新时归零。此后用上式，再用 Cauchy，得
$$
      \sum_j\|\partial_{x_j}P F\|_{2,q}^2
         \le Cn^2\sum_l\|F_l-F_{l-1}\|_{2,q}^2
         = C n^2 [\operatorname{Var}_q F-\operatorname{Var}_q(PF)] .
$$
与 (6) 合用即有 $\operatorname{Var}_q(PF)\le(1-c n^{-3})\operatorname{Var}_q F$。先对光滑函数证明，再用 $L^2$ 稠密性和条件期望收缩延拓此结论。

两份 $x_U$ 边缘满足 $p/q\le e^{C n}$，直接固定盒外完整自旋再比较各自条件密度即可。于是取 $k=\lceil C_0 n^4\rceil$，$C_0$ 足够大，得 $|p(P^k F)-qF|\le e^{-n}$。反复用 (5)，对所有上述不增测试，
$$
                     pF\le qF+C n^5 R^{-\theta/2}+e^{-n}.           \tag{7}
$$

## 回到中心

取 $F(x_U)$ 为给定内长度后 $X_0$ 在 $U$ 外邻全取 $e$ 的条件均值。它随 $x$ 不增，实际中心磁化被 $pF$ 上估，而 $qF=M(L)$。由 (2)、(7)，
$$
             \mu X_0\le C[L^{-\theta}+L^{15} R^{-\theta/2}] .
$$
取 $L$ 与 $R^{\theta/(30+2\theta)}$ 同阶即得 (1)。同一证明也给[接触边积](contact.md)的必要增长。若 $\eta\ne\pi$，任一固定轴都存在某个点有正的加权入无穷簇概率，因而 $\widehat\eta_e B(Q_R)\ge c_{\eta,e}R^{\kappa_3}$。
