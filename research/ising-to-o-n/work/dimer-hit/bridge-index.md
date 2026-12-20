# 两条跨割键与一个端点的球谐展开

以下均为有限图，$N\ge2$ 是整数，零场自旋为均匀单位球面先验，耦合非负。允许删边，内图的大小和树宽不限。写 $C_{ij}=s_i\cdot s_j$，$X_i=e\cdot s_i$，其中 $e$ 是固定单位向量。两条结论分别利用球谐展开中的同一次数和次数之间的比较。

## 两条跨割键

将图分为两侧，跨割只用两对点 $ab,cd$，其中 $a,c$ 在第一侧，$b,d$ 在第二侧。允许 $a=c$ 或 $b=d$。令 $u,v$ 是这两条键的强度，$Z$ 是包括两侧内部权的配分函数。则
$$
 \boxed{\quad Q(u,v)=ZZ_{uv}-Z_u Z_v
       \quad\text{在全部边强的原点展开中逐系数非负。}\quad}                  \tag{1}
$$
特别 $\operatorname{Cov}(C_{ab},C_{cd})\ge0$。可取第一侧为一个顶点，得到根只有这两条耦合时的共端点结论。允许在两对点间已有任意多条平行边。系数结论说明，即使把其余内部边的重数和两对点上所有普通副本的数目都固定，[两个负号的积分](parity.md)仍非负。

### 球谐的一元公式

令 $\mathcal Y_\ell$ 为 $\ell$ 次实球谐空间，$d_\ell$ 为其维数。均匀概率下的再生核为 $d_\ell P_\ell(s\cdot t)$，$P_\ell(1)=1$。由正交基的求和公式和 Cauchy–Schwarz，$|P_\ell|\le1$。置
$$
 D_n=N(N+2)\cdots(N+2n-2),\quad D_0=1,\qquad
 \phi_\ell(u)=\sum_{p\ge0}
           \frac{u^{\ell+2p}}{2^p p!\,D_{\ell+p}} .
$$
有
$$
 e^{u s\cdot t}=\sum_{\ell\ge0} d_\ell\phi_\ell(u)P_\ell(s\cdot t).
                                                                         \tag{2}
$$
事实上每个 $\ell$ 次球谐由一个对称无迹张量收缩 $s^{\otimes\ell}$ 给出。对 $s$ 积分时，指数中必须至少取 $\ell$ 条腿与张量相配。多出的 $2p$ 条腿互配，得到的特征值正是 $\phi_\ell(u)$。这也可逐多项式次数证明 (2)。在 $s=t$ 和 $u\ge0$ 时系数之和为 $e^u$，故任意有界复盘上绝对一致收敛。

记 $\lambda_\ell=\ell(\ell+N-2)$。上述级数给出
$$
 u^2\phi_\ell''+(N-1)u\phi_\ell'=(u^2+\lambda_\ell)\phi_\ell .
$$
对 $\ell>k$ 置 $W_{\ell k}=\phi_\ell'\phi_k-\phi_\ell\phi_k'$，则
$$
 W_{\ell k}(u)=(\lambda_\ell-\lambda_k)u^{1-N}
       \int_0^u r^{N-3}\phi_\ell(r)\phi_k(r)\,dr .                     \tag{3}
$$
即使 $N=2$，因 $\ell+k\ge1$，右边也在零点可积，积分常数为零。于是 $W_{\ell k}$ 的 Taylor 系数全非负，在 $u>0$ 严格正。

### 跨割后只留同一次数

在第一侧的未归一化积分中记 $b_\ell$ 为 $P_\ell(s_a\cdot s_c)$ 的积分。它对所有内部边强逐系数非负。为看清这一点，用 $\Pi_\ell$ 表示对称无迹张量空间的正交投影，则 $P_\ell(s_a\cdot s_c)$ 正比于
$$
 \langle\Pi_\ell s_a^{\otimes\ell},\Pi_\ell s_c^{\otimes\ell}\rangle ,
$$
比例为正。按普通球面矩的配对逐项积分。任何连接同一束的两条外腿的路径都会取到迹而消失。其余路径在两束之间给一个置换，投影张量完全对称，收缩结果为正的投影秩。普通闭圈给 $N$。若 $a=c$，直接有 $P_\ell(1)=1$。第二侧相应记为 $c_\ell$。

在两条跨边用 (2)。第一侧的两个球谐之间只可能有相同次数，且在该次空间上的双线性式就是 $b_\ell$ 乘标准内积。这也可直接按刚才的配对验证，常数由对正交基求和确定。第二侧同理，故
$$
 Z=\sum_{\ell\ge0}d_\ell b_\ell c_\ell\phi_\ell(u)\phi_\ell(v).
$$
记 $a_\ell=d_\ell b_\ell c_\ell$，合并互换 $\ell,k$ 的两项，
$$
 Q=\sum_{\ell>k}a_\ell a_k W_{\ell k}(u)W_{\ell k}(v).
$$
这证明 (1)。在两侧相应端点都由正权路径相连时，允许零长路，$a_0a_1>0$，而 $W_{10}$ 在 $u\ge0$ 严格正，因而协方差严格正。

## 一条任意强度的键与其余整组星边

现在把共同端点固定在 $e$。余图的零场权记为 $d\mu$，可不归一化。给定点 $i$ 及非负权 $F_j$，记
$$
 X_F=\sum_j F_j X_j,\qquad L=\sum_j F_j,\qquad
 Z(u,t)=\int e^{uX_i+tX_F}\,d\mu,\qquad u,t\ge0 .
$$
允许 $F_i>0$。记 $\mathfrak m_N(r)=\phi_0'(r)/\phi_0(r)$。则只需限制整组强度，单条强度 $u$ 可任意大。具体地，
$$
 \boxed{\quad tL\,\mathfrak m_N(tL)\le1
       \quad\Longrightarrow\quad
        \operatorname{Cov}_{u,t}(X_i,X_F)\ge0 .\quad}                 \tag{4}
$$
例如 $tL\le\sqrt N$ 充分，因为 $\phi_0'(r)\le r\phi_0(r)/N$ 逐幂成立。对固定满足条件的 $t$，$ZZ_{ut}-Z_u Z_t$ 关于 $u$ 的 Taylor 系数也全非负。若 $i$ 至 $F$ 的支撑有正权路径且 (4) 中条件严格，则协方差严格正。这与[小总场的逐对结论](cubic/axial.md)的区别在于这里不限制 $u$，另一读数是整组加权和。

### 取出指定数目的开放链

置
$$
 f_\ell(t)=\int P_\ell(e\cdot s_i)\,e^{t X_F}\,d\mu .
$$
由 (2)，$Z(u,t)=\sum_\ell d_\ell\phi_\ell(u)f_\ell(t)$。对每个 $\ell$，存在有限非负测度 $\rho_\ell$ 使
$$
 f_\ell(t)=t^\ell\int Z_p(t)\,d\rho_\ell(p),\qquad
 Z_p(t)=\int \exp\!\left(\sum_{a<b}J_{ab}p_a p_b C_{ab}
                         +t\sum_a p_a F_a X_a\right)\prod_a d\sigma(s_a),
 \quad 0\le p_a\le1 .                                                 \tag{5}
$$
为证 (5)，把球谐写成无迹张量的 $\ell$ 条腿。按[带标号的逐步配对](../continuity/return.md#带标号的球面积分)，依次追踪它们。若任何一条碰上另一条无迹腿，收缩给零。其余每条必须终止于一个场腿，给出一次 $t$，在全部指标上收缩 $e^{\otimes\ell}$ 得 $P_\ell(1)=1$。

具体地，活动腿在 $a$，同点还有 $k$ 条未追踪的无迹腿，取参数 $0<r<1$，将 $p_a$ 乘 $r$。移动到 $b$ 时步骤权为 $J_{ab}p_a p_b r^{N-1+k}dr$，在场腿停止时为 $F_a p_a r^{N-1+k}dr$，两处 $p_a$ 均用更新前的值，后者已取出 $t$。确实，展开指数并按球面矩配对，选中一个边或场副本消去其阶乘中的首因子。去掉这对腿后，所有余下的指数半边都各给一个 $r$。若还有 $d$ 条这样的半边，所需矩比就是 $\int_0^1r^{N-1+k+d}dr$。每个固定重数下追踪必终止，余图重求和恰为 $Z_p(t)$。各步权没有 $t$，总质量有限可由 $t=1$ 且 $Z_p(1)\ge1$ 看出。

### 相邻次数的比

每个 $Z_p$ 零场下的向量 $\sum_j p_jF_j s_j$ 旋转不变，长度至多 $L$。给定长度 $r$，场方向均值为 $r\mathfrak m_N(tr)$。因 $\mathfrak m_N$ 非负且递增，
$$
 0\le tZ_p'(t)\le tL\mathfrak m_N(tL)\,Z_p(t).
$$
于是对每个不恒零的 $f_\ell$ 和 $t>0$，
$$
             \ell\le t f_\ell'(t)/f_\ell(t)\le\ell+tL\mathfrak m_N(tL).
                                                                         \tag{6}
$$
若 $\ell>k$，(4) 的条件使 $f_\ell'f_k-f_\ell f_k'\ge0$。在 $Q=ZZ_{ut}-Z_u Z_t$ 中合并两种次序得
$$
 Q=\sum_{\ell>k}d_\ell d_k W_{\ell k}(u)
                 \big[f_\ell'(t)f_k(t)-f_\ell(t)f_k'(t)\big].
$$
由 (3) 得 (4) 及逐 $u$ 系数的结论。$t=0$ 取右极限。严格性仍看 $(\ell,k)=(1,0)$，有正权路径时 (5) 的 $\rho_1$ 非零。

若整组强度无界，(6) 本身不能决定相邻次数的比值是否递增。另一个限制是对一般 $F$ 这里未分别判定每一个 $X_j$ 与 $X_i$ 的协方差。两条跨割键的结论则无这两个限制。
