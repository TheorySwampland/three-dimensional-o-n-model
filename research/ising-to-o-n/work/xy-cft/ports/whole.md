# 每胞固定个真磁窗的任意局部非线性

**原格推导，待复核。** 在[整层投影](band.md)的 W、H、终端与几何下，用边长 $l$ 的大胞，$R=Nl$，$m\asymp N$ 张带的厚度为 $O(l)$。以下去掉[局部 Fourier 空间](gram.md)的次数限制，代价是让大胞包含对数多个自然体积，并在白噪声之外每胞再读固定个独立高斯坐标。所有读数来自同一份真实样本。只估计局部函数之和。

## 试验和结论

取 $l=br$，$b^3\ge C_0\log(2N)$，可只用最小这样的整数 $b$。在观测壳中按[多胞分量](aggregate.md)读逐点基础报告 $Y$，单点精度至多 $C/\chi_r$。用不交的整胞覆盖各带，必要时向四周各扩大一胞。扩大后离终端仍有正比例距离，各带的胞总数为 $O(N^3)$，同一胞只用同一组窗。给每胞的固定 $k$ 个磁窗向量 $M_i$ 另读
$$
       V_i=\sqrt{\lambda} M_i+\xi_i,\qquad
       \lambda=\Lambda\theta,\qquad \theta\sim{\rm Unif}[1,2].
$$
各胞噪声为独立标准高斯。$Y$ 的强度表事先固定，不用 $\theta$。记 $\mathcal Y=(Y,V,\theta)$。这张表可由单点精度 $C'/\chi_r$ 的一张真实白噪声表降级得到，因为各胞使用 $s_i/\sqrt{\chi_r}$ 的系数矩阵算子范数一致有界。给定这张降级表后的作用可在每个大胞中多出一个固定秩二次项。

在第 $j$ 条带的胞上取
$$
      g=\sum_A g_A((M_i)_{i\in A}),\qquad
                         \operatorname{diam}(A)\le C_1 l .
$$
这里直径指各胞并的空间直径。取所有有界 Borel 局部函数的线性和，再在给定 $\mathcal Y$ 后的二阶空间取闭包。$\Pi_j$ 为投到这个空间的正交投影。对任意 $\epsilon>0$，可取充分大的**固定** $\Lambda,C_0$，使充分大 $r$ 时
$$
 \boxed{\quad
   \frac1m\sum_j E\!
       \sup_{|F(T)|\le1}\big\|\Pi_j(F-E[F\mid\mathcal Y])\big\|_{2,\mathcal Y}^2
                        \le C_\epsilon N^{-1+\epsilon}.
 \quad}                                                            \tag{1}
$$
上确界在已读全表后取。终端可以取两端合在一起的全部真角。特别是两端任取有界测试时，两项真磁预测的经此空间配对也有同一上界。此前对次数有界的结论允许只读逐点基础报告。这里的估计没有保留额外高斯坐标的正交补报告。

## 辅助高斯律

用 $P$ 表实际实验。[抽出共同高斯 (1)](aggregate.md#同时抽取)给总质量 $1-O(\delta)$ 的一部分，$\delta=C N^3\exp(-c b^3)$。在该部分的表示中先抽 $(Y,T,A)$，再用 $M_i=A_i+\sigma G_i$ 生成各胞磁窗。把 $G$ 换成不截断的标准独立高斯，并重新归一，记所得辅助律为 $Q$。在两律中都按所给 $M$ 独立读 $V$。令
$$
        Z_i=\sqrt\lambda M_i-V_i,\qquad
        \rho=(1+\lambda\sigma^2)^{-1/2},\qquad
        U_i=\rho(V_i-\sqrt\lambda A_i).
$$
在 $Q$ 中，给定 $(A,T,Y,\theta)$，全体 $U_i$ 独立标准正态。再给 $V$ 后，$Z_i$ 独立，服从均值 $-\rho U_i$、协方差 $(1-\rho^2)I_k$ 的正态。

取 $L=c_1 b^{3/2}$，$c_1$ 足够小。令
$$
   E_0=\{\max_i|U_i|_\infty\le L\},\quad
   E_1=\{\max_i|Z_i|_\infty\le L\},\quad
   E_2=\{Q(E_0\mid\mathcal Y)\ge1/2\},\quad E_*=E_0\cap E_1\cap E_2 .
$$
减小 $c$ 后 $Q(E_*^c)\le C\delta$。由于
$G_i=(U_i+\rho Z_i)/\sqrt{1-\rho^2}$，在 $E_*$ 上 $G_i$ 都在原有截断中。故在实验读数 $(Y,T,M,V,\theta)$ 上有
$$
                       P\ \ge\ (1-C\delta)\, Q|_{E_*}.              \tag{2}
$$
这里右边是未再归一的限制。下文保留 (2)，以免只用总变差时遗漏二阶归一读数的大值。

## 单片的预测

取[局部差分](difference.md)的 $S,D(S)$。在 $Q$ 下，$Z_S$ 给定 $(T,\mathcal Y)$ 或仅给定 $\mathcal Y$ 后相对标准高斯的密度记为 $p_{S,T},p_S$。对任意固定 $q>2$ 及 $\alpha<1$ 接近一，用[独立高斯分量 (1)](innovation.md)，取充分大 $\Lambda$，有
$$
 E_Q\|p_{S,T}-p_S\|_{L^q(\gamma_S)}^2
                  \le C J_S^\alpha,\qquad
 J_S=E_Q|E_Q[Z_S\mid T,\mathcal Y]-E_Q[Z_S\mid\mathcal Y]|^2.        \tag{3}
$$
确实先把 $\theta$ 固定，$W$ 取 $(Y,V_{S^c})$。$G_S$ 始终是独立的，故无需给 $A$ 任何矩界。最后用凹性。由同文 (2)，上述两密度还可以有任意预定的有限阶矩，只须事先把 $\Lambda$ 取够大。

$Q$ 的整个磁能预算与体积无关。在换入未截断高斯以前，$Y,T,A$ 的分布是原先构造成功后的条件律。即使构造使用各胞附近的真角和额外随机数，在给定观测壳真角及基础噪声以后也不再用 $T$。记这些壳变量及私有随机数为 $H_0$，有 $I_P(T:H_0)\le C$，由正隙及柱曲率前提下的[分离互信息](../../ising-ii/compact.md#格点和磁场芽)给出。若构造需要外部条件，只用小盒外邻层即可，均在稍扩的壳内。成功标记是 $H_0$ 的函数，成功条件下此互信息至多是原量除以成功率，故 $I_Q(T:Y,A)\le C$。额外的 $G$ 独立，得 $I_Q(T:M\mid Y)\le C$。于是用[端部平方信息](../tilt/information.md#整个终端的平方信息)及有界重数，
$$
                            \sum_{j,S} J_S\le C .                   \tag{4}
$$
这里 $M$ 在辅助律中有高斯尾。在固定原格上可先截断 $M$，按 $Y$ 增加报告的互信息上界不变。两种条件均值之差的二阶矩对总变差收敛且二阶一致可积的有标记联合律连续，先把被预测量截成有界，再用最小二乘的有界测试公式即可。因此 (4) 仍成立。

## 在共同的好事件内比较局部和

记 $\gamma_L$ 为逐实坐标限制于 $[-L,L]$ 后归一的独立标准高斯。固定属于 $E_2$ 的 $\mathcal Y$。给定 $(A,T,\mathcal Y)$ 后，令
$$
    c(A)=Q(E_1\mid A,T,\mathcal Y),\qquad
    \nu_A=\mathcal L_Q(Z\mid A,T,\mathcal Y,E_1).
$$
$\nu_A$ 为逐胞独立的截断高斯，记 $\nu_{A,D}$ 为相应边缘。在 $E_0$ 上 $\rho$ 充分小，故每个坐标超出界限的概率至多 $C e^{-cL^2}$，从而 $c(A)\ge1/2$。特别 $Q(E_*\mid\mathcal Y)\ge1/4$。令
$$
       K_S=E_Q\left[\mathbf1_{E_0}
          \int\left(\frac{d\gamma_{L,D(S)}}{d\nu_{A,D(S)}}\right)^2
                         d\gamma_{L,D(S)}\ \middle|\ \mathcal Y\right].
$$
对任何预定 $h$，取 $\Lambda$ 充分大有 $E_Q[\mathbf1_{E_2}K_S^h]\le C_h$。确实，在积分中去掉 $\nu$ 的归一因子只会放大上界，去掉参考截断只付有界倍数。按[高斯密度比较](innovation.md#从实位移回到密度)的完成平方估计，内层至多 $C\exp(C\rho^2|U_{D(S)}|^2)$。

在 $E_*$ 上将给定 $\mathcal Y$ 后的局部和视作 $Z$ 的函数。令 $g_S$ 为相对于 $\gamma_L$ 的中心化正交分解分量。取 $s=4/3$，用 $Z,\widetilde Z$ 对 $\nu_A$ 条件独立地取两次，再作[混合差](difference.md#共同噪声和局部差分)。在独立参考 $\gamma_L$ 下，给定 $Z_S$ 对混合差求均值得 $g_S$。混合差只用 $D(S)$。由 Hölder，在固定 $A$ 下有
$$
      \|g_S\|_{L^s(\gamma_L)}^2
       \le \left(\int(d\gamma_{L,D}/d\nu_{A,D})^2d\gamma_{L,D}\right)
                      E_{\nu_A^{\otimes2}}|\delta_S g|^2,\qquad D=D(S).
$$
这里 $s/(2-s)=2$，两份密度的乘积在开方后只付一次。对该式开平方，乘 $\mathbf1_{E_0}c(A)$ 再按 $\mathcal Y$ 积分，用 Cauchy 和 $Q(E_*\mid\mathcal Y)\ge1/4$。最后应用[差分平方和 (2)](difference.md#共同噪声和局部差分)，得
$$
    \sum_S \frac{\|g_S\|_{L^s(\gamma_L)}^2}{K_S}
                           \le C E_Q[\mathbf1_{E_*}|g|^2\mid\mathcal Y].
                                                                    \tag{5}
$$

令 $H=F-E_Q[F\mid\mathcal Y,E_*]$，在 $E_2$ 外取减项为零。把 $E_Q[\mathbf1_{E_*} H\,;\,Z_S\in dz\mid\mathcal Y]$ 对 $\gamma_{L,S}$ 的有号密度记为 $a_S$。对任意 $|F(T,\mathcal Y)|\le1$，
$$
             E_Q\|a_S\|_4^2\le C(J_S^\alpha+\delta^{1/3}).          \tag{6}
$$
先不限制 $E_*$，且减去普通条件均值，按 (3) 及 Jensen 有第一项。限制到立方体改用 $\gamma_L$ 的代价有界。删去坏事件的密度，其模至多两倍 $p_S$，一阶平均至多 $C\delta$。在整份 $(\mathcal Y,z)$ 律的参考 $Q_{\mathcal Y}\otimes\gamma_{L,S}$ 下向高矩插值即可。具体在一阶和十六阶间插值到四阶，平方后有 $2/5$ 次幂，松为 $1/3$。改变减项的费用同理，在 $E_2$ 上两减项之差至多 $C Q(E_*^c\mid\mathcal Y)$。在 $E_2$ 外 $a_S=0$。

## 合并两律

用 (5) 及逐 $S$ 的 Hölder，在 $E_2$ 上有
$$
      |E_Q[\mathbf1_{E_*} H g\mid\mathcal Y]|
        \le C(E_Q[\mathbf1_{E_*}|g|^2\mid\mathcal Y])^{1/2}
                                  \left(\sum_S K_S\|a_S\|_4^2\right)^{1/2}.
$$
常数分量已被 $H$ 的条件中心化消掉。对 $\mathcal Y$ 用 Cauchy，(6) 再用固定高矩插值，任意 $\alpha'<\alpha$ 都有
$$
      |E_Q[\mathbf1_{E_*} H g]|
           \le C(E_P |g|^2)^{1/2}
                     \left(\sum_S (J_S^{\alpha'}+\delta^{c'})\right)^{1/2}.
$$
这里和以下 $S$ 只跑固定一带，$c'>0$，所需矩有限，事前在 $\Lambda$ 中保证。若 $g$ 在 $P$ 下按 $\mathcal Y$ 中心化，则 $E_P Fg=E_P Hg$。用 (2) 将 $P$ 拆成主项和质量 $O(\delta)$ 的余项，后者在配对中至多 $C\sqrt\delta(E_P|g|^2)^{1/2}$。于是
$$
        E_P\|\Pi_j(F-E_P[F\mid\mathcal Y])\|_{2,\mathcal Y}^2
                     \le C\left(\delta+\sum_S(J_S^{\alpha'}+\delta^{c'})\right).
$$
从有界局部和取闭包时只需 $P$ 下的二阶逼近。由于 $F$ 可按 $\mathcal Y$ 后选，可数生成代数上的简单函数给出同一上确界，故也可在期望内取上确界。按 (4) 与 $O(N^3)$ 项的凹性，先令 $\alpha'>1-\epsilon/3$，再把 $C_0$ 取到使 $\delta$ 的所有代价可忽略，得到 (1)。

这个估计的有限秩在局部真磁窗数上。读数的非线性没有次数限制，仍未覆盖全部原格真角，也未允许相距无界多个大胞的局部读数之间作任意乘积。
