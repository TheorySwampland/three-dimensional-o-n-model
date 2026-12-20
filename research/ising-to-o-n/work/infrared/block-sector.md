# 切面整数荷的分块投影

沿用[单端放荷](../center-plane/cut-charge.md)的长度和记号。以下 $m$ 表示一层上的整数 Fourier 频率表，$w$ 是切面各点的平面外坐标。将横截面任意分为 $k$ 块 $B_1,\ldots,B_k$，对所有长度使用同一分法。令
$$
            b(m)_i=\sum_{x\in B_i}m_x .
$$
给关于取负对称的集合 $A\subset\mathbb Z^k$，$\Pi_A$ 为按 $b(m)\in A$ 保留 Fourier 系数的正交投影。块内可同时保留正负频率。

## 全取块荷零

取 $\Pi=\Pi_{\{0\}}$。比[反向重叠](../center-plane/cut-charge.md#切面记录与实向量)更细的截断代价为
$$
 E_{ab}^\Pi=\log\frac{\langle g_a,T^\ell u_b\rangle}
                            {\langle\Pi h_a,T^\ell u_b\rangle}.
$$
用[圆周增边](../center-plane/radial-cut.md#圆周增边)的 $W_H,W_G,\tau$，有
$$
 \boxed{\quad
   C_{ab}\le E_{ab}^\Pi
       \le\log\frac{\tau(W_G)}{\tau(W_H)}
                    +\frac k2\log S+C_\beta k .
 \quad}                                                               \tag{1}
$$

固定包括切面在内的全部平面外坐标。左、右两侧分别用切面的一半层内边。对左侧角积分逐个切面频率应用[带荷几何平均 (2)](../center-plane/radial-cut.md#逐荷的几何平均)，在与真实无源右侧配对时保留投影条件。将平面外坐标重新积分，由 Cauchy，先平均再取几何平均只会增大左边。故 (1) 右侧只须证明给定所有平面外坐标的**无源**圆周图上，切面表满足
$$
                    \Pr\{b(m)=0\}\ge e^{-C_\beta k} S^{-k/2}.          \tag{2}
$$
的确，(2) 给出原整柱无源配分乘 $\tau(W_H)$ 再乘 (2) 右侧的下界，转移首值的归一化在比值中相消。左侧不等式来自删掉的项非负。

给各块实角 $\alpha_i\in[-\pi,\pi]$。特征函数 $\mathbb E e^{\mathrm i b(m)\cdot\alpha}$ 是在左半柱的切面角中加这些角后和右半柱相接的配分比。它作为真实带相位差的圆周积分处处为正。由 Jensen，在原无源律中写作用量差的均值，正弦项由整体共轭为零。只改变入射切面的 $O(S)$ 个因子，每条边强至多 $\beta$，故
$$
        \mathbb E e^{\mathrm i b(m)\cdot\alpha}
              \ge \exp(-C_\beta S \max_i|\alpha_i|^2).
$$
在 $|\alpha_i|\le S^{-1/2}$ 上积分即得 (2)。

## 对应的分子

在两侧同延伸图上写
$$
 \begin{aligned}
       Z^{\Pi}_{a,j}
         &=\lambda^{j+2aL}
                  \langle\Pi\bar g_a,T^\ell\Pi g_a\rangle,\\
       J^{\Pi}_{a,j}
         &=\log Z^{\Pi}_{a,j}+P(j+2aL)-2F_{aa}.
 \end{aligned}
$$
这里 $\Pi$ 可以是任一使所用配对都正的 $\Pi_A$。$Z^\Pi$ 是两端同种源都在、两道切面分别施加该约束的配分。对投影后的实向量有
$$
                 M_\ell(\Pi h_a,u_a)
                            \le J^{\Pi}_{a,j}+2 E_{aa}^\Pi.          \tag{3}
$$
这由[非负 Fourier 核上的 Cauchy](../center-plane/cut-charge.md#切面记录与实向量)给出
$\langle\Pi h_a,T^\ell\Pi h_a\rangle
 \le\langle\Pi\bar g_a,T^\ell\Pi g_a\rangle$。
所有柱长使用相同向量即可。代 (1)、(3) 到[两次移动切口](../center-plane/cut-charge.md#两个起始长度)，全取块荷零时就有
$$
 \begin{aligned}
       0\le P(L)+P(3L)-2P(2L)
       \le C D+C k\log(2L)
           +C\sum_{j\in{\cal J}}\mathbb E_\xi\left[
                 \sum_a(J^{\Pi}_{a,j})_+
                +\sum_{a,b}\log\frac{\tau(W_G)}{\tau(W_H)}\right].
 \end{aligned}                                                        \tag{4}
$$
例如边长 $r\gg\sqrt L$ 的正方块有 $k\log(2L)=o(D\log L)$。这里 $J^{\Pi}_{a,j}$ 仍可粗界为 $2R_a$，因为去掉投影只会增加有两端源的配分。要利用分块还需要在此分子中另作估计。

## 保留少数对称原子

若已能估计 $C_{ab}$ 本身而无[左半柱圆周增边](../center-plane/radial-cut.md)的相应上界，还有另一种选择。对固定 $a,\xi$，可取至多 $2|\mathcal J|$ 个对称原子 $\{b,-b\}$ 的并 $A_a$，令 $\Pi_a=\Pi_{A_a}$，使所有所需 $j,b'$ 同时满足
$$
            C_{ab'}\le E_{ab'}^{\Pi_a}
                  \le C_{ab'}+C_\beta k\log(2L).                      \tag{5}
$$
此处 $b'$ 为右延伸指标，原子向量 $b$ 可全取 $\sum b_i=0$。选择可以依赖 $\xi$，但对固定 $a,\xi$ 后得到同一向量 $\Pi_a h_a$。故 (3) 和后面的移动切口仍可使用，前提是另行估计相应分子。

先说明只需考虑 $\sum_x|m_x|\le L^8$。对右侧向量 $T^\ell u_{b'}$ 的 Fourier 展开，取所有切面角分量独立沿虚轴移动距离一，方向按频率符号选取，可得
$$
            \widehat{T^\ell u_{b'}}(m,w)
                  \le \exp(C_\beta S L-\textstyle\sum_x|m_x|).
$$
这里只用右侧无源及柱长 $O(L)$。对数首值的绝对值为 $O_\beta(S)$，由对单层核逐点取上下界可见。

在左原端面把 $\bar z$ 乘 $e^{-s}$、$z$ 乘 $e^s$，取 $s=\log(2+\xi)$，至 $I$ 线性回零，之后包括切面保持为零。在左延伸上保持同一 $s$。每步之差至多 $C s/L$，由参数 $\xi$ 的范围，在大 $L$ 上其双曲余弦至多 $L$。近带每点正源只有一。故将左向量的角积分移线并取模，得 $\widehat g_a(m,w)\le \exp(C_\beta S L^2)$。这同样上界 $\widehat h_a$。分母 $\langle h_a,T^\ell u_{b'}\rangle$ 的零表项至少是 $\exp(-C_\beta S L)$，因为两半各自只留全零角箭表和零源表，余下实作用及首值归一化都有这一量级的下界。因此删掉 $\sum|m_x|> L^8$ 的项损失不到一半。这里用到
$$
   \sum_{\sum |m_x|> L^8}e^{-\sum |m_x|}
         \le e^{-L^8/2}\left(\sum_{l\in\mathbb Z}e^{-|l|/2}\right)^S .
$$

余下的对称原子数至多 $(2L^8+1)^k$。每个 $j,b'$ 各保留质量最大的一个对称原子，取它们的并，分母至多损失 $2(2L^8+1)^k$ 倍。这就得到 (5)。出现并列时可按预定次序打破并列，得到可测选择。
