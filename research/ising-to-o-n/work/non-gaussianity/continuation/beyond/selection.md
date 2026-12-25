# 选档后的一次平方函数界及小二荷振幅的下界

**研究推导，待复核。** 对[反向随机选档](../further/horizon.md#随机选档与判据)，本文给出以下估计。

* 即使知道档号也携带信息，仍可只按普通桥预测每次的增量平方累加。第 $j$ 次的权为到达该档的条件概率乘其对数修正，不依赖档号本身。只需两次条件化，且不再反复计算从前各次预测的条件平方。这一步对任意反向依次选档成立。
* 对真实格点，在 W、磁链子列和可积二荷纪录条件下，若 $q=b_R/g_R\to0$，放弃空间边、导数及跨行限制后的**最优费用本身**，在前批使用的单位内对每个根一致发散。此结论不通过四点判据倒推，直接由有界剂量的试探函数得到。因此小 $q$ 下不能期待只靠改进选档的概率估计，在这些假设下得到一致的费用上界。
* 即使保留[逐批旋转 (1)](../../elliptic/layer.md#同时控制)的全部正项，小 $q$ 时内盒上任意非负组合的对角平方测试仍有相同障碍。若读满固定确定时间，可以同时逐根精确配平，见 (12)。这限制了只用这些协方差方程和能量上界的路线。

## 反向选择与创新的条件权

在一个过滤概率空间上用 $\pi$ 表示概率，$\mathcal F_0$ 平凡。$Y$ 为 $\mathcal F_J$ 可测的有界实随机变量，$\mathbb E_\pi Y=0$。令
$$
    y_j=\mathbb E_\pi[Y\mid\mathcal F_j],\qquad
    \Delta_j=y_j-y_{j-1}.
$$
在每档有 $\mathcal F_j$ 可测的成功概率 $a_j\in[0,1]$，$a_1=1$。给定全路径独立抽取成功与否，$\tau$ 是最高的成功档。记 $\mathcal A$ 为知道 $\tau$ 和至 $\tau$ 的历史所获信息。定义
$$
     L_{j-1}=\pi(\tau\ge j\mid\mathcal F_{j-1}),\qquad
     \widetilde L_j=\pi(\tau\ge j\mid\mathcal F_j),\qquad
     p_j=\widetilde L_j-L_j=\pi(\tau=j\mid\mathcal F_j).
$$
本文的 $L_{j-1}$ 是**条件**概率。给 $0<\epsilon<1$，令
$$
      w(x)=x(2+\log(1/x))^{1+\epsilon}\quad(0<x\le1),\qquad w(0)=0 .
$$
则有
$$
 \boxed{\quad
      \mathbb E_\pi[\mathbb E_\pi(Y\mid\mathcal A)^2]\le
       C_\epsilon\sum_{j=1}^J
        \mathbb E_\pi[w(L_{j-1}\vee\widetilde L_j)\Delta_j^2].
       \quad}                                                      \tag{1}
$$
$C_\epsilon$ 不依赖档数、过滤或选择规则。也可把 $w$ 换成 $x^\beta$，$0<\beta<1$，常数依赖 $\beta$。若只保留 $j>m$ 的右端，对 $Y-y_m$ 仍有同一上界。故对 $Y$ 本身只需在开平方后加上 $\|y_m\|_2$。

### 两个凸函数

以下省略概率下标，范数和条件均值均在 $\pi$ 下。取任一有界 $\mathcal A$ 测试 $h=h_\tau$，其中 $h_j$ 为 $\mathcal F_j$ 可测。在加入第 $j$ 档前后，未来测试的未归一均值分别为
$$
   R_{j-1}=\mathbb E[h\mathbf1_{\{\tau\ge j\}}\mid\mathcal F_{j-1}],
   \qquad
   \widetilde R_j=\mathbb E[h\mathbf1_{\{\tau\ge j\}}\mid\mathcal F_j]
                          =R_j+p_j h_j .
$$
$R_J=L_J=0$。再令 $b_0=0$、$b_j=(1-a_j)b_{j-1}+a_j h_j$。给定档 $j$ 及以前的历史，若未来没有成功档，则对低档独立种子取均值便是 $b_j$。因此
$$
 \begin{aligned}
     Z_j=\mathbb E[h\mid\mathcal F_j]
       &=R_j+(1-L_j)b_j
         =\widetilde R_j+(1-\widetilde L_j)b_{j-1},\\
     Z_j-Z_{j-1}
       &=\widetilde R_j-R_{j-1}-b_{j-1}(\widetilde L_j-L_{j-1}).
 \end{aligned}                                                       \tag{2}
$$
这两个差均为观测时的鞅差。已有 $\widetilde L_j$ 后作代数更新 $(\widetilde R_j,\widetilde L_j)\mapsto(R_j,L_j)$，不再引入概率。

定义递增凹函数
$$
   A(l)=l(2+\log(1/l))^\epsilon,\quad A(0)=0,\qquad
   G(s)=\int_0^s\left(1+\int_t^1\frac{du}{w(1-u)}\right)dt .
$$
$A'\ge c_\epsilon>0$，$G(0)=0$ 且 $1\le G'\le C_\epsilon$，因为 $1/w$ 在零附近可积。使用
$$
           P(r,l)=r^2/A(l),\qquad Q(b,l)=-b^2 G(1-l).
$$
$P(0,0)=0$，只在 $l=0\Rightarrow r=0$ 的区域取值。两函数相加作势。观测时 $b$ 固定，沿 $(r,l)$ 任一方向 $(v,z)$，
$$
 \begin{aligned}
  d^2 P&=\frac{2}{A}\left(v-\frac{r A'}A z\right)^2
                        -\frac{r^2 A''}{A^2} z^2
         \ge\frac{2 v^2}{A+2(A')^2/(-A'')}
         \ge c_\epsilon\,\frac{v^2}{w(l)},\\
  d^2 Q&=b^2 z^2/w(l).
 \end{aligned}
$$
首行用配方。确实 $-A''\ge\epsilon(2+\log(1/l))^{\epsilon-1}/l$。在两端间积分，用 $w$ 单调及 (2)，观测时势的平均增加量至少为
$$
       c_\epsilon\mathbb E
                    \frac{(Z_j-Z_{j-1})^2}{w(L_{j-1}\vee\widetilde L_j)} .
$$
一阶项条件均值为零。若起点 $l=0$，则两对值同时为零，商取零。末点为零时沿线段取极限。对有界 $h$，沿线段 $|r|\le\|h\|_\infty l$，故所用一阶导数有界。

再看更新造成的势下降。加权 Cauchy 给
$$
   P(R_j+p_j h_j,L_j+p_j)-P(R_j,L_j)
         \le \frac{p_j^2 h_j^2}{A(L_j+p_j)-A(L_j)}
         \le C_\epsilon p_j h_j^2 .
$$
令 $s=1-L_j$，由独立种子有 $p_j=s a_j$。用 $G(s)(1-a_j)\le G(s-p_j)$ 和平方凸性，
$$
    G(s)b_j^2\le G(s-p_j)b_{j-1}^2+C_\epsilon p_j h_j^2 .
$$
所以 $Q$ 的下降也至多为 $C_\epsilon p_j h_j^2$。初值 $P+Q=P(\mathbb E h,1)\ge0$，末值为 $-G(1)b_J^2\le0$。求和即有
$$
    \sum_{j=1}^J \mathbb E
               \frac{(Z_j-Z_{j-1})^2}{w(L_{j-1}\vee\widetilde L_j)}
                  \le C_\epsilon\mathbb E h^2 .
$$
把 $\mathbb E[Yh]$ 按鞅差展开，用一次加权 Cauchy，取 $h=\mathbb E[Y\mid\mathcal A]$ 得 (1)。这里没有要求 $\tau$ 是正向停时。


## 只用每一档的可观测比值

取[有限图选档](../further/horizon.md#随机选档与判据)，$J=K+1$，$a_J=1-\Omega_K$，其它 $a_j$ 同该文。固定根 $i$，$Y$ 为该处的 $Y_i$，$\pi$ 为普通桥律，$\mu$ 为一访律，$u$ 是原单位磁窗在 $i$ 处的权。设
$$
     r_i^0=\mathbb E X_i M,\qquad
     I_i^0=\mathbb E X_i M Z_i Z_f,\qquad
     d_i=I_i^0/r_i^0 .
$$
本节开始无下标的 $\mathbb E$ 指未偏置律。用 $H_j=\widehat r_j/\widehat I_j$，$e_1=1$，
$$
     e_j=\frac{c_j H_j}{1+c_j H_j},\quad
     c_j=u(1/t_{j-1}-1/t_j)\quad(2\le j\le K),\qquad
     c_J=u/t_K,\quad H_J=H .
$$
$S_j=1-L_j$。由[反向递推 (7)](../further/horizon.md#只用单档的普通桥与一访密度比)，有
$$
      \widetilde L_j=1-\frac{S_j}{1+c_jH_j S_j}
                    \le L_j+e_j\qquad(j\ge2).
$$
这也给 $a_j\le e_j$。因此 (1) 右侧的 $L_{j-1}\vee\widetilde L_j$ 可换为下列只用普通桥律的上界
$$
  P_j=\max_{l=j-1,j}
     \mathbb E_\pi\!\left[
           \min\left(1,\sum_{k=j}^{J}e_k\right)\Bigm|\mathcal F_l
                       \right].                                    \tag{3}
$$
确实给定全路径以后，$\Pr(\tau\ge j\mid\mathcal F_J)\le\min(1,\sum_{k\ge j}e_k)$。先截到一再投影可保留多次大比值出现在同一路径时的节省。

在[公共时钟](../further/clock.md#可直接代入选档的精度)上工作。取可积二荷纪录、固定有正底的大窗，$t_j=v(2^{j-1})/(ng)$，$n=R^3$，$g=g_R$。对全格态直接用 (3) 的无穷和，全部 $k\ge2$ 用 $c_k=u(1/t_{k-1}-1/t_k)$，不加真实 $Y$ 档。定义
$$
 \Gamma_i[j]=d_i^{-2}\mathbb E_{\pi_i}[w(P_j)\Delta_j^2],
 \qquad \Gamma_i=\sum_{j\ge1}\Gamma_i[j] .
$$
由 (1) 和选档判据得
$$
 \boxed{\displaystyle
       \frac1n\sum_{i\in D}\frac1{\Gamma_i}\le C_\epsilon\delta,\qquad
       \sum_{j\le m}\Gamma_i[j]\le
       w(1)d_i^{-2}\mathbb E_{\pi_i}y_m^2 .}                        \tag{4}
$$
因为 $u r_i^0\asymp1/n$，且 $D_i u/r_i^0$ 为 (1) 左侧，选档 (2) 的每项至少 $c u r_i^0/\Gamma_i$。次式直接由鞅等距。常数允许依赖模型及固定几何。两个不等式都不使用 W。由[增长剂量 (5)](../further/cost.md#去权及普通桥换律)，次式右边至多 $C e^{C 4^{m-1}}$，也保留该文的尾部必要条件。

取限细节如下。固定 $R$，相对于充分大周期图，普通桥下 $H_j$ 的一阶矩及真实末档的相应矩至多 $C_R$，且 $v(2^{j-1})\ge c_R2^{j-1}$，见[时钟费用 (9)](../further/clock.md#可直接代入选档的精度)。所以 $\mathbb E_\pi P_j\le C_R 2^{-j}$，首档及额外末档也满足这一界。由 $w(x)\le C_\epsilon\sqrt x$ 和预测有界，尾和一致收敛。固定 $j$ 时，(3) 内删去 $k>m$ 的项引起的 $L^1$ 误差至多 $C_R 2^{-m}$，用 $w$ 一致连续即可先去末档再截至有限档。有限档的条件均值在当前桥偏置后验上继续独立布朗增量即得，和时钟费用中 $B_k$ 的传递相同，故热力学极限成立。

另有稍弱但只需边缘统计的版本。对 $\alpha=1-2/p$，$2<p<\infty$，$l_j=\min(1,2\sum_{k\ge j}\mathbb E_\pi e_k)$，
$$
      \Gamma_i[j]\le C_{\epsilon,p}\,
              d_i^{-2}\|\Delta_j\|_{L^p(\pi)}^2 l_j^\alpha .        \tag{5}
$$
由 $w(x)^{1/\alpha}\le C_{\epsilon,p} x$ 及 $\mathbb E_\pi P_j\le l_j$ 即得。和[原来的 (6)](../further/horizon.md#知道档位的选择效应)先对平方根求和再平方相比，这里直接对各平方求和。

## 仅用条件到达概率时的对数障碍

在一般过滤上，(1) 中 $1+\epsilon$ 不能换成 $1$。例子甚至可以满足二进精度和两种偏置律的比值递推，但不是球面图反例。

取 $K=m+1$，$t_j=2^{j-1}$，$u=1$。在 $\pi$ 下从第 $2$ 档起每次抛一枚新的公平硬币，共 $m$ 枚，第一档和额外档不增加信息。令 $E$ 为全正面，$p_*=2^{-m}$。令 $H=A$ 在 $E$ 上，$H=A^{-1}$ 在补集上，$d\mu/d\pi$ 正比于 $1/H$。则 $H_j=1/\mathbb E_\pi[1/H\mid\mathcal F_j]$。固定 $m$ 送 $A\to\infty$ 时，任意 $j<K$ 的条件成功全正面概率至多 $1/2$，所以 $H_j\to0$，$2\le j<K$ 的 $a_j$ 也趋零。补集上 $H_K\to0$，$a_K\to0$。在 $E$ 上额外档的 $a_{K+1}=H/(t_K+H)$ 趋一。因此极限的选档只在 $E$ 上取 $K+1$，在补集上取 $1$。两种到达条件概率及 (3) 对每个 $j=2,\ldots,K$ 的极限分别给出 $E$ 的前后条件概率及其最大值。

记 $p_j^*=\pi(E\mid\mathcal F_j)$，令中心测试
$$
      Y=\sum_{j=2}^K
             \frac{p_j^*-p_{j-1}^*}
                  {p_{j-1}^*(1+\log(1/p_{j-1}^*))} ,
$$
$0/0$ 处取零。各项为鞅差。若此前均为正面且还剩 $r=K-j+1$ 枚，则该项为 $\pm(1+r\log2)^{-1}$。在 $E$ 上 $Y\asymp\log(1+m)$，只知道额外档被选中已使 (1) 左侧的下极限至少为 $c p_*\log^2(1+m)$。对 $w_1(x)=x(2+\log(1/x))$，右侧不含常数的极限至多为
$$
     C \sum_{r=1}^m (2^r p_*)\frac{2^{-r}(1+r)}{(1+r)^2}
                              \le C p_*\log(1+m) .
$$
故无一致常数。若要求 $Y$ 统一有界，可将每个 $Y$ 除以自身最大值，不改变比值。


## 小二荷振幅时，丢弃空间项的代价已经发散

现在取临界零场三维最近邻单位球面，固定有限 $N\ge3$，阈值与全格态同[前批约定](../further/README.md#模型和所求结论)。用[公共时钟](../further/clock.md#在普通桥下保留正确的振幅)的 W、磁链子列、可积二荷纪录及有正底大窗。$D$ 为固定宏观立方盒放大，$n=R^3$，$q=b/g$，$d_i\asymp b/\sqrt g$。下面用 $T=2^{j-1}$ 表一个给定时钟值，$t_j=v(T)/(ng)$ 是原单位精度。写
$$
         \mathcal D_i(K)=\frac{u D_i}{r_i^0 d_i^2}
$$
为前 $K$ 档并加真实终档时[选档 (3)](../further/horizon.md#对接地项和各批的平方同时取对偶)的归一最优常数。在全格态，$r_i,I_i$ 是对全部真实 $Y$ 取条件均值。只需归一最优常数的下界，故也可直接用以下对任意试验函数的上确界定义该量。对每个固定充分大的二进数 $T$，
$$
 \boxed{\quad
   \inf_{i\in D}\inf_{K\ge j}\mathcal D_i(K)
      \ge \frac{c\sqrt T}{1+C q T}-o_T(1).
       \quad}                                                       \tag{6}
$$
这里小量在固定 $T$ 后送 $R\to\infty$。同样下界适用于 (4) 的 $C_\epsilon\Gamma_i$。因此若 $q\to0$，则 $\inf_i\liminf_{K\to\infty}\mathcal D_i(K)\to\infty$。仅仅把反向选档上界做到最优也不能消除这项损失。结论是条件性的，不断言 W 与 $q\to0$ 能同时发生。

### 直接在二次型里检验一档

除以接地项常数，选档最优常数为
$$
 \mathcal D_i(K)=\sup_c
     \frac{\big(\mathbb E_\pi[Y_i c]/d_i\big)^2}
         {\mathbb E_\pi c^2+
           (d_i/u)\sum_{l=1}^K
           \mathbb E_\mu[(t_l-t_{l-1})(c-\mathbb E_\mu[c\mid\mathcal F_l])^2]} .
                                                                    \tag{7}
$$
只取有界 $c$ 已够。用 $c=y_j/d_i$，$y_j=\mathbb E_\pi[Y_i\mid\mathcal F_j]$。前 $j-1$ 项把条件平方误差放大到原二阶矩，后续各项为零。精度差是本档可测，故求和后额外项至多为
$$
         (d_i/u)\mathbb E_\mu[t_{j-1} c^2]
                       \le C q T\,\mathbb E_\mu c^2 .
$$
设 $V_j=\mathbb E_\pi c^2$，则
$$
       \mathcal D_i(K)\ge
                   \frac{V_j^2}{V_j+C qT\,\mathbb E_\mu c^2}.
                                                                    \tag{8}
$$
全格态也可先对固定 $R$ 取周期图，固定档的这个试验仅用有限个坐标的报告。故用 (1)、(3) 得到同一个下界对 $C_\epsilon\Gamma_i$ 成立，传递同 (4)。

事实上在 (7) 的精度和改成任意更细的分割时，这个下界仍可用。若 $v(T)$ 落在某小档中间，把该档信息取为截至档末的全历史。后续各项仍是零，前面的精度只计到该小档开始。因此即使向连续读数过渡，只要不恢复空间边和梯度要求，取全程逐时更新也面对同一问题。

### 小盒上不可省去的线性成分

用[时钟 (4)、(6)、(7)](../further/clock.md#在普通桥下保留正确的振幅)，对固定 $T$，
$$
           V_j=\frac{\mathbb E[m_i^{\rm lin}(T)^2]}{(r_i^0)^2}
                        +o_T(1),\qquad
                 \mathbb E_\mu c^2=V_j+o_T(1).                      \tag{9}
$$
的确原律在 $v(T)$ 处换到 $\pi,\mu$ 所乘的两个密度分别为 $R_i(v(T)),\rho_i(v(T))$，均在所有固定矩下趋一，由高概率不变时钟、总变差及统一高矩得到。$c$ 在原律有全部固定矩，和 $m_i^{\rm lin}(v(T))/r_i^0$ 的差在各固定矩趋零。后者在时钟不变事件上就是确定时间的线性读数，用时间上确界的高矩即可换回。这里 $m_i^{\rm lin}(T)$ 是给定原精度 $T/(ng)$ 时对 $Y_i$ 的普通线性投影。所有误差对根一致。

令 $l=\lfloor R/\sqrt T\rfloor$。从根 $i$ 沿三个适当的正负坐标方向取以 $i$ 为角、每边 $l$ 点的立方体 $B_i\subset D$。只要 $T$ 超过固定常数就能如此。以 $\overline Y$ 表盒内 $Y$ 均值。记
$$
   A=\frac{\mathbb E[Y_i\overline Y]}{g}
       =\frac1{l^3}\sum_{x\in\{0,\ldots,l-1\}^3}
            \frac{\nu(Y_0Y_x)}{g}.
$$
用[磁链极限的二点核](../../tensor/apply.md#结论)，沿当前子列极限核是正 Yukawa 混合 $\mathscr G$，$\mathscr G(e_1)=1$。因此 $0<|x|\le1$ 时 $\mathscr G(x)\ge1/|x|$。仅保留上式中每个坐标都介于 $l/4$ 和 $l/2$ 的项，在这个固定宏观小盒上用分离点收敛，得 $\liminf_R A\ge c\sqrt T$。另一方面 $\mathbb E\overline Y^2\le8g A$，因为每个差向量至多对应 $l^3$ 对位置，按坐标反射后最多八重，普通二点非负。

对该小盒取真实报告平均再除以精度，即获得 $\overline Y$ 加独立噪声，噪声方差 $ng/(T l^3)\le Cg\sqrt T$。故只用这一条线性读数就有
$$
    \mathbb E[m_i^{\rm lin}(T)^2]\ge
        \frac{g A^2}{8A+C\sqrt T}\ge c' g\sqrt T
$$
于每个固定的充分大 $T$ 及相应充分大的 $R$。代入 (9)、(8)，利用 $r_i^0\asymp\sqrt g$ 即得 (6)。以上没有把固定 $T$ 的极限换成随 $R$ 增长的剂量。


## 保留全部空间边和导数仍有同样下界

继续上述假设。取固定内盒 $D_0\Subset D$，均按 $R$ 放大。令 $w_i\ge0$ 任意，支于 $D_0$ 并且不全为零。设
$$
 H_w=\tfrac12\sum_i w_iY_i^2,\qquad B_w=\sum_i w_iI_i^0 .
$$
由旋转对称和 $\sum_a(\sigma_i^a)^2=2$，
$\operatorname{Cov}(H_w,M^2)=-B_w/N$。确实
$\mathbb E X_i^2 M^2-\mathbb E Y_i^2 M^2=2I_i^0$，而全部 $N$ 项协方差之和为零。

用[逐批旋转 (1)](../../elliptic/layer.md#同时控制)，恢复其中的所有平方，记其左边为
$$
 \mathfrak E(b,c)=\mathbb E\left[
     \sum_i u_i r_i c_i^2+
     \sum_{i<k}K_{ik}Q_{ik}(c_i-c_k)^2+
     \sum_{ik}Q_{ik}\left((D_k^0c_i)^2+\sum_a(D_k^a b_{ai})^2\right)
       +\sum_{ai}t_{ai} I_i(c_i-b_{ai})^2\right].
$$
这里 $K$ 是格点相互作用，$r_i=\mathbb E[X_iM\mid Y]$，$Q_{ik}=\mathbb E[X_i M Z_k Z_f\mid Y]$，$I_i=Q_{ii}$ 用[原单位](../../elliptic/space.md)，即 $f$ 在此式为该文记号，对应本文的 $u$。在有界历史函数、对当前批和真实轴分别为光滑梯度的允许类上取
$$
       \mathfrak D(w)=\sup_{b,c}
            \frac{|\mathbb E\sum_i w_i r_i Y_i c_i|^2}
                 {B_w^2\,\mathfrak E(b,c)} .                         \tag{10}
$$
若用逐批旋转 (1)、(2) 和这一个 $H_w$，直接所得为
$\delta\ge1/(N^2\mathfrak D(w))$。此处在有限图上应用时可先给磁窗加任意小正底再取极限，下文的试探下界也可在加底后再取极限。

实验为共同钟按确定小步读 $D$，至少读到 $v(T)$ 的向上取整，之后任意追加有限批可预测精度。这里用 $T$ 为固定充分大的二进数，先取网格细化下极限，再取周期热力学下极限，最后沿尺度子列。则
$$
 \boxed{\quad
     \inf_{w}\mathfrak D(w)
            \ge \frac{c\sqrt T}{1+CqT}-o_T(1).
        \quad}                                                       \tag{11}
$$
左边已取前两个下极限，误差对后续精度表及批数一致。特别当 $q\to0$ 时，若实验最终覆盖每一固定钟值，则 (10) 的最优常数仍然一致发散。

### 从读过的报告构造一组梯度

取上节的 $l,A$。在格点上用间距 $l$ 的网格中心 $p\in l\mathbb Z^3$，置
$$
 \phi_p(i)=\prod_{k=1}^3(1-|i_k-p_k|/l)_+,\qquad
 B_p=p+\{-l,\ldots,l-1\}^3 .
$$
只保留 $\phi_p$ 在 $D_0$ 上取过正值的中心。则 $\sum_p\phi_p=1$ 于 $D_0$，处处至多一。固定充分大的 $T$，这些盒及其一格邻域均在 $D$ 中。对 $\phi_p(i)>0$，$B_p$ 包含从 $i$ 沿某一卦限发出的边长 $l$ 的格点立方体，故
$$
       \mathbb E[Y_i\overline Y_{B_p}]\ge g A/8,\qquad
       \mathbb E[\overline Y_{B_p}^2]\le8g A .
$$
次式将 $B_p$ 分成八个小立方体后用 Jensen 和上节的计算。用 $O(s)=sY_D/\sqrt{ng}+W(s)$，令
$$
       F_p(s)=\frac{\sqrt n}{T\sqrt A}\overline{O(s)}_{B_p},
       \qquad c_i(s)=\sum_p\phi_p(i)F_p(s).
$$
在确定时间 $T$，$\mathbb E F_p(T)^2\le8+n/(T A|B_p|)\le C$，常数与 $T$ 无关。对每个固定 $T$，$\sup_{s\le T}|F_p(s)|$ 有一致的全部固定阶矩。例如用[无根报告的密度界](../next/seams.md#临界格点的结论)和 Hölder 得 $F_p(T)$ 的矩，因为纯噪声下它的方差有界。再减去末端高斯噪声，并对噪声用极大不等式即可。

在 $v(T)$ 的向上取整时刻 $\sigma$ 冻结这组 $c_i=c_i(\sigma)$。对截至并包括该步的各批取 $b_{ai}=0$。以后在本批读数的位置取 $b_{ai}=c_i$，其它位置为零。因 $\sigma$ 是离散停时，在后续每一步开始时已知是否冻结以及冻结的数值。因此 $b$ 对当前报告、$c$ 对真实 $Y$ 都是常向量，均为线性势的梯度，全部导数项为零。这无需扩大梯度允许类。固定有限图和网格时可先截断 $F_p$ 再送截断到无穷，所有非零时间代价都在确定有界的早期。若限于紧支势，可对当前报告上的线性势乘趋一的光滑截断。其梯度一致有界，二阶导数趋零。对无界的后续精度，给定历史后将该批期望误差选到任给正数以内即可，因为每一份精度表有限，可选首个达到要求的整数截断半径。

### 三种剩余代价

读数网格可取包含 $T$。对于本试探，先加细网格得到 $\sigma=v(T)$，见[公共时钟的离散实现](../further/clock.md#可直接代入选档的精度)。固定 $R$ 时所用各式只含有限个坐标、早期报告及其停时。特别，$r_i,Q_{ik},I_i$ 都可在期望内直接换为定义所用的自旋乘积。停时连续传递是因为固定 $R$ 时贝叶斯公式在有界报告区间上一致收敛，时钟的被积函数连续且至少为一。故以下直接在全格态计算。

由时钟 (4)、(6)、(7) 及上面的矩界，对于 $\lambda=\pi_i,\mu_i$ 一致有
$$
     \mathbb E_{\lambda}c_i(v(T))^2
           =\mathbb E c_i(T)^2+o_T(1)\le C+o_T(1).
$$
故接地项至多 $C+o_T(1)$，时间项至多
$$
         \frac T{ng}\sum_{i\in D} I_i^0\,
                    \mathbb E_{\mu_i}c_i(v(T))^2
                          \le C T q + o_T(1).
$$
对空间边，为避免对 $Q_{ik}$ 的换律损失，可**先**在每个 $F_p$ 上作高度 $H$ 的双侧截断。接地和时间估计仍成立，由 $\sum\phi_p\le1$ 及每个 $F_p$ 的同样矩界。相邻两点差的绝对值至多 $C H/l$，且非零处两端都在 $D$。由[未读时的逐项比较](../../replica/tilt.md#左右两端分别转动)，$\mathbb E Q_{ik}\le r_i^0 r_k^0\le Cg$，故空间代价至多
$$
        C H^2 l^{-2} n g \le C_T H^2 Rg=o_{T,H}(1)
$$
由[磁振幅衰减](../alternative.md#结论)。以下保持 $H$ 固定至送完 $R$。记截断拼接为 $c_i^H$。

最后用时钟 (6) 和 (9) 所用的换律，
$$
 \begin{aligned}
 \frac{\mathbb E[r_iY_i c_i^H(v(T))]}{I_i^0}
   &=\mathbb E_{\pi_i}\left[
            \frac{y_i(v(T))}{d_i}c_i^H(v(T))\right]\\
   &=\frac{\mathbb E[m_i^{\rm lin}(T)c_i(T)]}{r_i^0}
                       +o_{T,H}(1)+O_T(1/H).
 \end{aligned}
$$
末项用四阶矩去截断。因 $c_i(T)$ 是线性读数，当 $i\in D_0$ 时，
$$
        \mathbb E[m_i^{\rm lin}(T)c_i(T)]
        =\mathbb E[Y_i c_i(T)]\ge\sqrt{g A}/8 .
$$
固定 $T$ 先选充分大的 $H=H(T)$ 即可保留正下界 $c T^{1/4}$。以非负权 $w_i I_i^0/B_w$ 平均，不损失该下界。代入 (10) 得 (11)。

这一障碍只限制以 (10) 作最后一步的路线。特别未加入[逐批旋转 (4)](../../elliptic/layer.md#最后一层的旋转)中另有的 $\ell^\top C\ell$，也没有要求试探向量同时满足不同测试的协方差等式。尚未解决 W 的排除，亦未控制 $q$ 有正底时的无穷档尾部。


## 确定时间还可以逐根精确配平

若实验在 $D$ 上先以确定精度读至 $T/(ng)$，再追加任意批次，则 (11) 对**任意带号实权** $w$ 仍成立，只须 $B_w\ne0$。更强地，存在同一组试探向量，对每个 $i\in D_0$ 都满足
$$
            \mathbb E[r_iY_i c_i]= I_i^0,\qquad
            \mathfrak E(b,c)\le
                     C(1+qT)/\sqrt T+o_T(1).                        \tag{12}
$$
故乘 $-1/N$ 即能同时满足所有这些点的平方协方差方程。这里不将每个根的小误差乘带号权以后求和。

取 $D_0\Subset D_1\Subset D$，$\chi_i=\chi(i/R)$ 为在 $D_0$ 上等于一、支于 $D_1$ 的光滑截断，$0\le\chi\le1$。取一个非负 Lipschitz 函数 $\psi$ 在 $[-1,1]^3$ 为一，在 $[-2,2]^3$ 外为零。对 $i\in D_1$ 及其格邻居，取
$$
       F_i=\frac{\sqrt n}{T\sqrt A\,l^3}
           \sum_k \psi((k-i)/l)\, O_k(T),\qquad
       V_i=\mathbb E[X_i M Y_i F_i]/I_i^0 .
$$
固定充分大的 $T$ 时只用到 $D$ 内的读数。用边长 $l$ 的小立方体覆盖、二点非负和上节的方差计算，有
$\mathbb E F_i^2\le C$ 及 $\mathbb E Y_i F_i\ge\sqrt{g A}$。由[固定阶系数 (2)](../../saturation/newton/match.md#固定阶系数的二阶收敛)和[触根情形的延伸](../further/bridge.md#证明带正底时的收敛)，
$$
   V_i=\mathbb E[Y_iF_i]/r_i^0+o_T(1)\ge c\sqrt A,\qquad
   \mathbb E_{\pi_i} F_i^2+\mathbb E_{\mu_i} F_i^2
                      =2\mathbb E F_i^2+o_T(1).
$$
这里首式用 $k=1$ 的带根项和 $I_i^0/(r_i^0)^2=\alpha q+o(q)$，次式用 $k=2$ 的普通及一访项，噪声本身的二次项不改变。确实 $F_i$ 的信号部分在 $Y/\sqrt{ng}$ 上的系数二范数为 $O_T(1)$。一访项触根时见[保留自由腿的估计](../../replica/score.md#端点密度的总变差)及[大窗的说明](../further/clock.md#大窗接触根时的细节)。

关键是还可控制 $V_i$ 的**格点差**。对单位格移 $h$，
$$
            |V_{i+h}-V_i|\le C_T/R .
$$
把根及读数一起平移回来，分子和分母中只有磁窗改变，且分子中独立噪声的贡献为零。两者均为
$\mathbb E[X_iY_i x_a y_c]$ 型双线性式，$x=X/\sqrt{ng},y=Y/\sqrt{ng}$。分母用旋转将 $Z$ 换为 $Y$。由[初始一访矩阵的二范数](../../elliptic/forecast/start.md#允许磁窗在盒内有正的底)，原单位的矩阵二范数至多 $C b n g$，故小写单位下该型的算子范数至多 $C b$。两腿的系数二范数至多 $C_T$，平移一格的磁窗在小写单位的变化至多 $C/R$，分母至少 $c b$，即得所需差分界。这个推导不对渐近展开的小量做差分。

令 $c_i=\chi_i F_i/V_i$ 于 $D_1$，外面取零，$b_{ai}$ 同上节在确定读数结束后才启用。则 (12) 的等式精确成立。可直接用可积的线性读数作为试探。若要求有界，先在固定图对各 $F_i$ 截断，再用截断读数重算各 $V_i$，送截断到无穷即可。对于差分和方差的估计只须证明极限版本，因为固定图上每个分母严格正，且所用点数有限。接地及时间两项至多 $C(1+qT)/\sqrt T+o_T(1)$。

相邻两点的 $c_i-c_k$ 是标准化报告 $O(T)/\sqrt T$ 的线性形式，系数二范数至多 $C_T/R$，用 $\psi$ 的 Lipschitz 性和上述格点差即可。因而[补缝 (1)](../next/seams.md#临界格点的结论)给任一固定阶矩范数同一量级。另一方面，先给定 $O(T)$，由[逐项比较](../../replica/tilt.md#左右两端分别转动)，
$$
         \mathbb E[Q_{ik}\mid O(T)]\le r_i(T)r_k(T),\qquad
         \|r_i(T)r_k(T)\|_{1+\eta_T}\le C_T g .
$$
后式因 $r_i(T)\le C\sqrt{g J_i(T)}$ 及[确定剂量的行矩 (5)](../further/curvature.md#三维整盒行平方和的高于一次的幂)。Hölder 逐边给空间项至多 $C_T Rg=o_T(1)$，证明 (12)。固定图上平移和分母计算可用图的真实期望，因此即使带号权随热力学盒变化，所需配平仍在取限前完成。

(12) 仍只处理对角平方的协方差。给定真实轴的混合项 $Y_iY_k$、非二次测试以及各批报告测试均未在此配平。对于只保证读完固定钟值的随机实验，平移证明还不能直接用于随机末时。但若每个固定 $R$ 先读到任意大的公共钟值，再送尺度极限，则 (12) 同样适用。确实 $v(U)\ge c_R U$，取 $U\ge T/c_R$ 后必读过确定时刻 $T$。用含 $T$ 的确定小步网格，在该时刻冻结，余下各批的时间和导数项仍为零。这一句只用于逐批原能量，未放宽小步的可测性。
