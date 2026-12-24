# 单点按任意比例删回线与变换域的 Schur 补

**研究推导，待复核。** [在原真空上选圈](alarm.md)时，按本点时间抽到的一枚圈有一份 $\operatorname{Beta}(1,N/2)$ 的相对停留时间。这里将该比例固定成任意数，直接在拆点后逐根独立删回线。余图仍有原来的真空。这个操作在所有径向乘子上都是确定的矩阵更新，因而可以任意有限次迭代，也可计算两个位置上的交换子。

## 点与回线

有限零场铁磁单位球面图，$N\ge2$，$\kappa=N/2$，允许非负自边，作用为 $\frac12\sum_{ij}J_{ij}s_i\cdot s_j$。给定总半径平方 $r$，$s_i=\sqrt{r_i}\omega_i$，$\omega_i$ 为单位方向。用[径向配分](../arrival/wedge.md#全阶的恒等式) $F(r)=F_N(r)$ 和 Laplace 变换
$$
    \mathscr L F(m)=\det L^{-\kappa},\qquad
      L=\operatorname{diag}(m)-J,\quad A=L^{-1},\quad
                             \text{核 }e^{-m\cdot r/2}.
$$
取 $m$ 使 $L$ 正定。指定一点 $i$，记 $C=V\setminus\{i\}$，
$$
     b_i=J_{ii}+J_{i,C}L_{C,C}^{-1}J_{C,i},\qquad
                        m_i-b_i=1/A_{ii}.
$$
在该真空上拆开点 $i$，保留边副本和其它位置的配对，得到每根都从 $i$ 出发回到 $i$、内部不经过 $i$ 的回线，见[逐根抽样](../plateau/transfer.md#回线逐根抽样)。自边给内部为空的回线。对 $0\le u\le1$，每根独立以概率 $u$ 删去。记剩余半径平方为
$$
       q_i=(1-u)r_i,\qquad
              q_j=r_j-\sum_{\eta\ {\rm 已删}}T_j^\eta
                                      \quad(j\ne i).
$$
$T_j^\eta$ 是该回线在 $j$ 的实际时间。给定删去的回线及其在 $C$ 上的时间，保留的图在 $q$ 上仍为原真空拆开 $i$ 后的律，可以再照原规则补齐。若 $u=1$，直接去掉该点。以 $K_i(u)$ 记半径的这份 Markov 核。

一种等价的读法是[单点分拆](../plateau/site.md#一个抽样分拆)。在点 $i$ 先按相对时间比例选一枚圈。给定它在该点占用的比例 $u$，各根回线独立以概率 $u$ 归给它。确实各回线的归属是按本点降序质量表独立取样，所选圈按同一表另抽一次，故删去这一枚圈对半径的作用就是 $K_i(u)$。这份读法的 $u$ 有 $\operatorname{Beta}(1,\kappa)$ 律。若按各圈相对时间的 $h$ 次幂加权后求和，再按总均值归一，$h>0$，则 $u$ 改服从 $\operatorname{Beta}(h,\kappa)$ 律，由一次取样再乘 $u^{h-1}$ 即得。这里的权是在全体样本上归一。

## 变换所有读数

给定可测实函数 $Y(r)$，先假定其绝对值至多多项式增长，记
$$
           \widehat Y(m)=\frac{\mathscr L(F Y)(m)}{\det L^{-\kappa}} .
$$
对 $0\le u<1$ 有
$$
 \boxed{\quad
    \widehat{K_i(u)Y}(m)=\widehat Y(m'),\qquad
        m'_i=b_i+\frac{m_i-b_i}{1-u},\qquad m'_j=m_j\quad(j\ne i).
       \quad}                                                       \tag{1}
$$
即对乘子里的逆阵作
$$
                 A\ \mapsto\ A-u\,\frac{A_{\cdot i} A_{i\cdot}}{A_{ii}} .
                                                                    \tag{2}
$$
可保留任意实边权测试，只要涉及的有号积分绝对收敛，实际抽样用的图仍须铁磁。

先消去 $m_i$，只变换 $C$ 中的半径。由 $\det L=\det L_{C,C}(m_i-b_i)$，
$$
       \mathscr L_C F(r_i,\cdot)
            =\frac{r_i^{\kappa-1}}{2^\kappa\Gamma(\kappa)}
                       \det L_{C,C}^{-\kappa}e^{r_i b_i/2}.           \tag{3}
$$
指数中每个 $b_i$ 对应一根回线。确实 $L_{C,C}^{-1}$ 给内部避开 $i$ 的普通裸路，乘两头边强，从 $i$ 看两种分向计入 $1/2$ 的权。也可直接在[逐点配对](../../large-charge/universalwire.md#拆点的积分规则)中固定 $i$ 外的配对。$d$ 根半成品接成圈时总因子 $2^d(\kappa)_d$ 正好与本点的积分分母相消，留下按 $r_i^d$ 计的回线。区分各有向步列或在其余点的时间，可先给每类回线加变量，按同一正级数积分。

将指数拆为 $e^{u r_i b_i/2}$ 和 $e^{(1-u)r_i b_i/2}$，恰是各回线独立删除或保留。后者和 $C$ 的真空合并，由 (3) 即为在 $q_i=(1-u)r_i$ 的原配分，外加因子 $(1-u)^{1-\kappa}$。逆变换后得到上述条件律。插入 $Y$，有
$$
     \mathscr L_C [F K_i(u)Y](r_i,\cdot)
       =(1-u)^{1-\kappa}e^{u r_i b_i/2}
                         \mathscr L_C[F Y]((1-u)r_i,\cdot).
$$
再对 $r_i$ 积分并换元，给 $(1-u)^{-\kappa}\mathscr L(FY)(m')$，变换前后的配分因子相消，即得 (1)。秩一逆阵公式给 (2)。在 $u=1$ 时只留无回线的 $C$ 真空和删去的回线，分解本身仍成立。对连续的多项式增长读数，可从 $u\uparrow1$ 取极限。

因此多个位置按任意固定顺序删，变换侧对 $A$ 也按这个顺序更新，后一处的 $A_{jj}$ 用当时的对角元。特别，
$$
                     K_i(u)K_i(v)=K_i(u+v-uv)
$$
在连续多项式增长函数上成立。也可将同一批回线先按 $u$ 删，再对保留者按 $v$ 删。该式不给不同位置的交换性。

## 普通桥与点积

固定实表 $f,g$，令
$$
      G_{fg}(r)=\mathbb E_r(s_f^1s_g^1),\qquad
                  s_f=\sum_j f_j s_j .
$$
由高斯变换 $\widehat G_{fg}=f^{\mathsf T} A g$。记 $G_{fg}^{[i]}$ 为用相同真空配分，保留 $f,g$ 的普通桥完全不经过 $i$ 的质量。则
$$
 \boxed{\quad
             K_i(u) G_{fg}=(1-u)G_{fg}+u G_{fg}^{[i]} .
             \quad}                                                  \tag{4}
$$
确实避开 $i$ 的乘子是 $C$ 上逆阵的双线性型，在 (2) 取 $u=1$ 即得。这里 $G^{[i]}$ 的分母是原图的真空配分，不能把它直接换成删去 $i$ 后的自旋二点。非负窗时右端的下降量恰是 $u$ 乘原桥到过该点的质量。

特别若 $G_{jj}(r)=r_j/N$ 表单位点对，则
$$
            K_i(u) r_j=r_j(1-u\,H_2^r(i,j)).
                                                                    \tag{5}
$$
$H_2^r$ 是当前半径下单位方向的[归一二荷](../plateau/site.md#单点无色圈时间的精确相关算子)，同点取一。由[实际避开 (7)](erasure.md#依次避开及任意标记的真实避开)在半径 $r$ 的版本，$j\to j$ 桥到过 $i$ 的比例恰为 $H_2^r(i,j)$。也可在 (2) 用 $A_{ij}^2/A_{ii}$ 的乘子，再以 $r_i$ 乘回作一次 $-2\partial_{m_i}$，直接得到 (5)。

更一般地，同一普通窗的 $\mathbb E_r(s_f^1)^{2k}/(2k-1)!!$ 的乘子是 $(f^{\mathsf T} A f)^k$，故单点部分删除后是 $u$ 的至多 $k$ 次多项式。各项在有限正半径上连续，可由 (3) 及非负回线积分逐点取逆变换。

## 和独立整点删除的比较

写 $Q_i=K_i(1)$，$Q_S$ 为逐点完整删去 $S$。这与从原真空删掉所有经过 $S$ 的圈，对剩余平方半径取均值，是同一个 Markov 核。事实上单点时所有回线合起来正好是所有经过它的圈在其它点的时间，本点全部删去。剩余给定时间是删点真空。重复同一操作即得，顺序无关。以下普通窗 $f,g$ 非负，简记 $G=G_{fg}$。则 $Q_S G$ 是原桥避开 $S$ 的质量，可由 (2) 反复取完整 Schur 补，或直接用避开主子式。

对 $i\notin S$ 有
$$
  \boxed{\quad
     K_i(u)Q_S G\ \ge\
                   [(1-u)I+u Q_i]Q_S G .
        \quad}                                                      \tag{6}
$$
于是对不同的 $i_1,\ldots,i_m$ 和任意 $0\le u_l\le1$，
$$
  \boxed{\quad
        K_{i_1}(u_1)\cdots K_{i_m}(u_m)G
                 \ \ge\ \int\prod_{l:\,i_l\in V(\omega)}(1-u_l)
                                                        \,d\Pi_{fg}(\omega).
           \quad}                                                   \tag{7}
$$
$\Pi_{fg}$ 是原图指定一对端窗的普通桥，$V(\omega)$ 是真正经过的点集。先从最右边开始把各 $K$ 换成独立随机的整点删除，(6) 允许保留已经换好的右侧各项，左侧的其余因子是正核。最后每个点独立按 $u_l$ 决定是否禁止，就得到 (7)。这个论证用于预先给定的删除表。

为证 (6)，记 $A^{[S]}=(L_{V\setminus S,V\setminus S})^{-1}$，在 $S$ 上补零。令
$$
   p=1-\frac{A^{[S]}_{ii}}{A_{ii}},\qquad
      W_i^{[S]}=
            \frac{(A^{[S]} f)_i(A^{[S]} g)_i}{A^{[S]}_{ii}} .
$$
$W_i^{[S]}$ 是避开 $S$ 且到过 $i$ 的普通桥的变换乘子。将 (1) 的 $m'_i$ 代入 $f^{\mathsf T}A^{[S]}g$，按秩一代换得
$$
          \widehat{K_i(u)Q_SG}
                = f^{\mathsf T}A^{[S]}g
                            -\frac{u(1-p)}{1-u p}W_i^{[S]}.
$$
(6) 左边减右边的乘子因此为
$$
                 u(1-u)\frac{p}{1-u p} W_i^{[S]} .                  \tag{8}
$$
$b_i^{[S]}$ 用删 $S$ 图计算。直接代入 $A_{ii}=(m_i-b_i)^{-1}$ 得
$$
              p=\frac{b_i-b_i^{[S]}}{m_i-b_i^{[S]}} .
$$
分子的裸回线须碰到 $S$，所以 $p$ 有关于边强及 $m_j^{-1}$ 的非负级数。对 $m$ 充分大可展开 $1/(1-up)$。带回径向配分后所有逆变换项非负，在正正交域的连续性见[擦环路变换](erasure.md#避开硬点的擦环)。这证明了 (6)。

## 两处的交叉差

令 $i\ne j$，设 $B_{ij}=(I-Q_i)(I-Q_j)G$，即普通桥同时到过两点的质量。则
$$
    \boxed{\qquad
         uv B_{ij}\ \le\ (I-K_i(u))(I-K_j(v))G
                         \ \le\ (2-u)uv B_{ij} .
           \qquad}                                                 \tag{9}
$$
确实 (4) 给 $(I-K_j(v))G=v(I-Q_j)G$，因此从中项扣去首项的乘子正是
$$
        uv(1-u)\frac{p}{1-up}W_i^{[j]},\qquad
                   p=A_{ij}^2/(A_{ii}A_{jj}).
$$
$\frac{p}{1-p}W_i^{[j]}$ 被 $\widehat B_{ij}$ 逐项控制。为看清这一点，按[两点 Schur 补](site.md#两点-schur-补和本点边数)消去 $i,j$ 以外的点。下式中用 $\rho,\sigma_0$ 表两个局部逆对角，记 $C=V\setminus\{i,j\}$，
$$
      f_i'=f_i+J_{i,C}L_{C,C}^{-1} f_C,\qquad
           \rho=(m_i-b_i^{[j]})^{-1},\quad \sigma_0=(m_j-b_j^{[i]})^{-1}
$$
并类似定义 $f'_j,g'_i,g'_j$。两点间有效边为 $\sigma=J_{ij}+J_{i,C}L_{C,C}^{-1}J_{C,j}$，故 $p=\rho\sigma_0\sigma^2$。直接展开两点逆阵并作容斥，
$$
          \widehat B_{ij}
             =\frac{p}{1-p}(\rho f_i'g_i'+\sigma_0 f_j'g_j')
                 +\frac{\rho\sigma_0\sigma}{1-p}(f'_i g'_j+f'_j g'_i).
$$
各项非负，$\rho f_i' g_i'=W_i^{[j]}$，且 $p/(1-up)$ 逐项不超过 $p/(1-p)$，即得 (9)。

(9) 中 $i$ 在 $j$ 以前。对两个相同比例 $u$，交换次序的差的乘子为
$$
        \widehat{(K_i(u)K_j(u)-K_j(u)K_i(u))G}
            =u^2(1-u)\frac{p}{1-up}
                              (W_i^{[j]}-W_j^{[i]}) .
$$
这里用的是有序更新。两次完整删除交换，两个部分删除一般不可交换。
