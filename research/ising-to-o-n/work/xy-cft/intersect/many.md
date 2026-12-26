# 多个分离区域的一阶能量恒等式

**研究推导，待复核。** 在[依次替换频率窗](window.md)的真自由平面上，取 $m\ge2$，$A_1,\ldots,A_m$ 互离。前 $m-1$ 片分别位于有界矩形内，而其余各片的并在相应稍大矩形之外。第 $m$ 片或者同样，或者位于含前 $m-1$ 片的矩形的稍大矩形之外。所有矩形及严格余量用固定物理坐标给定。最后一个区域可以是整个无界余因子。写
$$
         U=\bigcup_{i=1}^m A_i,\qquad C=U^c,\qquad
         A_{\widehat i}=U\setminus A_i .
$$
采用整数切口上这 $m+1$ 个物理因子的分解。中间余区 $C$ 可以不连通。

## 联合的一阶式

记 $K=D_R(H)$ 为[低高平坦的截止](joint.md#低高平坦的谱多项式)。可统一选 $\lambda,c>0$ 及截止中的小常数，使 $P=P_\lambda$ 时下式有唯一正规延拓到 $\mathcal B_U$，且完全有界范数至多 $e^{-cR}$，
$$
 \boxed{\quad
      \mathcal D(L)
       =P\left(KL+(m-1)LK-\sum_{i=1}^m X_{\widehat i} K X_i\right)P,
             \quad L=\prod_i X_i,\quad X_{\widehat i}=\prod_{j\ne i}X_j .
 \quad}                                                               \tag{1}
$$
各 $X_i$ 属于相应整片的量子因子。若 $m=2$，(1) 就是[联合双交换](rectangle.md)。

先在各 $X_i$ 为收缩的乘积上证明。把括号写成
$$
                       [K,L]-\sum_i X_{\widehat i}[K,X_i].
$$
按[频率替换 (1)](window.md#可分开的若干片)，首项在两端投影之间可将全部 $X_i$ 换成共同窗 $T_i$，因 $K$ 与 $P$ 交换。对第 $i$ 个减项将 $X_i$ 放在最右，按同页的第二种替换得 $T_{\widehat i}[K,T_i]$，并可将 $[K,T_i]$ 移回任一位置。将它移至 $T_{i-1},T_{i+1}$ 之间，所有主项便由普通乘积求导公式抵消。故 (1) 在各乘积上成立。

现给出联合放大的细节。取 $h$ 充分大，使
$K'=K-D_\infty(R)$ 满足 $P_h K'P_h=K'$，用 $K'$ 代 $K$ 不改 (1)。对 $i<m$，取[同层乘积有限余维 (2)](joint.md#同层乘积的有限余维)的 $Q_i$，以任意固定大的 $M$ 选取误差 $e^{-MR}$。记
$$
                  \mathcal Q=\bigotimes_{i<m}Q_i .
$$
秩和完全有界范数皆至多 $e^{o(R)}$。对任意一组片 $J$，写 $\mathcal Q_J$ 为只用 $J$ 内前 $m-1$ 个指标的相应张量积，在最后一片若存在则作用恒等。压缩
$\Phi_J(F)=P_h F P_h$
满足
$$
                \|\Phi_J(1-\mathcal Q_J)\|_{\rm cb}
                                    \le e^{-MR+o(R)} .                 \tag{2}
$$
确实将 $1-\mathcal Q_J$ 按各片依次作望远镜差，第 $i$ 个误差项的其它各片可全当作其外部，只多付先前各 $Q_j$ 的完全有界范数乘积。这一步使用每个 $i<m$ 对所有其余片同时有间隔。

若 $J$ 全部有界，(2) 还可换成以全体 $J$ 为一个变量的核范数上界。因为 $\Phi_J$ 本身可用[一整块的低能压缩](amplify.md#一块的坐标)在同一核范数下以 $e^{o(R)}$ 秩达到 $e^{-2MR}$ 误差。具体用该文相邻差的 Auerbach 展开在**普通映射范数**上累加各项，不只取完全有界范数。将这个有限秩近似复合 $1-\mathcal Q_J$，按 (2) 其算子范数为 $e^{-MR+o(R)}$，在像上取 Auerbach 基，秩代价仍为 $e^{o(R)}$。同理 $\|\Phi_J\|_{\rm nuc}\le e^{o(R)}$。

每个交叉项用
$P\Phi_{\{\widehat i\}}(X_{\widehat i})K'\Phi_{\{i\}}(X_i)P$
表示，这里 $\{\widehat i\}$ 指去掉 $i$ 以后的整组标号。两组至少一组全部有界。将这组的压缩按核范数展开，每一项是正规泛函的切片，另一组只付完全有界范数。由 (2) 及其核范数版本，交叉项在所有 $i<m$ 同时换上 $Q_i$ 前后，正规延拓的完全有界范数差是 $e^{-MR+o(R)}$。不交叉的两项直接用 (2)。

换上全部 $Q_i$ 后，前 $m-1$ 个变量的项数及系数总代价至多 $e^{o(R)}$。若第 $m$ 片有界且只能在内侧，则从一开始对所有 $m$ 片都取 $Q_i$，以上证明照常，最后无须保留任何辅助。否则第 $m$ 片相对于其它每一片都可作为外端，而且相对于它们的并也可作为外端。此时 (4) 的左侧 $Y$ 或右侧 $X$ 可以是带辅助的**外**算子，开口时间段始终只让外部带辅助。(5) 只给内侧滤波，故也允许外部辅助。频率替换时把辅助始终放在这第 $m$ 片，已替换片含辅助时，则在其余片的 (4) 中张量辅助恒等即可。故所有剩余项沿最后一片均有完全有界范数 $e^{-cR}$。以上两种处理已覆盖全部几何，不需要内侧带辅助的取样。与换上 $Q_i$ 的误差合并即得 (1)。

## 多项局部和

对任意 $0<\eta<1$，存在同一格距上的有界自伴 $K_i$，满足
$$
 \boxed{\quad
   \operatorname{supp}K_i\subset A_i\cup C,\qquad
   \left\|P\Big(H-\sum_i K_i\Big)P\right\|\le e^{-cR}+\eta,\qquad
        \max_i\|K_i\|\le e^{o(R)}\eta^{-7} .
 \quad}                                                              \tag{3}
$$
这里 $K$ 在 $P$ 上等于 $H$。$C$ 是同一份未占区，允许每项同时作用在整份 $C$。若 $C$ 形成贯通区域，(3) 尚不能改成只在各片附近的加法。

证明用[混合态双交换与二分](../modular/balance.md)的检验。对 $D=PDP$ 自伴、$\|D\|_1\le1$，置
$$
                 s=\sum_i\|\operatorname{Tr}_{A_{\widehat i}}D\|_1 .
$$
在标号空间 $Z$ 取该文的两份向量 $\Psi,\Xi$，使
$\langle\Xi,F\Psi\rangle=\operatorname{Tr}(DF)$
对物理算子成立。将辅助 $Z$ 放进 (1) 的任意联合测试。第 $i$ 个交叉项在这两端所给的正规泛函记为 $\lambda_i(L)=\operatorname{Tr}(T_i L)$。如[单侧核性所得式 (5)](../modular/balance.md#近似边缘的两个检验)，对 $E\in\mathcal B(A_{\widehat i} Z)$ 有
$$
                  \|T_i E\|_1\le M_R\|E^*\Xi\|,
                \qquad M_R=e^{o(R)} .
$$
该文只用 $K'$ 的谱支撑和 $A_i,A_{\widehat i}$ 中任一侧在 $P_h$ 的压缩核性，此处取全部有界的一侧。

令 $\rho,\rho_0$ 为 $\Psi,\Xi$ 在 $UZ$ 的边缘，$\rho_i=|T_i|/M_R$。对 $s\le1$，$\rho,\rho_0$ 在 $A_{\widehat i}Z$ 上的保真度为 $\|\operatorname{Tr}_{A_{\widehat i}}D\|_1\le s$。故可在该处取投影 $E_i$ 使
$$
             \|(1-E_i)\Psi\|^2+\|E_i\Xi\|^2\le s,\qquad
                           \operatorname{Tr}\rho_i E_i\le\sqrt s.
$$
由 Hilbert–Schmidt 不等式，
$\mathrm F(\rho,\rho_i)\le s^{1/4}+\sqrt s$，
另有 $\mathrm F(\rho,\rho_0)\le s$。以 $\rho_0+\sum_i\rho_i$ 作同一检验得到 $UZ$ 上的投影 $\Pi$，满足
$$
                \|(1-\Pi)\Psi\|^2+
                 \operatorname{Tr}\left(\rho_0+\sum_i\rho_i\right)\Pi
                              \le C_m s^{1/4}.
$$
无需不同 $E_i$ 对易。把 $\Pi$ 代入 (1)，首项给 $\operatorname{Tr}DK$ 加 $O_m(\|K\| s^{1/8})$，第二项和全部交叉项的总和为 $O_m((\|K\|+M_R)s^{1/8})$。于是
$$
              |\operatorname{Tr} D H|
                    \le e^{-cR}+e^{o(R)}s^{1/8}.
$$
对 $s>1$ 可由有界性放宽常数。按[两项和的凸分离](../modular/balance.md#一次二分)取标量极大值，把 $s^{1/8}$ 项换成 $\eta+ e^{o(R)}\eta^{-7}s$，即给 (3)。
