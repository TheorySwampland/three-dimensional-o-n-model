# 任意长区间的薄层分区与两种贯穿时间

**原格定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。记全格点积核为 $G$，轴值 $g_s=G(se_1)$。用二进半径，令
$$
 X_s=\sum_{Q_s}G,\qquad a_s=X_s/s^3,\qquad
 b_s=\sqrt{\langle z_0^2\bar z_{se_1}^2\rangle},\qquad
 \Gamma_s=s^3 b_s,\qquad U_s=X_s/s,\qquad V_s=\Gamma_s/s .
$$
$Q_s$ 是最大范数格盒。这里 $U_s,V_s$ 都是把一座格块的时间单位除以板宽。以下把[有权分区](../kelvin/weighted.md)用于两种真实开迹。每种条件只涉及一层上的**平均**，不读终点的停后条件律。

## 结论

令 $R\ge64s$，$g_{2R}\ge\kappa a_R$，其中 $\kappa>0$ 固定。置
$$
 \begin{gathered}
  w_-=R^{-3}\mathbf1_{Q_{R/16}},\qquad
  w_+=R^{-3}\mathbf1_{Re_1+Q_{R/16}},\qquad
  S_s=S=\{x:R/2\le |x|_\infty<R/2+s\},\\
  P(s,R)=\frac1{U_R}\sum_{s\le l\le R} U_l .
 \end{gathered}
$$
这里及下文尺度和与纪录只取二进。对任意 $0<\varepsilon<1$，在任意充分大自由盒中，可只在 $S$ 内删点，所得诱导图 $D$ 满足
$$
 \boxed{\begin{aligned}
       G(w_-,w_+)-G^D(w_-,w_+)&\le \varepsilon a_R ,\\
       \frac{|D\cap S|}{|S|}&\lesssim\frac1{\varepsilon P(s,R)} .
 \end{aligned}}                                                     \tag{1}
$$
常数允许依赖 $\kappa$。第一行还可同时对任何 $0\le w_1,w_2\le R^{-3}\mathbf1_{Q_{2R}}$ 成立。下文只取 $\varepsilon$ 足够小，使 $G^D(w_-,w_+)\asymp_\kappa a_R$。

取这张图上两种各自归一的 $w_-\to w_+$ 贯穿。普通桥用[实际时间](../../non-gaussianity/interior/damping.md) $T(S)$，另一种取[双副本开迹](../../ising-i/trace.md#结论)，以 $N(S)$ 计访问过的不同点数。两种都必穿过整层。以 $\bar V_R=\max_{l\le R}V_l$ 记历史最大值，任意仅作上述删点且满足 (1) 第一行的 $D$ 都有
$$
   \boxed{\quad
     \frac{E_D T(S)}{\Gamma_s}\lesssim_\kappa
                         \frac{|D\cap S|}{|S|}\frac{\bar V_R}{V_s},
       \qquad
     \frac{E_D N(S)}{X_s}\lesssim_\kappa
                         \frac{|D\cap S|}{|S|}\frac{U_R}{U_s}.
     \quad}                                                        \tag{2}
$$
两种期望分别计算，不要求耦合。只要 (1) 第一行成立，(2) 也允许在别处同时删点。

如果普通盒和没有一致超一次历史，即不存在 $p>1$ 及有限 $C$ 使 $X_s/X_R\le C(s/R)^p$，那么有固定 $\kappa,c>0$ 及一列 $s\le r$，$s,R/r\to\infty$，满足
$$
 \begin{gathered}
    g_{2R}\ge\kappa a_R,\qquad
    V_s=\bar V_s\ge c\bar V_R,\qquad U_r\ge c\bar U_R,\qquad P(r,R)\to\infty ,
 \end{gathered}                                                     \tag{3}
$$
其中 $\bar U_R=\max_{l\le R}U_l$。在这列上只在 $S_r$ 内删点，(1) 首行可有 $\varepsilon\to0$，同时在**同一个图**上有
$$
     \boxed{\qquad
      \frac{E_D T(S_s)}{\Gamma_s}+\frac{E_D N(S_r)}{X_r}
                    +\frac{|D\cap S_s|}{|S_s|}+\frac{|D\cap S_r|}{|S_r|}
                       \longrightarrow0 .
     \qquad}                                                       \tag{4}
$$
两种贯穿允许取不同厚度。甚至当普通时间或双副本访问数换成相应的不同点数或实际时间时也一样，后者在双副本中按配对段分配单纯形份额。从而只需在 (3) 的**一类**贯穿上排除 (4) 就可得超一次历史。这里尚未给出这一反向估计。

## 整张薄层的势

将 $S$ 的径向区间向两端各扩 $s$，取所得薄层上的均匀概率 $h$。对任意 $x\in S$，
$$
                  G(x,h)\gtrsim_\kappa R^{-2}\sum_{s\le l\le R}U_l .
                                                                    \tag{5}
$$
首先扩大层含 $x+Q_s$，付出 $U_s/R^2$。对 $2s\le d\le R/16$，选择 $x$ 达到最大模的一个坐标，保留该坐标朝内 $0,\ldots,s-1$ 的改动。在另外两坐标各向内移 $[d,3d/2)$ 中的整数，零坐标任选一侧。所有新点都在扩大层内，两切向上即使越过零也不会超出外沿。不同 $d$ 的取点互不相交，至少有 $c s d^2$ 个点，每点给出 $g_{4d}$ 的下界。最后固定大倍率也有 $g_{2R}\gtrsim_\kappa a_R$。又由[位置比较](../../infrared/scale.md#自由态与两个方向的反射)，
$$
    \sum_{s\le l\le R} X_l/l
          \lesssim U_s+\sum_{s\le d\le R}d^2 g_d
          \lesssim U_s+\sum_{2s\le d\le R/16}d^2 g_{4d}+U_R .
$$
首不等式对每壳求和，末式把边缘几档归入两端。由此得 (5)。

取 $w=R^{-3}\mathbf1_{Q_{2R}}$，负源取 $b=\delta(h+\pi)$，$\pi$ 是 $S$ 上均匀概率。由[有号分区 (2)](../kelvin/bond.md#有号源的最佳分区上界)，在充分大自由盒有分区 $D,E$ 满足
$$
         [G(w,w)-G^D(w,w)]+[G(b,b)-G^E(b,b)]
                         \lesssim \delta a_R .
$$
确实只需 $G(w,b)\lesssim\delta a_R$ 及自由逼近误差足够小。第二项至少为 $\sum_{x\in D} b_x G(x,b)$，按 (5) 至少为 $c\delta^2 a_R P(s,R)\pi(D)$。取 $\delta$ 为 $\varepsilon$ 的充分小倍数，再把 $S$ 外所有点补回 $D$，按 Ginibre 第一项不增。其逐项非负性给全部子窗。下界 $G(w_-,w_+)\gtrsim_\kappa a_R$ 用位置比较。证毕 (1)。也可任取 $\pi$ 再用有限极小极大，得到第一行保持且对每个 $x\in S$ 都有 $\Pr\{x\in D\}\lesssim1/(\varepsilon P(s,R))$ 的随机图。

## 两种时间的上界

在 $x\in D\cap S$，按[一次时间标记 (3)](../../non-gaussianity/interior/damping.md#二点和一访)，普通桥的未归一时间积分为
$\tfrac12 C_D(2x-w_--w_+)$。由 Ginibre 放回全格，再用[两腿同时在远处 (1)](../../large-charge/pointmirror.md)，该量至多 $C a_R b_{R/32}\lesssim a_R\bar V_R/R^2$。双副本开迹未归一单访恰为 $G^D(w_-,x)G^D(w_+,x)\lesssim a_R^2$。对 $D\cap S$ 求和再用两路各自的总质量下界即得 (2)。

普通桥的不同点数由[给定步列的时间下界](packing.md#首个共同好格的计数)或直接用[普通单访恒等式](../../large-charge/twotrail.md#单点次数与访问概率)得到同一上界。双副本可在每个点的全部配对段和一个空位间独立分配参数全为一的 Dirichlet 份额，只计所读开迹的配对段。这时每个访问点的时间至多一，未访问点为零。这些上界不需比较两张图中固定一条步列的权。

## 在整个长区间选取内端

由[两项历史之比 (2)](../drift/ratio.md#任意前两尺度的单向界)取 $\rho=2$，即有
$$
               \frac{\bar V_R}{\bar U_R}\lesssim
                              \frac{\bar V_j}{\bar U_j}
                                   \qquad(j\le R).                  \tag{6}
$$
若 $\bar U_R/U_R$ 无界，先在一列无界比值的右端以后将 $R$ 挪到 $U$ 取得未来最小值的位置。因[绝对增长下界](../growth.md)使 $U_R\to\infty$，此位置存在，挪动只会增大比值。取 $r$ 使 $U_r=\bar U_R$。则 $R/r\to\infty$，$P(r,R)\to\infty$，且 (6) 给 $\bar V_R\lesssim\bar V_r$。

若 $\bar U_R/U_R$ 有界，超一次历史失败时必有 $r,L\to\infty$ 使 $U_{Lr}\le2U_r$。否则有固定二进倍率使 $U$ 每次放大严格超过二倍，按倍率迭代再用 $\bar U_R/U_R$ 有界即可。取 $R$ 为 $Lr$ 以后的未来最小位置。此时 $U_j\asymp U_R$ 对 $r\le j\le R$ 成立，故 $P(r,R)\gtrsim\log(R/r)$，仍有 $\bar V_R\lesssim\bar V_r$。

两种情形里 $U_{2R}\ge U_R$ 给 $X_{2R}-X_R\ge X_R$，由位置比较及轴向对数凸性有 $g_{2R}\gtrsim a_R$。在 $j\le r$ 中取使 $V_j$ 达到最大值的 $s$。则 $P(s,R)\ge P(r,R)$，且 $V_s=\bar V_s\gtrsim\bar V_R$。$s$ 是二荷指数二的纪录，故由[二荷纪录给普通增长 (1)](../../non-gaussianity/twoplane/regular.md#结论)，
$$
             X_l/X_s\lesssim l/s\qquad (l\le s).
$$
所以 $U_s\asymp\bar U_s$，而 $U_s$ 与 $U_r$ 的反向比较不能从 (6) 读出。

取 $\varepsilon=P(r,R)^{-1/2}$。在 (5) 的分区中只用厚度 $r$ 的 $h$，把 $\pi$ 换成 $S_s,S_r$ 两份均匀概率的等权混合。由 $S_s\subseteq S_r$，在同一个 $D$ 中两处相对密度都至多为 $C\varepsilon$，补回 $S_r$ 外全部点以后仍然成立。应用 (2)，普通桥取厚度 $s$，双副本取 $r$，得 (4)。这里也必有 $s\to\infty$，例如普通桥至少访问 $s$ 个不同点，按上文不同点数的同一上界即知 $V_s\to\infty$。

## 无界跌幅时不必删点

若上述 $W_R=\bar U_R/U_R\to\infty$，则对固定 $0<\theta<1$，在原来的全格已有
$$
 \boxed{\qquad
     \frac{E T(S_s)}{\Gamma_s}\lesssim_\theta W_R^{-\theta},
       \qquad \frac{E N(S_r)}{X_r}\lesssim W_R^{-1}.
       \qquad}                                                       \tag{7}
$$
全格的期望可以读作有限盒的上极限。双副本由 (2) 立即得到。对普通桥，另取 $\rho=2+\theta$，写
$$
   A(v)=\max_{l\le v}(l/v)^\theta U_l,\qquad
   B(v)=\max_{l\le v}(l/v)^\theta V_l .
$$
[两项历史之比 (2)](../drift/ratio.md#任意前两尺度的单向界)这一次给 $B(R)/A(R)\lesssim_\theta B(r)/A(r)$。按 $U_r=\bar U_R$，有 $A(r)=\bar U_R$、$B(r)\le V_s$。又 $X_l\le X_R$ 给
$$
          U_l/\bar U_R\le\min(1,R/(l W_R)),\qquad
          A(R)\le\bar U_R W_R^{-\theta}.
$$
于是 $R^2 b_{R/32}\lesssim B(R)\lesssim_\theta V_s W_R^{-\theta}$，代入 (2) 的证明便得 (7)。这里用到的是右端的平滑二荷值，整个过程中无须 $U_s$ 追上 $U_r$。
