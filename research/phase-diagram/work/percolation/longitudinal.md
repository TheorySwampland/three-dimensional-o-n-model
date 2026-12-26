# 纵轴绝对值的区域分离与有限周期上的斜轴比较

研究推导，待复核。三维最近邻，固定任意有限 $N\ge2$ 和有序点 $\beta$。写 $m=m_*(\beta)>0$，$X,Y$ 为两根正交分量，
$$
     T_\phi=e_X\sin\phi+e_Y\cos\phi,\qquad
                  q_i=|X_i|,\qquad q_i^{[v]}=(q_i-v)_+ .
$$
用 $\nu$ 表示纵向纯态，即零场磁化 $me_X$ 的平移不变纯态。取大的二次幂 $n$，$L=128n$，真实周期律 $\mu^\phi$ 用边长 $L$、逆温度 $\beta$ 及齐次场 $H T_\phi$，$H=L^{-2+\delta}$，$0<\delta<1/100$ 固定充分小。以下 $D$ 可为任意固定正数。

## 两个结论

一、有 $c,\eta>0$，若 $A,B\subset Q_R$、$\operatorname{dist}_\infty(A,B)\ge R^{1-\eta}$，$F,G$ 为只读各自区域的 $[0,1]$ 值逐点不增 Borel 测试，则
$$
 \boxed{\quad
     \nu[F(q)G(q)]
         \le(1+C_D R^{-c})\nu F(q^{[u]})\,\nu G(q^{[u]})
                  +C_D R^{-D},\qquad u=R^{-3/8}.
       \quad}                                                       \tag{1}
$$

二、固定 $0<\phi_0<\pi/2$，$0<b<1/3$，$\alpha=n^{-b}$。在 $Q_{4n}$ 内任给子图，$P_\gamma(a)$ 表示给定振幅表 $a$、耦合 $\gamma a_i a_j$ 的自由符号 FK 图上任意递增 $[0,1]$ 边测试的期望。写 $D_\gamma=1-P_\gamma$。则
$$
 \boxed{\quad
 \sup_{0\le v\le n^{-1/3}}\nu D_{\beta-2\alpha}(q^{[v]})
       \le (1+C_D n^{-c})\,\mu^{\phi_0} D_{\beta+\alpha}(q)
                                              +C_D n^{-D}.
       \quad}                                                       \tag{2}
$$
两式允许整体平移。改变的耦合只用于抽记录后的符号试验。尤其 (2) 的右边也没有用温度 $\beta+\alpha$ 抽球面自旋。

## 纵轴的条件协方差

沿用[横向绝对值的区域分离](../doubling/record.md)，只需补充[平面条件配对](../doubling/cone.md#单轴递增测试的二阶配对)在读出轴为纵轴时的改动。周期齐次场沿 $X$，任取横轴 $Z$，条件于整个 $(X,Z)$ 平面外的坐标 $\mathcal U$。给定这张表后 $q$ 的正关联由两份符号配分的格条件给出。$X$ 的符号有非负场，$Z$ 的符号无场，后者半径随 $q$ 逐点递减。因此对不增的 $F(q)$，
$$
    \operatorname{Cov}(F,Z_iZ_j\mid\mathcal U)\ge0,\qquad
              \operatorname{Cov}(F,X_i\mid\mathcal U)\le0 .
$$
令 $S=\sum Z_i$，在该平面转动使 $\mathcal R Z_i=X_i$、$\mathcal R X_i=-Z_i$。场强为 $h$ 时，
$$
    h\operatorname{Cov}(F,S^2\mid\mathcal U)
        =\operatorname{Cov}(F,\sum X_i\mid\mathcal U)
                       +\mathbb E(S\mathcal R F\mid\mathcal U).
$$
于是带任意模至多一的 Fourier 权的条件二阶配对仍由 $h^{-1}\mathbb E(|S|\,\sum_i|\partial_i F|\mid\mathcal U)$ 控制。非条件部分仍用[平面外信息的矩 (1)](../doubling/cone.md#真实测试和虚测试)。按[整张表平移 (2)](../doubling/record.md#对整张表平移)先对测试作平均，导数和以区间长度的倒数乘末端测试控制。由此[纵场导数 (6)](../doubling/sprinkle.md#纵场导数)及其后加倍论证都适用于本页的读出轴。

具体取区域分离的 $\epsilon=1/8$、$\epsilon'=1/16$，$\delta$ 取得能容许加倍的场区间。得到 (1) 和以下单域版本，对 $Q_{4n}$ 上不增测试 $F$，
$$
       \nu F(q)
        \le(1+C_D n^{-c})\mu^{\pi/2}F(q^{[n^{-3/8}]})+C_D n^{-D}.
                                                                    \tag{3}
$$
这里周期起点改用 $128n$，固定倍数不影响加倍证明。区域独立近似仍用[正场下两张表的互信息 (5)](../doubling/record.md#在正场下分离两个区域)，它估计的是完整自旋。

## 周期角度导数

任取 $\phi_0<\phi_1<\pi/2$。只在 $[\phi_0,\phi_1]$ 上需要正下界 $a=m\min(\sin\phi_0,\cos\phi_1)>0$。给定全部分量绝对值 $\mathcal A$，对 $Z=X,Y$ 写 $M_i^Z=\mu^\phi(Z_i\mid\mathcal A)$。两套符号条件独立，各有同号场，其强度分别为 $H\sin\phi\,|X_i|$ 及 $H\cos\phi\,|Y_i|$，耦合用原来的 $\beta$。故
$$
         \mu^\phi(X_iY_i\mid\mathcal A)=M_i^X M_i^Y\ge0 .
$$
对任一边长 $l$ 的小立方体 $W$，$1\le l\le C_*\log n$，有常数 $c_0,c_1>0$ 使
$$
       \mu^\phi\exp\left[-c_0 l^{-2}\sum_{j\in W}Z_j\right]
                              \le C e^{-c_1 l}.                     \tag{4}
$$
确实，按[周期零频集中 (4) 与非零频支配 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#一零频的选择)，全图均值小于 $3a/4$ 的概率至多 $C e^{-c H L^3}$，用 $|\sum_W Z_j|\le l^3$ 即可支付。其余情况下，减去全图均值后指数代价至多 $C c_0^2 l$，因小盒的逆 Laplace 能量至多 $C l^5$。取 $c_0$ 充分小。条件 Jensen 允许把 (4) 中的 $Z_j$ 换成 $M_j^Z$，从而
$$
             \mu^\phi\{\max_{j\in W}M_j^Z<c_2\}\le C e^{-c l}
$$
于固定 $c_2>0$。

令 $A_i(K)$ 为 $i+Q_K$ 上处处 $|X_j|,|Y_j|\ge1/4$。取 $\rho=b/4$。给定任意 $D$，可先取固定 $K$ 使
$$
  \mu^\phi\{A_i(K),\ \min(M_i^X,M_i^Y)< n^{-\rho}\}
                                                 \le C_D n^{-D-4}.  \tag{5}
$$
这是[斜轴小值界 (6)–(9)](slant.md#真实正号均值的小值事件)的有限周期版。具体用该处的互离盒链，末端盒半径取 $C_*\log n$。当前的条件正号均值沿各链也可用自由盒符号二点向前传，由非负场下的 Griffiths 及增图。末端用刚才的 (4)，初始 $Q_K$ 只损固定常数。每个中间盒的[逆矩 (1)](../resample/mass.md#结论)一致容许 $H\to0$ 和任意外自旋，故若有 $p$ 条链，各链代价和都至少 $(\rho/2)\log n$ 的概率至多 $n^{-p\rho/160+o(1)}$。这里用逆矩阶 $1/2$、四十组 Hölder。先取足够大的固定 $p$，再取 $C_*$ 充分大。各盒都嵌在周期图内。

令 $B_i=q_i\partial_i P_\gamma(q)$，$\beta/2\le\gamma\le2\beta$。逐点有
$$
       0\le B_i\le C,\qquad
       \sum_i B_i=2\gamma\partial_\gamma P_\gamma,\qquad
          \mu^\phi[\mathbf1_{A_i(K)} B_i]\ge c_K \mu^\phi B_i .
                                                                    \tag{6}
$$
说明最后一项。$B_i$ 是相邻边的测试与开边指标的协方差之和，各系数为 $2J/(1-e^{-2J})$，$J=\gamma q_i q_j$，在固定正紧区间内有界且离零。将窗内振幅从任意正值换成均至少 $1/4$ 的表，每条受影响边的开权 $w=e^{2J}-1$ 至少保留固定倍且始终有界。只改一条边 $f$，对 $e\ne f$ 给定 $\omega_f$ 分解协方差，得到两项条件协方差分别乘 $1-p_f,p_f$，另加两份条件均值增量的积乘 $p_f(1-p_f)$，$p_f=\Pr(\omega_f=1)$。三项由 FK 正关联均非负，条件读数不变，$p_f,1-p_f$ 都至少保留固定倍。$e=f$ 时只需测试的条件均值增量乘 $p_f(1-p_f)$。逐边相乘只损依赖 $K$ 的常数。再用原球面律给定窗外时 $A_i(K)$ 的一致正概率即得 (6)。

共同转动真实自旋，$\partial_\phi X_i=Y_i$，于是
$$
 \frac{d}{d\phi}\mu^\phi P_\gamma(q)
       =\mu^\phi\sum_i B_i\frac{M_i^X M_i^Y}{q_i^2}
       \ge c_K n^{-2\rho}\mu^\phi\partial_\gamma P_\gamma
                                              - C_D n^{-D}.        \tag{7}
$$
这里用 (5)–(6)，振幅为零的集合为零测集，固定图的振幅导数有界。将 $\phi$ 从 $\phi_0$ 增至 $\phi_1$ 时线性地将 $\gamma$ 由 $\beta+\alpha$ 降至 $\beta-3\alpha$，因 $2\rho<b$，损失由 (7) 吸收。继续增至 $\pi/2$ 时保持 $\gamma$ 固定，用非负的精确导数。故
$$
       \mu^{\pi/2}D_{\beta-3\alpha}(q)
                 \le \mu^{\phi_0}D_{\beta+\alpha}(q)+C_D n^{-D}.
                                                                    \tag{8}
$$

## 扣去振幅余量

写 $P(\gamma,t)=\mu^{\pi/2}P_\gamma(q^{[t]})$。当 $0\le t\le 1/4$ 时，
$$
            0\le-\partial_t P(\gamma,t)\le C\partial_\gamma P(\gamma,t).
$$
事实上只需在 $q_i>t$ 时估计振幅导数。若 $q_i<3/4$，将该点移到 $q_i'\ge3/4$，用[单点比较 (2)](../doubling/sprinkle.md#对任意递增边测试的单点比较)及真实单点密度上下界，可补上 $q_i^{[t]}$ 再取平均。齐次公式如 (6)。截断的折点不影响积分。对 $t=v+n^{-3/8}\le 2n^{-1/3}$，升高 $\gamma$ 至多 $\alpha$ 即足够。将 (3) 用于 $D_{\beta-2\alpha}(q^{[v]})$，再用此比较和 (8) 得 (2)。
