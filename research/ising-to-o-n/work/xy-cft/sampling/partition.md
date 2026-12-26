# 若干不重叠时段上的实际外幂伸长

**条件定理，研究推导待复核。** 假设 W。采用[完整齐次白报告](continuum.md)及[确定性逆热流](../interior/white.md)。对每一段时间直接用实际雅可比的外幂范数。允许相邻段选不同的四维平面，每一段内部由微分方程传递。为避免截断以外的巨大伸长，在创新流上从末端向前检查，以测试形式的外微分计入截断的误差。

## 必要尾

在 $[-L,L]^3$ 用任意固定振幅 $a>0$ 的完整齐次白报告。可取下列两种实验之一，均以 $S(g)=a\Phi(g)$ 为信号。

* 在[创新流](continuum.md#结论)上，$Y_t=tS+B_t$，$A_t=C_t(Y_t)$，其中 $C$ 是信号的后验协方差。
* 在[确定性逆热流](../interior/white.md#结论)上，从同一份末值反推 $\dot Y_t=m_t(Y_t)$，$A_t=t C_t(Y_t)$。此处 $m_t,C_t$ 按 $tS+Z$ 的报告计算。

在任一种实验上令
$$
 \begin{gathered}
       \partial_t J_{s,t}=A_t J_{s,t},\quad J_{s,s}=I,\qquad
       h_k(s,t)=\log\|\mathop{\bigwedge}\nolimits^k J_{s,t}\|,\\
       Z_{k,N}(r)=
        \max_{r=t_0\le t_1\le\cdots\le t_N=1}
                     \min_{1\le j\le N} h_k(t_{j-1},t_j).
 \end{gathered}
$$
$A_t$ 几乎处处可积且半正定。$J_{s,t}$ 在创新实验里由**固定创新布朗运动**下对起点的微分给出，完整表直接以方程定义。$\Lambda_k$ 表最大 $k$ 个特征值的和。逐路径有
$$
           h_k(0,1)\le N Z_{k,N}(0)
                              \le\int_0^1\Lambda_k(A_t)\,dt .       \tag{1}
$$
若磁场不共形，则有 $c>0$，对 $k=4,5$ 及每个 $\epsilon>0$ 存在 $N_0$，使任意固定 $N\ge N_0$、充分大 $L$ 和 $0\le u\le c L$ 满足
$$
      \boxed{\qquad
          \Pr\{N Z_{k,N}(0)\ge u\}
                         \ge L^{-C_{\epsilon,N}}e^{-(1+\epsilon)u}.
                 \qquad}                                           \tag{2}
$$
即有 $N$ 个内部互不重叠的时段，每一段的真实外幂伸长均至少为 $e^{u/N}$。给定两种实验，概率只用各自的联合律。第二种实验的积分按剂量 $d(t^2)$ 写会有 $1/2$ 的因子。

实际判据也可在给定 $\epsilon$ 后只选一个足够大的 $N$。若对所有足够大的固定 $N$ 都能在某列 $\log L=o(u_L)$、$u_L=o(L)$ 上给出严格的 $1+\epsilon$ 上尾，且余量 $\epsilon$ 与 $N$ 无关，就排除了不共形。以下尚未得到这一上尾。有限稠密表上的版本允许 $N=1$，见 (7)。

## 斜投影和连续性

先取有限维，$A_t$ 可为任意可积实对称半正定矩阵。子段的每个奇异值都不超过较大段的相应奇异值，因为其两端补上的矩阵的最小奇异值至少为一。故 $h_k$ 对区间包含单调。由外幂范数次乘，删掉区间首尾两段时，$h_k$ 至多损失这两段上 $\Lambda_k(A)$ 的积分。对 $Z_{k,N}(r)$ 的任一分割，把每个端点提升到至少 $r'\ge r$，即可得
$$
          0\le Z_{k,N}(r)-Z_{k,N}(r')
                       \le\int_r^{r'}\Lambda_k(A_t)\,dt.             \tag{3}
$$
右端 (1) 直接求和。为证左端，对任意 $v>Z_{k,N}(0)$，每段第一次达到 $h_k=v$ 时截段，从该点再开始，最后一段可不足 $v$。不会出现 $N$ 个已达到 $v$ 的段。故由次乘 $h_k(0,1)\le Nv$。令 $v$ 下降即可，起点换成 $r$ 也成立。

以下 $n>k$，否则补纯噪声方向。令 $A$ 沿可微参数变化，记变分为 $\delta A$。设 $J_{s,t}=U\Sigma V^*$，左右奇异向量为 $u_i,v_i$，奇异值按降序。于 $w\in[s,t]$ 切开写 $J_{s,t}=D B$，即 $D=J_{w,t},B=J_{s,w}$。$h_k$ 的一阶变分由
$$
        \int_s^t \operatorname{Tr}(P_w\delta A_w)\,dw,\qquad
        P_w=\sum_{i\le k}\frac{(Bv_i)(D^*u_i)^*}{\sigma_i}
                                                                    \tag{4}
$$
给出。对固定首 $k$ 个右向量和左向量的体积行列式求导即得，因
$\delta J=\int_s^t D\,\delta A_w B\,dw$。重奇异值处在全部极大向量组上取单侧导数的上界仍适用。确实达到最大体积的两个 $k$ 维子空间可分别取基使之成为相配的奇异向量组。

$P_w$ 是斜投影，补投影为相同求和中 $i>k$ 的部分。由于
$$
           B V\Sigma^{-1}=D^{-1}U,\qquad
              D^*U\Sigma^{-1}=B^{-*}V ,
$$
两边都是收缩矩阵。故 $\|I-P_w\|\le\sigma_{k+1}$，$\|P_w\|\le 2\sigma_{k+1}$。秩为 $k$，得到
$$
       |\delta h_k(s,t)|\le
              2k\,\sigma_{k+1}(J_{s,t})\int_s^t\|\delta A_w\|\,dw.
                                                                    \tag{5}
$$
因 $\sigma_{k+1}\le\exp(h_k/k)$，**负指数** $e^{-h_k/k}$ 关于 $A$ 的时间 $L^1$ 算子距离为二 Lipschitz。确实在两份系数间线性插值并积分 (5)。对分割取极值也保持同一常数，因而
$$
      \boxed{\quad
       |e^{-Z_{k,N}(r;A)/k}-e^{-Z_{k,N}(r;A')/k}|
                            \le 2\int_r^1\|A_w-A'_w\|\,dw .
              \quad}                                               \tag{6}
$$
此外 (5) 中的 $\sigma_{k+1}$ 可一律用 $J_{r,1}$ 的相应奇异值上盖，再对分割求极值。于是 $Z_{k,N}(r)$ 的局部变化率也满足这个上盖乘 $2k$ 和时间一阶变分。此论断可先在两组系数的线段上用 (5)，再让线段缩到一点，不必微分最优的分割时刻。无限维下对几乎处处 Hilbert–Schmidt 且范数可积的 $A$，取递增正交投影逼近，补空间上的 $J$ 置为恒等。积分方程给全部子段算子范数下一致收敛，因此 (1)、(3)、(6) 可直接传递。

## 有限表的目标

取[有限网格表](continuum.md#用任意细的有限表检验)，$M=L/\delta$，$\log M\le c_1 L$。也可只取原有限稠密磁窗且 $M=L$，$L$ 为半径的固定倍。对任意固定 $N\ge1$、任意 $\epsilon'>0$ 和 $0\le u\le c_0L$，有
$$
        \Pr\{N Z_{k,N}(0)\ge u\}
                 \ge c_{\epsilon',N} M^{-D_{\epsilon'}}
                          \exp\{-(1+\epsilon'+\alpha_k/N)u\},
             \qquad \alpha_4=1/4,\quad\alpha_5=0 .                  \tag{7}
$$
$D_{\epsilon'}$ 与 $N$ 无关，$c_0,c_1$ 可与 $\epsilon',N$ 无关。两种实验各自使用以下资料。

* 三形式 $\omega$ 有全空间多项式上界，$\|d\omega\|_{2,\mu_1}\le e^{-c_* L}$，三向量密度 $a_1$ 满足 $|\langle a_1,\omega\rangle_{\mu_1}|\ge c_*>0$。见[高端三形式](../pulse/gaussian.md#结论)及[等距嵌入](continuum.md#用任意细的有限表检验)。
* 取 $\chi:\mathbb R\to[0,1]$ 光滑不增，零以下为一，一以上为零。令 $q_r=\chi(N Z_{k,N}(r)-u)$，$\mathcal E=\{N Z_{k,N}(0)\ge u\}$。所有实际路径的 $J$ 均来自空间微分为 $A$ 的速度场，固定驱动后可从末值反推，$D_{Y_1}Y_w=J_{w,1}^{-1}$ 是收缩。于是沿这种反推，(5)–(6) 给几乎处处的
$$
   |D_{Y_1}q_r|\le C_k N\,
       \min\!\left(e^{(u+1)/(kN)},\sigma_{k+1}(J_{r,1})\right)
          \int_r^1\|\nabla A_w(Y_w)\|\,dw
       \ \mathbf1_{\{u\le N Z_{k,N}(r)\le u+1\}} .                 \tag{8}
$$
这里 $D_{Y_1}$ 固定整条驱动，未对给定末点的路径条件分布求导。第一项由 (6) 及反函数求导，第二项由 (5) 后的局部变化率。各固定驱动上只要求局部 Lipschitz，端点分布有密度时可用弱导数。正向微分中先给起点的密度，再固定未来驱动，流是微分同胚，也适用此事实。

在 (8) 的支撑上，若 $b\le r$ 且 $N Z_{k,N}(b)\le u+2$，有
$$
       \|\mathop{\bigwedge}\nolimits^4 J_{b,1}\|\, |D_{Y_1}q_r|
              \le C N e^{(1+\alpha_k/N)u}
                     \int_r^1\|\nabla A_w(Y_w)\|\,dw\ \mathbf1_{\mathcal E}.
                                                                    \tag{9}
$$
$k=4$ 时用 (1) 的首个不等式及 (8) 的第一项。$k=5$ 时用 (8) 的第二项及 $\sigma_6(J_{r,1})\le\sigma_5(J_{b,1})$，故左侧的伸长因子至多是整个五次外幂的范数。

## 创新实验中的末段截断

先按[有限表的截断](continuum.md#用任意细的有限表检验)令信号有确定的 $M$ 多项式上界。记 $\mu_t$ 为当前报告律。在当前观测滤过下，$Y$ 解
$$
                dY_t=m_t(Y_t)\,dt+dW_t
$$
且 $W$ 是创新布朗运动。$D m_t=C_t$，从 $Y_r$ 起按同一未来 $W$ 的流记为 $\varphi_{r,t}$。各阶速度导数有确定多项式上界。记 $G_{r,t}\eta=E_W\varphi_{r,t}^*\eta$，仅平均未来驱动。由[连续时间恒等式 (2)](analytic.md#两个演化恒等式)，有
$$
   \langle a_t,\eta\rangle_{\mu_t}
       -\langle a_s,G_{s,t}\eta\rangle_{\mu_s}
             =\int_s^t\langle d a_b,dG_{b,t}\eta\rangle_{\mu_b}\,db .
                                                                    \tag{10}
$$
事实上 $G$ 的后退生成元是速度的 Lie 导数加平坦拉普拉斯的一半，正与 $L-C^{[3]}$ 对偶。对紧支光滑 $\eta$ 求导即得。对有界 Lipschitz 的 $\eta$，先截紧再卷积，固定表上的 $J$ 有有限确定上界，原像的边缘律有密度，故值及一次弱导数在积分中收敛。零端用 $\|a_s\|_2+\|d a_s\|_2\le C M^D s^3$ 送极限。

令 $F_r=E_W[q_r\varphi_{r,1}^*\omega]$，$f(r)=\langle a_r,F_r\rangle_{\mu_r}$。有 $f(0)=0$，$f(1)=\langle a_1,\omega\rangle_{\mu_1}$。固定表上 $F_r$ 是有界 Lipschitz 形式，允许暂用依赖于该表的常数。对 $s<t$，先用 (10) 于 $F_t$，再由未来创新的独立性得
$$
 \begin{aligned}
   f(t)-f(s)
       &=\int_s^t\langle d a_b,dG_{b,t}F_t\rangle_{\mu_b}\,db\\
       &\quad +E\!\left[(q_t-q_s)
              \left\langle \mathop{\bigwedge}\nolimits^3 J_{s,1}\,
                                  a_s(Y_s),\omega(Y_1)\right\rangle\right].
 \end{aligned}                                                      \tag{11}
$$
$F_t$ 只截 $[t,1]$，所以在 $G_{b,t}$ 的拉回内可视作同一条路径上的 $q_t$。令 $D$ 为 $\Lambda_k(A)$ 的确定多项式上界，分割时间使 $ND(t-s)\le1$。由 (3)，
$$
       0\le q_t-q_s\le C N D(t-s)\mathbf1_{\mathcal E}.
$$
在 $q_t\ne0$ 时，所有 $s\le b\le t$ 有 $N Z_{k,N}(b)\le u+2$，因此 (11) 末项的三次伸长至多是 $e^{u+2}$。三次不超过四、五次，因所有奇异值至少为一。

在 (11) 的首项中，固定未来驱动后外微分与光滑拉回交换。将 $q_t$ 先沿逆流写为终点函数，外微分的被拉回形式恰为
$$
                 q_t\,d\omega+(D_{Y_1}q_t)\wedge\omega .
$$
第一项只付 $e^{u+2}|d\omega(Y_1)|$，第二项用 (9)。用 (8) 于弱导数合法，因为条件于未来创新后起点 $Y_b$ 仍有密度，拉回的终点也有密度。对所有小时间区间加总，$\|a_s\|_p,\|d a_s\|_p$ 在任意固定 $p$ 有 $M$ 的固定幂上界，见[路径源项 (4)](speed.md#变时钟的公式)。因此对 $p>1$，
$$
      c_*\le C M^{D_*} e^{u-c_* L}
               + C_p N M^{D_p} e^{(1+\alpha_k/N)u}
                                             \Pr(\mathcal E)^{1-1/p}.
                                                                    \tag{12}
$$
这里第一项只用二阶 Cauchy，第二项只在 $\mathcal E$ 上用 Hölder。没有将截断引起的三向量误差继续沿一条未截断的长流向前放大。

取 $c_0,c_1$ 足够小，再取固定 $p$ 充分大，得 (7) 的截后版本，允许预留 $\epsilon'$ 的一半。撤去截断用[同一份信号和真噪声](speed.md#撤去信号截断)比较 $A$，在 $O(e^{-c M^4})$ 的例外以外时间一致误差至多 $e^{-c M^4}$，可在截断前增大固定幂。从 (6) 知在 $u\le c_0 L$ 上，截后 $N Z\ge u+1$ 足以推出原始 $N Z\ge u$。因此将 $c_0$ 略减得到 (7)。

## 确定性逆热流中的截断

此处直接使用未截断的有限表。由[有限表不爆炸及矩](../interior/white.md#有限维时不必截断信号)，流在紧集上光滑，$A,\nabla A$ 及[平移链和源项](../interior/speed.md#截断及平移链) $a_t,c_t$ 沿实际边缘有任意固定阶矩的多项式界。由[确定性演化 (5)–(7)](../interior/speed.md#确定性演化和源项)在移动参数一处的等式，逐末点有
$$
     a_1=H_1 B,\qquad
                   B(Y_1)=\int_0^1
                  \mathop{\bigwedge}\nolimits^4 J_{b,1}\ c_b(Y_b)\,db .
$$
$H_1$ 为 $\mu_1$ 下外微分的伴随。这个等式局部成立，未先假设 $B$ 全域可积。与 $q_0\omega$ 配对，
$$
      \langle a_1,q_0\omega\rangle_{\mu_1}
         =\langle B,q_0d\omega+(D_{Y_1}q_0)\wedge\omega\rangle_{\mu_1}.
$$
可先取紧支截断再放开，因为在 $q_0$ 支撑上全部子段伸长至多是 $e^{u+1}$，且源项可积。$D_{Y_1}q_0$ 的费用用 (8) 和 $J_{0,1}$ 的四次外幂，后者上盖所有 $J_{b,1}$ 的四次伸长。故如 (9) 只付 $C N e^{(1+\alpha_k/N)u}$ 乘导数积分。左侧换回原配对的误差只在 $\mathcal E$ 上。由此仍有 (12) 及 (7)。

## 全表的时段

将两种实验各自与网格 $\delta$ 的有限表比较。[创新报告 (8)](continuum.md#在同一轨道上比较协方差)和[逆热流 (5)](../interior/white.md#反向比较)分别给
$$
      \left\|\int_0^1\|A_t-A_t^E\|\,dt\right\|_p
                                \le C_p L^{B_*}\delta^\eta .
$$
$B_*$ 与 $p$ 无关。由 (6)，若有限表 $N Z^E\ge u+1$，全表 $N Z<u$，则上式中的积分至少为 $c_{k,N}e^{-u/(kN)}$。取 $\epsilon'=\epsilon/4$，$\delta=L^{-P}e^{-\theta u}$。先取 $\theta>0$ 足够小使 $\theta D_{\epsilon'}<\epsilon/4$ 且 $\theta c_0<c_1/2$。再取 $N_0$ 足够大，使 $N\ge N_0$ 时 $\alpha_k/N<\epsilon/4$ 且 $1/(kN)<\eta\theta/2$。上述两事件相交的概率至多
$$
          C_{p,k,N} L^{(B_*-P\eta)p}
                         e^{-(\theta\eta-1/(kN))p u} .
$$
先取固定 $p$ 使指数率大于 $2+\epsilon$ 且 $\eta p>2D_{\epsilon'}$，再取 $P$ 使 $L$ 的幂足够负。有限表 (7) 在 $u+1$ 的下界减去此项仍给 (2)，略减线性区间常数即可。与[完整报告换元](continuum.md#选网格与尾阶)相同，最后可将振幅换成任意正的固定值。

(2) 对 $k=4$ 将[协方差积分](continuum.md#结论)中的瞬时最强方向换成各段的实际传播。它尚未把完整表中的 $N$ 降到一，也没有从若干单时段的无条件尾推出联合上尾。
