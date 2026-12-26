# 全段热响应的 Hölder 指数及正质量区的高阶界

**条件定理，研究推导待复核。** 沿用[相关长度换基温](length.md)的假设，$b_R(t)=\beta_\chi-t/T_R$，$0\le t\le L$。记 $P_R(t)=\mathfrak P_R(t,0)$ 为[临界单胞减除的压强](bulk.md)，$G_R(t)$ 为任一固定组平滑紧支磁窗和相位窗在原点处的[实际相位响应](background.md)，阶数任意固定。测磁读数时另用临界磁尺度界 $\Delta_*<1$，磁窗始终用临界磁单位。选
$$
   1<\alpha<\min(2\gamma_*,3/2),\qquad
   y=3-\alpha,\qquad \vartheta=\alpha/y>1/2 ,
$$
$\gamma_*>1/2$ 为临界小接线幂。则对充分大的 $R$，
$$
 \boxed{\quad
       |P_R'(t+u)-P_R'(t)|+|G_R(t+u)-G_R(t)|
                                    \le C_L u^\vartheta
              \quad(0\le t\le t+u\le L).
        \quad}                                                      \tag{1}
$$
在 $M=m_R(t)=R m_{\rm ax}(b_R(t))>0$ 处，令 $w=\min(1,M)$，有
$$
 \boxed{\begin{aligned}
     |P_R^{(j)}(t)|&\le C_L^{j+1}(j!)^{3/2}\,w^{\,3-yj}
                                                       &&(j\ge2),\\
     |G_R^{(j)}(t)|&\le C_L^{j+1}(j!)^{3/2}\,w^{\,\alpha-yj}
                                                       &&(j\ge1).
 \end{aligned}}                                                     \tag{2}
$$
常数允许依赖读数及所选指数。两项结论传至共同子列极限，在 (2) 取 $w=\min(1,\mathfrak m(t))>0$。不对质量为零的点预设 $G_R$ 的导数有极限。

## 体压强的斜率

令 $b=b_R(t)$。用[当温包络 (4)](length.md#改用当温作基准)，$p'_s=p_s$ 于 $s\le R$，更大尺度 $p'_s=p_R(R/s)^\alpha$。记 $c_D^b$ 为当温全格中距指定键中点至多 $D$ 的所有键协方差之和，距离用最大范数，包含同键。记 $q_D^b$ 为起点胞边长 $D$、归一 $1/T'_D$ 的当温能量方差，$q_R$ 无上标仍取临界。

对 $D\ge R$ 有
$$
   \left|\,q_D^b-\frac{3c_D^b}{D^3(p'_D)^2}\right|\le C,\qquad
   \left|\,\frac{3c_D^b}{R^3p_R^2}-q_R\right|
                                    \le C(D/R)^{3-2\alpha}.         \tag{3}
$$
第一式为[跨面求和](pressure.md#全格下界与跨面差)，用当温单标和 (4) 的尺度支配，小于二的上指数即可。第二式在 $D=R$ 由第一式及 $|q_R^b-q_R|\le C$ 得到。后者是[真实均温的局部热表](repeat.md#结论)对单一胞的对数在零取二阶导数。$R$ 到 $D$ 的其余距离层各至多付 $C s^3(p'_s)^2$，由[单标分盒](pair.md#用自由盒一阶范数预测多个标签)即可。因 $3-2\alpha>0$ 求二进和得 (3)。

取 $0<u\le1$，$D=\lceil R u^{-1/y}\rceil$，则 $u T'_D/T_R\asymp1$。将[实际能量的一阶式 (1)](actual.md#当温热标)以 $b$ 为基温、$D$ 为尺度用于 $b'=b-u/T_R$，给
$$
              \left|\bar E_{b'}-\bar E_b+u c_D^b/T_R\right|
                                       \le C p'_D .
$$
此处所用一阶式只需[在真实均温再作一胞改动](repeat.md#结论)的首导。起始温度的单标、尺度及柱条件已由当温包络给出；实改温为减弱，改后温度的周期压强与体压强差仍由临界标准柱上盖。若只用零附近的固定复盘，可将 $D$ 再缩小一个固定倍数，$u$ 不够小时 (1) 直接用有界性。由[归一压强的实际导数](actual.md#体压强的一阶导数)和 (3)，
$$
       |P_R'(t+u)-P_R'(t)|
              \le C\big[(R/D)^\alpha+u(D/R)^{3-2\alpha}\big]
              \le C' u^\vartheta .
$$
此式中 $P_R''$ 若存在，原胞真空减除仍保留，不能用未减除的比热直接估计。

## 局部读数的实轴差

仍从 $b$ 开始。使用[按圈插值](../radial/thermal.md#按圈插值)，这里只在 $R$ 以上按 (4) 改写尺度。将真实温差 $-u/T_R$ 依次截在 $Q_l$，$l$ 从 $C_* R$ 起二进增至 $D\asymp R u^{-1/y}$。$u$ 可取充分小。最后截断误差为 $C(R/D)^\sigma$，任取 $\alpha<\sigma<2\gamma_*$，使用[实际整壳估计 (2)](background.md#结论)。

在 $Q_{2l}\setminus Q_l$ 单独施加 $-\tau/T'_l$，内盒保留真实温差。取固定实区间 $0\le\tau\le A$，其内部含 $u T'_l/T_R$ 并在右侧留固定空隙。记 $F_l(\tau)$ 为响应与 $\tau=0$ 之差。则
$$
         \sup |F_l|\le C(R/l)^\sigma,\qquad
         \sup |F_l^{(n)}|\le C_n(l/R)^K .
$$
第一式仍用实际整壳估计。第二式由[当温起步的局部全纯界](length.md#改用当温作基准)。对磁槽还需说明，这里使用 $v_l^2=X_l^c/l^3$。起始温度的磁二点、自由盒和全正壁的单磁上界、磁 Wick 上界均可增边至临界，故原临界磁单位足以支付[近热对及磁标求和](block.md#恢复任意剂量与磁窗)。磁窗、流窗从 $R$ 改写到 $l$，只需 $K=3k+(1+\lambda)m$，其中 $k,m$ 为磁槽、流槽数，$\max(1/2,d_0-1,\alpha-1)<\lambda<1$ 为流窗的 Hölder 指数。这个代价与热导数阶数 $n$ 无关。

取大固定 $n$ 使 $\sigma'=\sigma-(K+\sigma)/n>\alpha$。同上述按圈插值，用步长 $c_n(R/l)^{(K+\sigma)/n}$ 的单边有限差分，得 $\sup |F_l'|\le C_n(R/l)^{\sigma'}$ 于所需实段。故该圈贡献至多
$$
                       C u(l/R)^{y-\sigma'} .
$$
可先取 $\sigma<y$。二进和至多 $C(R/D)^{\sigma'}$，起始盒只付 $C u$。由此得到 (1)。同样证明允许从 $b$ 开始的任意逐键减弱，幅度不超过 $u/T_R$，各相位插入仍读实际新温度。

## 高阶压强

在 $M>0$ 时取[一枚实际相关长度](length.md#在一枚真实相关长度处留出均匀温带)的 $S=\max(R,\lceil R/M\rceil)$。置 $d=S/R\asymp w^{-1}$，$x=d^y(t'-t)$。在 $|x|\le c_0$ 的统一实段内，逆温为 $b-x/T'_S$，质量乘 $S$ 上下有正界。令
$$
        \widehat P(x)= S^3[P_\infty(b-x/T'_S,0)-P_\infty(b,0)]
                         +3x\bar E_b/p'_S-x^2 q_S^b/2 .
$$
[正质量区的 Gevrey 界](order.md)以本基温作起点适用于 $\widehat P$ 在零的各阶导数。证明中无零盘与实邻域已在[换基温](length.md#改用当温作基准)核对，闭胞和起点胞方差差为 $O(1)$，只剩有界二次项。故 $j\ge3$ 时用
$$
             P_R^{(j)}(t)=d^{yj-3}\widehat P^{(j)}(0)
$$
即得 (2)。$j=2$ 时另加 $d^{2y-3}q_S^b-q_R$，按 (3) 为 $O(d^{2y-3})$，同样足够。

## 高阶局部读数

写 $g(x)=G_R(t+x/d^y)-G_R(t)$。在 $|x|\le c_0/2$ 有
$$
                  |g^{(n)}(x)|\le C^{n+1}(n!)^{3/2}d^K
                                                  \quad(n\ge1).
$$
确实，把原 $R$ 窗当成 $S$ 单位的测试，代价至多 $d^K$。将每窗除以其范数上界后，各窗在 $S$ 单位的一致磁上确界、流 Hölder 范数及支撑满足[带读数的盘内上界 (2)](order.md#带读数的盘内上界)。该证明只需这些范数。若中心改为 $b-x/T'_S$，在 $S$ 尺度内的单标由[当温热标的换基证明](actual.md#从体元测试回到单键壳)给出，也可在固定中心直接比较整段的有限改温商并沿实轴换中心。临界磁单位照旧。$d^K$ 在最后仅还原一次。

选 $\alpha<\alpha_1<\min(2\gamma_*,3/2)$，将 (1) 用于 $\vartheta_1=\alpha_1/(3-\alpha_1)>\vartheta$。因两温度均留在固定升温紧段，有 $\|g\|_\infty\le C d^{-a}$，$a=y\vartheta_1>\alpha$。给 $j\ge1$，令 $n=B j$，整数 $B>1$ 充分大。取
$$
                       h=c\,n^{-1/2}d^{-(K+a)/n}
$$
使 $[-h,h]\subset[-c_0/2,c_0/2]$。$g$ 在零处 $n-1$ 阶 Taylor 多项式与 $g$ 在此段的误差至多 $C^{n+1}(n!)^{1/2}h^n d^K\le C'd^{-a}$，只须 $c$ 充分小。将多项式缩到单位实区间，用 Chebyshev 展开估计单位圆上的模，至多 $C^n d^{-a}$。由 Cauchy，
$$
       |g^{(j)}(0)|\le C^n j! h^{-j}d^{-a}
               \le (C_B)^{j+1}(j!)^{3/2} d^{-a+(K+a)/B}.
$$
取 $B$ 使末幂不超过 $-\alpha$，再乘 $d^{yj}$ 就得 (2)。最后以[压强一阶收敛](actual.md#体压强的一阶导数)、[全段响应收敛](background.md)及[正质量区逐阶收敛](smooth.md#结论)传至极限。
