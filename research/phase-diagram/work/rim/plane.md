# 只测一条带时每步可以抹掉带外全部角度

**研究推导，待复核。** 用[分块重抽的分部 (3)](refresh.md#只在块内支付角度修正)、[整排带预算 (3)](sieve.md#整排带的预测预算)。每条带单独定义一套重抽。只在测量带上的角移需要估计，允许在**每一步**抹掉带外的全部角度。最终似然也只在带的另一部分读出。带内每次抹去的点数可取 $n^\delta\log n$ 的量级，允许散在任意位置。

## 只用给定部分报告后的质量

取[分块重抽的有限图](refresh.md#非负权)和 $d\ge2$，固定非空 $D$，用非空组 $B$ 划分 $D$，组内点数至多 $k$。在 (1) 中取
$$
       A_i=D^c\quad(i\notin D),\qquad
             A_i=D^c\cup B\quad(i\in B).
$$
固定 $q\in(0,2]$，在 $D$ 上报告 $O_j=\sqrt q\,s_j+\xi_j$，各噪声独立标准实高斯。记 $B(i)$ 为 $i$ 所在组，$\mathcal D_i$ 为 $D\setminus B(i)$ 上的全部报告。取
$$
   W_i=E\left[a_i+b_i/x_i\mid\mathcal D_i\right]\quad(i\in D),
$$
其中 $a_i,b_i$ 属于 (1)，角积分后的质量由该页 (2) 给出。在 $\mathcal D_i$ 中连 $B(i)$ 上的半径和其它坐标也未保留。

对有界光滑 $Q(O)$，设其梯度有界。则
$$
   \boxed{\quad
     |E[(\ell\cdot Y)Q(O)]|
       \le C e^{Cqk}\sqrt{q k}
          \sum_{i\in D} E\left[
                     W_i\left(E[|\nabla_{B(i)}Q|^2\mid\mathcal D_i]
                                 \right)^{1/2}\right].
     \quad}                                                         \tag{1}
$$
右端只用了报告上的导数。常数仅取决于维数和场与边的上界，不涉及块外角图的混合率。

事实上固定 $i\in D$，先固定 $D\setminus B(i)$ 的报告。按实际条件律，余下报告的分布是方差为单位阵、均值在半径 $\sqrt{qk}$ 内的高斯混合。任意一个均值在同一球内的标准方差高斯，相对于这份混合的密度二阶矩至多 $e^{4qk}$，由密度倒数的凸性和两个高斯的密度比公式即得。故将 $Q$ 只对 $B(i)$ 上的噪声平均后，作为本组自旋的函数 $F$，在整组欧氏单位球的乘积上有
$$
      \sup |\nabla_{s_B} F|\le
            \sqrt q\,e^{2qk}
                 (E[|\nabla_{B}Q|^2\mid\mathcal D_i])^{1/2}.
$$
在分部式 (3) 的第 $i$ 项即可使用这个平均。具体先整体对 $Q$ 的全部噪声平均后分部，再在第 $i$ 项将本组外的噪声还原。径向项的速度至多为 $b_i/x_i$。角度项将 $F$ 换成 $F-P_i^x F$，本组外的实际报告均未变，模至多 $2\sqrt k$ 乘上式的梯度界。$|C_i|$ 的条件均值至多为 $C W_i$，因 $P_i^x$ 的更新保持 $\mathcal D_i$，且 $|Z_i\cdot L_i|\le C_0 x_i$。$i\notin D$ 的角项为零，径向项也为零，得到 (1)。

## 实际柱上的必要条件

沿用[逐点弱报告的实验](sieve.md#实验)，特别是同一张实际柱、$\ell=L$ 或 $R$、相应对端的 $F_R$ 或 $F_L$、$\lambda=n^{-\delta}$、带宽 $m\asymp\lambda^{-1}\log n$、带 $D_j$、均匀的 $j$、在 $[\lambda,2\lambda]$ 对数均匀的 $q$ 和带中均匀的 $i$。取
$$
           0<\delta<2\theta,\qquad
             k=\lfloor c_0 n^\delta \log n\rfloor .
$$
每条带任取至多 $k$ 点一组的确定分划，再分别作上一节的重抽，$D=D_j$。$d$ 也可任取 $2\le d\le N-1$。用 $P$ 表以上抽样同真实报告的联合律，写
$$
    g_i=\left(E[|\nabla_{B(i)}Q_{j,q}|^2\mid\mathcal D_i]\right)^{1/2}.
$$
若 $m_*=0$ 且自由盒固定中心有平移异常，则
$$
 \boxed{\quad
     P W_i\lesssim n^{-2\theta}\log^{2\theta}(2n),\qquad
       P g_i^2\lesssim k n^{-2},\qquad
       P(W_i g_i)\gtrsim \frac{e^{-C\lambda k}}
                         {n\sqrt{\lambda k}\log^2(2n)} .
       \quad}                                                       \tag{2}
$$
事实上，带和其邻层上 $a_i$ 的无条件均值只计邻点 $b_j$，其均值为 $(K\ell)_j$。$b_i/x_i$ 用[去掉一个根半径](side.md#只读一道高斯切口)。按[整柱小场](side.md#实际柱与强场的截断)得第一条。第二条将[报告梯度预算](sieve.md#整排带的预测预算)中的每个位置至多重计 $k$ 次。第三条是因每条带每个精度有 $E[(\ell\cdot Y)Q_{j,q}]\gtrsim n/\log(2n)$，代入 (1) 再除以 $C e^{C\lambda k}\sqrt{\lambda k}|D|$。

固定 $0<\eta<2\theta-\delta$，取 $c_0$ 充分小。由 (2) 可得更精确的范围
$$
     P\left[ W_i^2\mathbf1_{\{W_i>n^\eta\}}\right]
                \gtrsim \frac{e^{-C'\lambda k}}{\lambda k^2\log^4(2n)} .
                                                                    \tag{3}
$$
事实上 Cauchy 给低值部分
$P[W_i g_i\mathbf1_{\{W_i\le n^\eta\}}]\le C n^{\eta/2-\theta-1}\sqrt{k}\log^\theta(2n)$。从而在抹去一整个组的报告后，同一端的重抽权仍须有大后验。两端各自成立，不要求两端用同一组。

## 改成逐组的一条密度

(1) 的右端也可把每组各 $W_i$ 合并成组平均。若各组大小介于 $k/2$ 和 $k$ 之间，$W_i$ 换成
$$
       \bar W_B=|B|^{-1}\sum_{i\in B}E[a_i+b_i/x_i\mid O_{D\setminus B}]
$$
后 (2) 逐式不变，因 $g_i$ 同组相同。(3) 于是对 $\bar W_B$ 仍成立。对每个点的 $b_i$，其初始路及退半径的联合律没有变。每次恢复时重抽的是**所有带外角**并在落点在带内时另加所在整组。若能控制这种角更新后的组平均二阶矩到 $o(e^{-C'\lambda k}/(\lambda k^2\log^4(2n)))$，便可排除异常。这里并未把路径恢复后的角律当作最终全图 Gibbs 律。
