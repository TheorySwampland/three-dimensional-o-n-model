# 给定真整面后远处报告对贴面磁窗的增读

**条件定理，研究推导待复核。** 用[条件协方差算子](covariance.md)的原格、W、H、$X=X_0$、$r,R$ 和归一化。$F$ 为该文 (1) 的固定磁窗多项式，支在 $Q_{C_0 r}^\parallel\times[0,r]$。$Z$ 是在下列区域逐格点独立加读的报告
$$
       Q_{C_1 Rr}\setminus Q_{Rr},\qquad
       Z_j=\sqrt{t_j}s_j+W_j,\qquad 0\le t_j\le R^A/\chi_r ,
$$
$C_1,A$ 固定，$W_j$ 为相互独立且独立于自旋的标准二维高斯。任意独立计划指定精度或删点均可，计划随 $Z$ 给出。则任意 $\epsilon>0$，
$$
     \boxed{\quad
          E|E[F\mid X,Z]-E[F\mid X]|
                             \le C_{\epsilon,F,A,C_1} R^{-9/8+\epsilon}.
          \quad}                                                    \tag{1}
$$
特别对充分大的固定 $p$，任意 $(X,Z)$ 可测的 $B$ 满足
$$
       |E[B(F-E[F\mid X])]|
                    \le C_{\epsilon,F,A,C_1}\|B\|_p R^{-9/8+\epsilon}. \tag{2}
$$
由 (1) 先将 $\epsilon$ 减半，再用任意固定高矩和插值可得 (2)。这两式也允许 $F$ 由 $|z|\le r$ 内的双侧窗组成。按 $z>0,z\le0$ 拆开每腿后，给定 $X$ 和计划两侧独立，条件均值分成两因子，作乘积差，用高矩和插值即可。常数只用磁窗次数、项数及相应界。正文最后另给法向分离时读全部真角的版本。

## 在远报告前临时补盖

只需处理 $0\le z\le r$ 的单个实单项式及固定计划。令
$$
             u=R/(100\log^2 R),\qquad
       \Lambda=Q_{R/16}^\parallel\cap\mathbb Z^2,\qquad
                    F_i=T_{ri}F .
$$
$T$ 为切向格平移，$n=|\Lambda|\asymp R^2$，以下只需充分大的 $R$。按[选盖 (7)](covariance.md#选择一张硬角盖)，在 $ur\le t\le2ur$ 选一层上半径 $Rr/2$ 的真角方片 $Y_t$。以 $U_i$ 表 $F_i/R^\delta$ 的有界截断。给定 $X$ 的条件互信息有
$$
                        a=I(U:Y_t\mid X)\le C R^{-1}\log^6 R .
$$
用[加读的条件代价 (6)](covariance.md#加读的条件代价)第二行和[算子界 (2)](covariance.md#磁窗阵列)。截断向量的算子界可直接由原向量界除以 $R^{2\delta}$ 再加任意快降误差。因而任意小 $\epsilon'>0$，
$$
 \begin{aligned}
  E\left(\sum_{i\in\Lambda}
      |E[U_i\mid X,Y_t]-E[U_i\mid X]|^2\right)^{1/2}
    &\le C_{\epsilon'} R^{3/8+\epsilon'} a^{1/2}+C R^{1/2}a^{2/3}\\
    &\le C_{\epsilon'} R^{2\epsilon'}(R^{-1/8}+R^{-1/6}).
 \end{aligned}                                                       \tag{3}
$$
取同高度的较小同心盖 $Y$，半径 $Rr/4$。每个 $T_{ri}Y$ 都包含在 $Y_t$ 中，故由条件 Jensen 和整面切向平移不变性，
$$
 \begin{aligned}
 n E|E[F\mid X,Y]-E[F\mid X]|
     &\le\sum_{i\in\Lambda} E|E[F_i\mid X,Y_t]-E[F_i\mid X]|\\
     &\le C_{\epsilon'} \sqrt n R^{\delta+2\epsilon'} R^{-1/8}
                                     +O(R^{-\infty}).
 \end{aligned}
$$
取 $\delta+2\epsilon'<\epsilon$，得到 (1) 对临时真角盖成立。这里必须先对向量取模再作期望。如果只取各坐标的均方差再求和，[条件代价 (6)](covariance.md#加读的条件代价)第一行不能给出严格超过一的幂。

## 盖内不再看见白报告

把 $X,Y$ 当作已给真角。在离开切向半径 $Rr/8$ 以前，从窗到任一 $Z$ 端点避开 $X,Y$ 的普通桥必留在上下两面之间。取该半径处的夹层侧框作截面，其距端点和硬角边沿均为 $\gtrsim Rr$。由[条件协方差证明 (9)](covariance.md#夹层与远端两项)的同一计算，回避质量至多 $C(1+R/u)^3 g_{\lceil2ur\rceil}^2 e^{-cR/u}$，这是 $g_r^2 O(R^{-\infty})$。

把 $Z$ 的精度乘 $\lambda\in[0,1]$ 后给出的表记作 $Z_\lambda$，记 $\mathcal G=(X,Y,Z_\lambda)$。对窗的任意有界线性组合 $H=\sum h_y\cdot s_y$，令 $M_v=E[e^{vH}\mid\mathcal G]$，$P_v$ 为以 $e^{vH}$ 增权的概率，$0\le v\le1$。按[实指数条件比较 (2) 的证明](../separated/aperture.md#条件比较中的桥)，对每个远端点 $j$ 有
$$
       C_j(v)=\operatorname{Cov}_v(H,s_j\mid\mathcal G),\qquad
                E_v|C_j(v)|\le g_r O(R^{-\infty}).                 \tag{4}
$$
这是该证明中在真实倾斜记录下先作平均的一步，保留 $P_v$ 后再插值。确实两根普通桥在给定真角后必须回避两面，给定白报告的折扣可丢弃，窗绝对权和至多 $C/g_r$。若 $j$ 已给真角，协方差为零。

控制 (4) 的高矩。令 $\rho_j$ 为 $j$ 到已给真角的距离截到 $[1,r]$，$w_j=r/\rho_j$。固定 $\Delta<\nu<3/4$，则对任意固定 $p\ge2$，
$$
              \|C_j(v)\|_{L^p(P_v)}
                        \le C_p R^{C_A}g_r w_j^\nu .
$$
确实先给出 $j$ 周围半径 $l_j=\max\{1,\lfloor\rho_j R^{-D}\rfloor\}$ 的开格盒外全部真角。增权 $e^{vH}$ 在盒外。取 $D$ 充分大，由正规变化，当 $l_j>1$ 时逐点精度乘 $\chi_{l_j}$ 有固定上界。由[真实联合报告的单根高矩 (4)](../witten/lattice.md#模型与位置)，在 $P_v$ 下给定外角及报告的 $s_j$ 预测在每阶至多为 $C_p g_{l_j}$。$l_j=1$ 时用有界性即可。$H$ 已在外侧且各固定阶矩有界。分别对 $H s_j$ 和 $s_j$ 撤去外角，条件 Jensen 及 Hölder 给出协方差的界，因 $g_{l_j}/g_r\lesssim (R^D w_j)^\nu$。

条件密度微分给出
$$
       \operatorname{Cov}(e^H,s_j\mid\mathcal G)
                           = M_1\int_0^1 C_j(v)\,dv .
$$
把右边的二阶积分换到 $P_v$ 时，乘子 $M_1^2 E[e^{vH}]/M_v$ 的任意固定阶矩由 Jensen 和 Wick 一致控制。取 $1/2<\alpha<1/(2\nu)$，先选 $p$ 充分大使 $(1-\alpha)+\alpha/p<1/2$。用 Hölder 对 $|C_j(v)|^{2(1-\alpha)}$ 用 (4)，其余用高矩。得到
$$
     E|\operatorname{Cov}(e^H,s_j\mid\mathcal G)|^2
                        \le g_r^2 w_j^{2\nu\alpha} O(R^{-\infty}).
$$
由 $2\nu\alpha<1$，两张面在盒内的外邻域计数给出 $\sum_{j} w_j^{2\nu\alpha}\le C(Rr)^3$。于是按[高斯报告的条件均值鞅等距](../pressure/covariance.md#各给出对侧的整条路径)，
$$
 \begin{aligned}
 E|E[e^H\mid X,Y,Z]-E[e^H\mid X,Y]|^2
     &=\int_0^1\sum_j t_j E|\operatorname{Cov}(e^H,s_j\mid\mathcal G)|^2\,d\lambda\\
     &=O(R^{-\infty}).
 \end{aligned}                                                       \tag{5}
$$
这里 $g_r^2/\chi_r=r^{-3}$ 正好抵消原格体积。整面可先只取覆盖 $Q_{(2C_1+2)Rr}$ 的方片，再用鞅放开。对各磁窗变量在零处以步长 $R^{-D'}$ 求一次差商，$D'$ 可任意固定，由 Wick 与 Taylor 得 (5) 对 $F$ 仍成立。最后
$$
 E|E[F\mid X,Z]-E[F\mid X]|
                    \le E|E[F\mid X,Y,Z]-E[F\mid X]|
$$
给出 (1)。

## 法向隔开时的全部真角

若 $Z$ 是任意支在 $Q_{C_1Rr}\cap\{z\ge Rr\}$ 的**全真角**记录，(1)、(2) 对[磁窗阵列](covariance.md#磁窗阵列)的全部窗条件成立。这里给出直接的转移证明。

令 $L=\lfloor Rr/2\rfloor$，$k_y(X_L)$ 为给定 $X_L$ 后 $Z$ 的条件密度，$dy$ 取有限表的归一 Haar 乘积。由[反射对角的平方根积分](../entropy/diagonal.md#对角积分如何测量全部原格检验)及 H，
$$
                        \int\|k_y\|_2\,dy\le C_{C_1}.              \tag{6}
$$
只用有界性，不用该文的等号检验。确实两张关于 $L$ 面镜像的表距 $\gtrsim Rr$，按[删边比较](../entropy/nearly.md#原格上的权与代价)其联合密度被常数倍的两份相同删边边缘积支配。在对角线上开方积分即得 (6)，可用固定格距的连续密度版本。

记 $A$ 为整层的一步转移，$P$ 为两维切向动量。由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，整层的 $L^2$ 同构于反射空间，映射为将半空间函数投影到整层，等距且含所有面上柱函数。故可用[联合谱锥](../../ward/flux/cone.md#联合谱的下界)。对整层函数 $k\in L^2$ 置
$$
    V(a)=\big(e^{iRr a\cdot P} A^{L-r} k\big)(X_r)
                   -\big(e^{iRr a\cdot P} A^L k\big)(X_0),
                               \qquad a\in[-1,1]^2 .
$$
对每个固定多重指标 $\alpha$，
$$
 \begin{aligned}
   \|\partial_a^\alpha V(a)\|_2^2
      &=\int |(Rr p)^\alpha|^2 e^{-2(L-r)E}
                                (1-e^{-2rE})\,d\nu_k(E,p)\\
      &\le C_\alpha R^{-1}\|k\|_2^2 .
 \end{aligned}
$$
第一式用整层平稳性与条件投影，第二式用 $|p|\le C E$ 及 $1-e^{-2rE}\le2rE$，$A=0$ 的谱点贡献为零。取一枚在 $[-1/2,1/2]^2$ 上等于一的光滑紧支截断，乘后按边长二作 Fourier 展开。因此对 $i\in\Lambda$，
$$
            V(i/R)=\sum_{j\in\mathbb Z^2} e^{\pi \mathrm i j\cdot i/R} V_j,
                   \qquad \sum_j\|V_j\|_2\le C R^{-1/2}\|k\|_2.    \tag{7}
$$
例如对截断后的函数用四阶分部积分，$V_j$ 是同一概率空间上的复随机变量。

令 $D_i=F_i-E[F_i\mid X]$。在 $k=k_y$ 时 $E[D_i V(i/R)\mid X]$ 是 $F_i$ 与相应平移后的远表在 $y$ 处的条件密度的协方差。所有 $i$ 的绝对值期望相同，记为 $c_y$。各取相应条件协方差的符号 $a_i(X)$。由 (7) 和[算子界 (2)](covariance.md#磁窗阵列)，
$$
 \begin{aligned}
   n c_y
     &\le\sum_j\left\|\sum_i a_i(X)e^{\pi \mathrm i j\cdot i/R}D_i\right\|_2
                         \|V_j\|_2\\
     &\le C_\epsilon\sqrt n R^{3/8+\epsilon}R^{-1/2}\|k_y\|_2.
 \end{aligned}
$$
$V(i/R)$ 在整数平移处为实，这里 $\mathrm i$ 表虚数单位。用 (6) 积分，则 $\int c_y\,dy$ 恰为 (1) 左端，由 $n\asymp R^2$ 得证。全真角若在反向远半空间，正侧的 $F$ 由 $X$ 已经屏蔽。两侧各有法向分离的真角也可由整面条件独立合并。

本文给定的是**整张真面**。若改为半径 $Rr$ 的方片，反射副本失去给定方片后的独立性，(3) 前的算子界及平移平均都需另作证明。只由本文还不能在有公共外框的[相邻板配对](current.md#只用共同外框与本板)中删除外框。
