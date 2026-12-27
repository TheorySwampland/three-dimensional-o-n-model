# 稀疏表上的局部预测，不付整盒体积

**原格推导，待复核。** 对[由远到近的原格揭示](../witten/lattice.md)写出不均匀点精度的充分条件。在[独立稀释的强表](sparse.md)中，此条件只须在各个目标的单位邻域控制，故不再需要按报告范围的体积付费。允许逐点高斯，也允许整块平均。几何可先钉住任意固定个保留块，其余块照原概率独立保留。

## 不均匀精度

三维临界最近邻自由 XY，$g_l=G_\infty(0,l e_1)$，$a_l=\sqrt{g_l}$，$g_0=1$。采用[原格尺度比](kernel.md)，特别
$$
       (t/l)^{q_-}\lesssim g_l/g_t\lesssim(t/l)^{q_+},
                 \qquad 1<q_-\le q_+<3/2 .
$$
半径取整到至少一。考虑固定有限位置上的独立高斯报告
$$
         \sqrt{v_u}\,s_u+N_u,\qquad v_u\ge0.
$$
可以在此基础上作私有处理。对 $z$ 与整数 $l\ge1$ 写
$$
        K(z,l)=\frac1{g_l}
                \sum_{|u-z|_\infty\le l} v_u\, g_{|u-z|_\infty}^2.
$$
取 $k$ 个互异目标 $z_i$，各有半径 $l_i\ge1$，要求
$l_i+l_j\le |z_i-z_j|_\infty$，相邻格点的两个半径若要窄到小于一，下面二点结论直接用有界性。先验只需在这些开盒内给定外部后用原格零场 Gibbs 核。$B_i$ 是目标处模至多一、圆周 Haar 均值为零的实单点函数，$\mathcal Y$ 为报告。对任意固定 $p\ge2$ 有 $\eta_{p,k}>0$，使
$$
 \boxed{\quad
    \sup_{\substack{Q_l^\circ(z)\subset Q_{l_i}^\circ(z_i)
                               \text{ 对某个 }i}} K(z,l)\le \eta_{p,k}
       \quad\Longrightarrow\quad
       \left\|E[\prod_i B_i\mid\mathcal Y]\right\|_p
                                \le C_{p,k}\prod_i a_{l_i}.
       \quad}                                                       \tag{1}
$$
可以预先给出目标开盒外的任意真角，按相应先验生成实际报告。所有范数都在匹配律下。若还有没有列出的远处报告，可先在供证明的全表里加回，再作条件平均。

为核对 (1)，按 $k$ 归纳，每次在较低次数预留 $2p$ 阶，并相应减小本次的门槛。先把所有半径限在一个任意大整数以内，在满足左侧条件的配置上把右端去掉常数后的比值取上确界 $P_k$，它有限。任一小于 $64$ 的半径可按[外权操作 (5)](../witten/lattice.md)及较低次数处理。其余情形取目标 $z_i$，记其它目标乘积为 $F$，$A=\prod_{j\ne i}a_{l_j}$。

为避免单点的末步，先把距 $z_i$ 至多 $32$ 的各报告留到最后。最初只给出距离至少 $l_i/4$ 的报告。按[全正一臂](../column/overlap.md#给定任意外角后的一小盒)，$B_i$ 可先换成模至多 $C a_{l_i}$ 的外部预测，故乘 $F$ 的初始预测范数至多 $C_{p,k}a_{l_i}A$。这里对一般 Haar 中心函数用[共同端角的 Fourier 比较](../locality/orbit.md#有荷二阶空间)，中心点到该壁的第一角谐波至多 $C a_{l_i}$，其后按几何级数衰减；小半径用有界性即可。

再从远到近加入各个余下报告，当前格 $u$ 到 $z_i$ 距离为 $d$。在加入的连续时间中，记当前预测为 $P_t$。按[更新中的换根](../witten/lattice.md#更新中的换根)，有
$$
       \|\operatorname{Cov}_{P_t}(B_i F,s_u)\|_p
                   \le C_{p,k}(1+P_k)\,g_d A .                     \tag{2}
$$
具体对 $d>32$，以未读的半径 $d/4$ 盒把 $B_i$ 换成模至多 $C a_d$ 的代理，代理可只读该盒的边界。将目标移到 $u$，半径可取 $d/4$，新盒在原盒内且避开代理所读的边界。左侧条件自动传给所有这样的子盒，当前报告的部分精度不大于原精度。按外权操作控制联合项，预测之积对 $k\ge2$ 用两份低次的 $2p$ 范数，$k=1$ 则用代理的上确界及 $P_1$。在 $d\le32$ 处，联合项可把 $B_i s_u$ 一起作为其余目标的外权，乘积项保留 $s_u$ 的有界性。此时 $g_d$ 有固定正下界，故仍有 (2)。

每次匹配更新的随机积分系数是 (2) 中的协方差乘 $\sqrt{v_u}$，由[真实创新的估计](../witten/lattice.md#按真实噪声分部积分)，全部增量合成后的范数至多
$$
     C_{p,k}(1+P_k) A
         \left(\sum_{u:\,d\le l_i} v_u g_d^2\right)^{1/2}
             \le C_{p,k}(1+P_k) A\,a_{l_i}\sqrt{\eta_{p,k}} .
$$
和式中 $d=|u-z_i|_\infty$。故可以在取上确界以后吸收 $P_k$ 项，常数不依赖开始的半径上限。

## 实测稀释后的占据

采用边长 $r$ 的不交规则格盒，$R=b r$，$M=g_r/g_R$，$b,r\ge1$ 为整数。给定非负的 $\theta_i,\lambda_i$，令 $A_i$ 是概率 $\theta_i$ 的独立保留位，
$$
             \theta_i\lambda_i^2\le C_0 M/b^3,\qquad
             \lambda_i^2\le C_0/M .
$$
允许预先钉住任意 $k_0$ 个保留位为一。令
$$
       v_u=C_1 A_i\lambda_i^2/(r^3 g_r),\qquad u\in Q_i.
$$
若没有格胞则精度取零。对任何一只预先固定的半径 $3R$ 盒 $P$，有随机量 $T_P\ge1$，具有任意固定阶的一致矩，满足
$$
      \boxed{\qquad
            K(z,l)\le C T_P(l/R)^{q_-},
                         \qquad z\in P,\quad 1\le l\le R .
             \qquad}                                                \tag{3}
$$
这里只需要 $T_P$ 的矩对每个固定位置一致，不在全格同时取上确界。

把 $Z_i=M A_i\lambda_i^2/C_0$ 置于相应微格中心。则 $0\le Z_i\le1$，除固定保留者外，$E Z_i\le \mu=M^2/b^3\lesssim b^{-(3-2q_+)}$。对于微格指标半径为 $D$ 的二进盒，$1\le D\le 8b$，中心在 $P$ 的有界倍放大内，可用同一随机量做到
$$
                  \sum_{i\text{ 在该盒}} Z_i
                            \le T_P(\mu D^3+D).                     \tag{4}
$$
确实，固定保留者可最后给 $T_P$ 加 $k_0$。其余项是独立的 $[0,1]$ 变量，各盒总均值至多 $C\mu D^3$。若 $D\le b^\epsilon$，$\epsilon>0$ 足够小，均值至多 $C b^{-\epsilon}$。对大 $t$，指数 Markov 给超过 $tD$ 的概率至多 $(e C b^{-\epsilon}/(tD))^{tD}$，因为 $E e^{a Z_i}\le1+ (e^a-1)E Z_i$。若 $D>b^\epsilon$，取 $a=1$ 即得超过 $t(\mu D^3+D)$ 的概率至多 $e^{-c t b^\epsilon}$。两段对 $O(b^3\log(2b))$ 个盒取并，大 $t$ 时均为至多 $C'e^{-c't}$，$b$ 有界时直接调整常数。故 $T_P$ 可取有统一指数尾。

验证 (3)。距离 $d\le u=\min(l,r)$ 的部分不必用投币，上界为
$$
       C\frac{u^3 g_u^2}{M r^3 g_r g_l}.
$$
用 $2q_+<3$ 对 $d$ 求和。若 $l\le r$，此量至多 $C(l/r)^{3-q_+}/M\lesssim(l/R)^{q_-}$；若 $l\ge r$，它是 $O(g_R/g_l)$。对于剩余的距离，按 $d\asymp rD$ 依次使用 (4)。贡献至多
$$
 \begin{aligned}
      C T_P\sum_{D\lesssim l/r}
         \frac{(\mu D^3+D)g_{rD}^2}{M g_r g_l}
       &\lesssim T_P
          \left[\frac{l^3g_l}{R^3 g_R}
              +\frac{g_R}{g_l}\sum_{D\ge1} D^{1-2q_-}\right]\\
       &\lesssim T_P(l/R)^{q_-}.
 \end{aligned}
$$
两处都是二进和。第一项使用 $2q_+<3$，第二项只要 $2q_->1$。这就证明了 (3)。

## 无体积权的后验

给定上述掩膜后的点精度至多 $v_u$，也允许按块给[有号线性平均](sparse.md#参数)及私有处理。确实每块的线性算子范数平方至多 $C A_i\lambda_i^2/(r^3 g_r)$，可由相应点白表作收缩再补独立噪声；此处 $A_i$ 指保留位，磁单位用 $a_r$ 或其可比量。对 (1) 中的目标，现取 $1\le l_i\le R$。采用先验与数据匹配的范数，连同独立掩膜一起平均，则**不管总报告范围多大**，
$$
             \left\| E[\textstyle\prod_i B_i\mid\mathcal Y,
                                   \text{掩膜}]\right\|_p
                              \le C_{p,k,k_0}\prod_i a_{l_i}.       \tag{5}
$$
将各目标中心的半径 $3R$ 盒代入 (3)，以 $T$ 为这 $k$ 份 $T_P$ 的最大值。按几何先把半径缩至
$\max(1,\lfloor c_{p,k} l_i T^{-1/q_-}\rfloor)$。缩小后大于一的半径可使 (1) 的门槛同时成立。取到一的目标可按有界外权处理，若有这些目标，按 (1) 之前的同一归纳取足够小门槛即可。尺度比较只付 $T$ 的固定次幂，按其矩界即得 (5)。

特别在完整自由图上取两点。有 $G_\infty(x,y)\lesssim g_{1\vee |x-y|_\infty}$，以下记 $G_d=g_{1\vee |x-y|_\infty}$。两端各取 $R$ 与距离的固定小倍数中较小者，重合及最近点用有界性，即得
$$
       \|E[s_x^a s_y^c\mid\mathcal Y,\text{掩膜}]\|_p
              \le C_{p,k_0}(G_d+g_R),\qquad a,c\in\{1,2\}.          \tag{6}
$$
只给第一色时令 $\Gamma_{xy}$ 为 (6) 内的横色二点预测。由[非负性](marked.md#相对密度解释)，$\|\Gamma_{xy}\|_1\le C G_d$。与固定大阶插值得任意 $0<\epsilon<1$ 的
$$
                E\Gamma_{xy}^2\le C_{\epsilon,k_0}
                    G_d^{1-\epsilon}(G_d+g_R)^{1+\epsilon}.         \tag{7}
$$
(5)–(7) 均允许按目标的位置预先钉住固定个保留位。(6)–(7) 也适用于无限报告，由固定有限子表、条件期望的鞅收敛及 Fatou 即得。没有把 (7) 在远区恢复成 $O(G_d^2)$。

## 单位盒的平方和

在边长至多 $R/4$ 的预定盒 $J$ 中再给非负点权 $w_x$，只要求与报告精度相同的 (3)，例如 $w_x\le C v_x$，或者用另一张同类掩膜。掩膜之间可以相关，只须联合几何先于自旋及报告独立选定。令
$$
          \mathcal S_J=
               \left(\sum_{x,y\in J} w_x w_y\Gamma_{xy}^2\right)^{1/2}.
$$
对每个固定 $p\ge2$，
$$
                   \boxed{\quad\|\mathcal S_J\|_p\le C_p.\quad}    \tag{8}
$$
事实上以 $T$ 为含 $J$ 的邻域中两种精度在 (3) 的公共上盖，给定几何后 (6) 的证明给
$\|\Gamma_{xy}\|_{p\mid\text{几何}}\le C_p T^{C_p}G_d$
于 $J$ 内。由 (3)，
$$
             \sum_{y\in J} w_y G_d^2\le C T g_R,\qquad
             \sum_{x\in J}w_x\le C T/g_R .
$$
后一式用 $G_d\gtrsim g_R$。于是由 Minkowski，给定几何后 $\mathcal S_J$ 的 $p$ 范数只付 $T$ 的固定次幂，平均即得 (8)。该证明也可用任意两色及任意允许的远端资料，只要局部先验条件保持。

若 $J$ 的边长至多 $\delta R$，$1/R\le\delta\le1/4$，同一算法把最后一段中的 $R$ 换成 $l=\lceil\delta R\rceil$，两份和式都多得 $\delta^{q_-}$，故
$$
                         \|\mathcal S_J\|_p\le C_p\,\delta^{q_-}.   \tag{9}
$$
例如在[单色给定后的实稳定性](../column/stable.md)所列逐点纵向报告条件下，附加横向选择的点精度若满足同一几何上盖，小盒内相应的 Hilbert–Schmidt 门槛可用 (9) 的任一固定矩阶检测。该结论不对所有纵向输出逐个断言。若在纵向一开始给出稠密的无噪真值，(3) 的精度条件一般失效。
