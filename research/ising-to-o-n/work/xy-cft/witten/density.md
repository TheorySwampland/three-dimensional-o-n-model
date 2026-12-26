# 两色主项以外的误差在内报告的二阶单位上

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。假设[非零全格距极限 W](../normalization.md)及[标准柱曲率 H](../../os/vector/twist.md)。沿用[内白表的记号](reading.md#观测和系数)，$R=Bs$，$e=D_2-\Delta$，内端取 $Y=Y_0$，真实边缘为 $P$，外端 $Z$ 读完整 $S_R$。可扩至其外全部真角。不把 $Y$ 换成原格全角。下文先固定大倍率 $B$ 和任意有限 $t=t(B)$ 送 $s\to\infty$，各常数同时独立于 $t,B$。

## 结论

令 $m_a=dM_a/dP$，$v_a(z)=V^a_0(z)$，按[两只正弦磁窗 (1)](reading.md#观测和系数)校准。记 $k_z=d\mathcal L(Y\mid Z=z)/dP$。有任意大的固定 $A$ 下的一致估计
$$
 \boxed{\quad
    \left|\int g(y)\left(k_z(y)-1-v(z)\cdot m(y)\right)dP(y)\right|
      \le L(z)\left(B^{-e}\|g\|_{L^2(P)}
                              +B^{-A}\|g\|_\infty\right),
        \qquad
       \limsup_s\|L\|_{L^p(\mu_Z)}\le C_{A,p} \quad(1\le p<\infty).
 \quad}                                                             \tag{1}
$$
对几乎每一张外表同时适用于所有内端测试。固定格距时可用有限能量或原格真角的连续正密度，再经私有核取得 $k_z$ 的绝对连续性。这里 $L$ 可取为所有有界 $g$ 在 (1) 中所需的最小非负常数。

取任意 $0<\delta<\Delta/3$。对 $m$ 在模长 $B^\delta$ 处径向截断后减去均值得 $\widehat m$，对 $v$ 在模长 $B^{-\Delta+\delta}$ 处径向截断得 $\widehat v$。则
$$
              r_z(y)=1+\widehat v(z)\cdot\widehat m(y)
$$
为相对 $P$ 的概率密度，且 $|r_z-1|\le 2B^{-\Delta+2\delta}$。对任意固定 $1\le p<\infty$，
$$
        \boxed{\quad
          \limsup_s\left\|\int(\sqrt{k_z}-\sqrt{r_z})^2\,dP
                                       \right\|_{L^p(\mu_Z)}
                                     \le C_{\delta,p} B^{-2e}.
        \quad}                                                      \tag{2}
$$
$2e>D_2$，没有任意小幂损失。变差质量直接取平方不能推出此式。

## 在完整磁内端上换一次范数

用 $s$ 为长度单位，取极限场 $\Phi$。令 $G$ 只读半径四开球内的完整磁场 $\mathcal U$，$X$ 是 $S_{\lfloor R/2\rfloor}$ 上及以外的任意处理与磁场的联合极限。记 [连续两色窗](reading.md#两色系数和单镜)为 $U^a,H_B^a$，配对为 $\kappa_B$。定义
$$
   \mathcal R_X(G)=
       E[G\mid X]-E G-
       \sum_a \frac{E[G H_B^a]}{\kappa_B} E[U^a\mid X].
$$
先有对任意固定 $1\le p<\infty$ 的界
$$
                 \|\mathcal R_X(G)\|_p\le C_p B^{-e}\|G\|_\infty .
                                                                    \tag{3}
$$

确实对有界光滑磁柱函数，直接用[中间整壳单项估计 (8)](reading.md#先在中间整壳给单个测试取矩)。该证明的内端支撑从 $Q_2$ 放大到 $Q_4$ 只改变固定倍数，真磁柱函数自身在 (6) 的镜面平方中有联合极限，不用白化步骤。用任一有界连续外端测试作配对，按联合弱收敛及 Hölder 把 (8) 传到极限。对所有外端测试取对偶就有 (3)。再用同界磁柱函数逼近任意有界磁读数，因 $B$ 固定，等式中各配对及条件均值都能按任意固定阶传递。

取 $a>A+\Delta+1$，避开[完整外部谱截断](../separated/raw-wall.md#真外部与结论)的禁用半径。以 $R/2$ 为单位，内端半径为 $8/B$，其标准化磁记录与本段 $\mathcal U$ 相同，只是坐标改为单位球。记 $J$ 为该文的有限维向量测度 $M$，再附加均值一行。在固定的标准化内记录上，$J$ 与 $B$ 无关，各坐标在二阶中连续。该文 (1) 给
$$
            JG=0\quad\Longrightarrow\quad
               \|E[G\mid X]\|_p\le C_{a,p} B^{-a}\|G\|_\infty .
$$
在 $X$ 中另附加 $H_B^1,H_B^2$，仍有相同界。故 $|E[G H_B^i]|\le C_a B^{-a}\|G\|_\infty$。由 $\kappa_B\asymp B^{-\Delta}$，在 $\ker J$ 上 (3) 的右端可换为 $C_{A,p} B^{-A}\|G\|_\infty$。

在 $J$ 的像中取固定一组基，选有界读数原像给出右逆 $S$。对 $S JG$ 用 (3)，对 $G-SJG$ 用核上的估计，由 $\|S JG\|_\infty\le C_A\|G\|_2$ 得
$$
         \|\mathcal R_X(G)\|_p
                \le C_{A,p}
                \big(B^{-e}\|G\|_2+B^{-A}\|G\|_\infty\big).        \tag{4}
$$
此处有限维取自真实连续磁场，未要求内报告的不同投影有共同的最小奇异值。

## 回到原格并允许看过外壁后选择测试

令 $W=S_{\lfloor R/2\rfloor}$。对每个有界 $g$，写
$$
 \mathcal R_W^{(s)}(g)=E[g(Y)\mid W]-E g(Y)-
                            \sum_a M_a(g)E[U_s^a\mid W].
$$
对固定 $A,p,B,t$，所有充分大的 $s$ 及所有测试同时有
$$
 \|\mathcal R_W^{(s)}(g)\|_p\le C_{A,p}
                  (B^{-e}\|g\|_{L^2(P)}+B^{-A}\|g\|_\infty).      \tag{5}
$$
取 (4) 的常数加倍即可。若失败，令反例 $g_s$ 的上确界为一，取 $\|g_s\|_{L^2(P)}$ 收敛。先积分私有核和白噪声，[整表测试的共轭紧性](reading.md#整表的有界测试可同时移到连续场)给内磁读数 $G$，$\|G\|_2\le\lim_s\|g_s\|_{L^2(P)}$，$\|G\|_\infty\le1$。$M_a(g_s)$ 趋于 $E[G H_B^a]/\kappa_B$。

把 $E[g_s(Y)\mid W]$、$E[U_s^a\mid W]$ 一起记作外端坐标，取它们与原格磁场的共同弱极限 $(X,\Phi)$。这些坐标全有界，取极限时仍满足它们分别等于 $E[G\mid X]$、$E[U^a\mid X]$。这是因为和坐标自身的有界连续函数配对时，$G$ 的近似可先取固定光滑柱函数，原格二阶误差任意小。故左边趋于 (4) 的左边。由于右端还含固定正数 $B^{-A}$，得到矛盾。

取 $p\ge2$，将 (5) 用在 $2p$ 阶。按[中间壳到外壁的三半阶矩](reading.md#全部测试和全部位置)，对于 $(Z,W)$ 相对真实边缘积的核 $D(z,w)$，有
$$
        \big\|\,\|D(Z,\cdot)\|_{L^{2p/(2p-1)}(\mu_W)}
                                                 \big\|_p\le C .
$$
将 $\mathcal R_W^{(s)}(g)$ 对此核积分，由近邻分隔所得正是 (1) 左侧在取绝对值前的值。Hölder 给出 (1) 所需的共同常数。可在输出的一组可数生成代数上取所有有理简单测试的上确界。对固定 $z$，有界测试都能在 $P+k_zP$ 下以同界简单测试逼近。因此上确界给出的 $L(z)$ 可测，且上述估计对所有 $p$ 给出所需上极限。

## 平方 Hellinger 余项

由[两只系数的全部固定阶矩](reading.md#结论)，对任意 $J>0$，
$$
      \limsup_s
         \left\|\int |v(z)\cdot m-\widehat v(z)\cdot\widehat m|\,dP
                                                    \right\|_p
                          \le C_{\delta,p,J} B^{-J}.
$$

记内积分为 $\epsilon(z)$。由 $r_z\ge1/2$，配方得到
$$
 \begin{aligned}
 \int(\sqrt{k_z}-\sqrt{r_z})^2dP
    &\le \int\frac{(k_z-r_z)^2}{k_z+r_z}\,dP\\
    &=\sup_{|g|\le1}
       \int\left[2g(k_z-r_z)-g^2(k_z+r_z)\right]dP\\
    &\le \sup_{u\ge0}
            \left[2L(z) B^{-e}u-\tfrac12u^2\right]
                              +2L(z) B^{-A}+2\epsilon(z).
 \end{aligned}
$$
第二行的实测试可取 $(k_z-r_z)/(k_z+r_z)$，最后一行用 (1)，$u=\|g\|_2$。取 $A,J>2e$，按 $L$ 的 $2p$ 阶界得到 (2)。因此给定外部实际报告后，在固定任意小幂松弛下，除了任意快下降概率的坏外壁，原格内报告已经满足[仿射信息比较 (1)](../transmission/compare.md#条件)的平方 Hellinger 门槛。
