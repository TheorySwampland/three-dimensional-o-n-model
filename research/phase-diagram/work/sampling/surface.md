# 任意外自旋下低于面积阶的采样

研究推导，待复核。沿用[任意点集的输运](sparse.md)的假设与 $\theta,a,b,c$。三维最近邻，任意固定有限 $N\ge2$，$m_*(\beta)=0$。取 $\pi$ 为平移不变零场态，$\mathcal P_R$ 为 $Q_{4R}$ 上所有原模型 Gibbs 核及其任意混合。特别地任意全格 Gibbs 态限制于此都在 $\mathcal P_R$ 内。取
$$
     \sigma=\frac{b}{1-b},\qquad B_R=R^{2-\sigma}.
$$
若只用共同的 $\theta=3/64$，即可取 $\sigma=9/10231$。

## 结论

对 $R\ge2$，有
$$
 \boxed{\qquad
     \sup_{\eta,\zeta\in\mathcal P_R}
              D(\eta_{Q_{2R}}\Vert\zeta_{Q_{2R}})
                      \le C B_R .
 \qquad}                                                        \tag{1}
$$
任取非空 $A\subset Q_R$，记 $n=|A|$。可取 $\eta,\zeta$ 的一份耦合使 $A$ 上不等自旋的期望数至多 $C n(B_R/n)^c$。更一般地，取 $K\subset Q_R$ 非空，不必连通，则
$$
    \boxed{\quad
    \sup_{\eta,\zeta\in\mathcal P_R}
       \frac1n\sum_{x\in A}
           \|\eta_{x+K}-\zeta_{x+K}\|_{\rm TV}
                 \le C |K| (B_R/n)^c .
    \quad}                                                     \tag{2}
$$
故固定窗只要求 $n/B_R\to\infty$，例如 $n\ge R^{2-\sigma/2}$ 时仍有幂次速率。对任一 $\epsilon>0$，偏差超过 $\epsilon$ 的中心数为 $O_{K,\epsilon}(B_R)$，一致于两份任意边界。即使允许各窗口中心作不同的内部正交旋转，与 $\pi$ 比较时距离也不变。

[Goel，定理 11.1](https://zenodo.org/records/25484460/files/xy_heisenberg_continuous_transition_v1.pdf#page=20)在三维对 $N=2,3$、$0<\beta\le\beta_c$ 取至少 $a_0 R^2$ 个中心。这里保留其先用整盒耦合选择薄层、再采样的做法，用[正场投影与符号的输运](sparse.md#结论)代替有限编码，允许各层预算反复使用。本地的[表面积以下相对熵](../../../ising-to-o-n/work/os/vector/surface.md)在所有分量数已给出 $o(R^2)$ 和两个独立平移下的唯一性。(1)–(2) 的改进在于严格幂次和低于面积阶的任意点集。Goel 这项平均结论在其[配套形式化范围之外](https://github.com/david44hello/paper_xy_heisenberg_continuous_transition/blob/89ea0f5e6550058334c6b799cef09db5001f4281/lean/README.md#L19-L25)。[同向外边界的结论](https://arxiv.org/pdf/2612.26587v1#page=4)不参与任意外界的估计。

## 在同一个外盒内迭代

在 $2R\le j\le3R$ 记 $d_j$ 为 (1) 左侧用 $Q_j$ 代替 $Q_{2R}$ 时的值。改动穿边作用及其归一化因子给 $d_j\le C R^2$。取 $2R\le i<j\le3R$。先与 $\pi_{Q_j}$ 比较，再粘合[整盒输运 (2)](sparse.md#结论)给出的两份耦合，得到 $Q_j$ 上不等点数期望至多
$$
              C R^3\big[R^{-\theta}+(d_j/R^3)^b\big].
$$
在 $i\le k<j$ 之间选一个确定的 $k$，使 $Q_{k+1}\setminus Q_k$ 上不等点数期望至多为此数除以 $j-i$。给定这层各自的自旋后，两份内部边缘都是原 Gibbs 核。若层上有 $m$ 处不同，两个核间相对熵至多 $C m$。对耦合层律用联合凸性并限制到 $Q_i$，得
$$
         d_i\le \frac{C R^3}{j-i}
                     \big[R^{-\theta}+(d_j/R^3)^b\big].            \tag{3}
$$
这里只在选定一层以后使用各自的条件律，不对原耦合给定两层样本后的内部条件律作要求。

令 $k_l=3R-\lfloor R2^{-l}\rfloor$，$0\le l\le L=\lfloor\log_2 R\rfloor$，相邻间距至少 $c_0R2^{-l}$。置 $Y_l=\max(1,d_{k_l}/B_R)$。由 $\sigma=b(1+\sigma)<\theta$，(3) 给
$$
               \log Y_l\le C(1+l)+b\log Y_{l+1}.
$$
因此 $\log Y_0\le C\sum_{l\ge0}(1+l)b^l+C b^L\log(2R)\le C'$，即得 (1)。

## 读稀疏窗

对 $A$ 直接在两份律上用[稀疏输运 (2)](sparse.md#结论)及 (1) 的数据处理，再经 $\pi_A$ 粘合。对 (2) 则分别给每个 $y\in K$ 在 $A+y$ 上作比较还不能同时耦合窗口。改为在并集 $U=A+K$ 上取同一份耦合。此时 $|U|\le n|K|$，每处不等最多影响 $|K|$ 个窗口。为得到 (2) 中仅一次的 $|K|$，保留每个点的出现次数作为权重。下段给出所需的带权版本。

给有限点集 $S$ 上非负权 $w$，$W=\sum_i w_i>0$，$w_*=\max_i w_i$。任取 $\lambda$，写 $d=D(\lambda\Vert\pi_S)$。则
$$
      \inf\mathbb E\sum_{i\in S} w_i\mathbf1_{\{s_i\ne s'_i\}}
                 \le C W(w_*d/W)^c .                              \tag{4}
$$
这里不能为每层权值取不同的耦合。以下直接沿[无权证明](sparse.md)走一遍，记 $\delta=w_*d/W$，只须考虑 $0<\delta<1$。

给任何有限非负权 $q$，总和 $Q>0$，最大值 $q_*$。在棋盘估计中改用逐点场 $h q_i/q_*$，其增压至多为 $C h^{1+\alpha} Q/q_*$。投影输运的点权就是这些场强。取 $h=(d q_*/Q)^{1/(1+\alpha)}$，在 $dq_*/Q\le1$ 时得到同一耦合上的
$$
       \mathbb E\sum_i q_i(|z_i-z'_i|+|r_i-r'_i|)
                          \le C Q(dq_*/Q)^a .                     \tag{5}
$$
大比值用平凡界。振幅截断只需按权取平均，因第二边缘仍是 $\pi$。

**用分格保留条件熵的权重。** 先证加权弦长版，仍把 $\lambda$ 按相对 $\pi_S$ 的密度延拓到全格。取整数 $\ell\ge3$，沿三根轴每隔 $\ell$ 层留一层网格壁。固定平移后，壁外各开格 $D$ 都是边长 $\ell-1$ 的立方体。只取 $w_D=\max_{i\in D}w_i>0$ 的格。令 $q$ 在每个这样的格上恒为 $w_D$，其余取零。则 $q_*\le w_*$ 且 $Q\le \ell^3 W$。用 (5) 耦合所有被取格的投影，再补齐这些格以外两份各自的全自旋。壁上的弦长暂直接按二计。没有被取格时只需此步。

在给定投影和格外数据后，$\pi$ 的符号核按格为乘积。按任意顺序逐格耦合。给第一份过去的符号后，记其下一个格的条件律为 $\eta_D$。与第一份投影、第一份外部下的原 Ising 核比较，条件相对熵取全平均后按格求和至多为 $d$，因为参考核是乘积。再将该核的内振幅改成第二份的，得到 $\sigma_{*,D}$。故
$$
   \sum_D w_D\mathbb E D(\eta_D\Vert\sigma_{*,D})
                  \le w_*d+C\sum_i q_i\mathbb E|r_i-r'_i|
                  \le C W\ell^{3(1-a)}\delta^a.
$$
每次对第二份使用其原核，不读过去。于是逐格取最优耦合确实保留两份边缘。

在格 $D$ 内用[符号比较](sparse.md#只在内区比较符号)，把该处的 $A$ 换成
$\sum_{i\in D}(w_i/w_D)r'_i\sigma_i$，输运距离也取相同权重。因各权重至多一，上下核仍只需全格内加场 $\pm t r'_i$。将所得费用乘 $w_D$。记 $j_i$ 为 $i$ 到最近网格壁的最大范数距离。距壁至少三时，可使用半径 $j_i-2$ 的[正边界估计 (5)](sparse.md#正边界符号的平均)，其余用平凡界。因此格内符号费用求和，补上 (5) 的投影和振幅费用及壁上的直接费用，加权弦长总和至多为
$$
      C W\left[t^{-1}\ell^{3(1-a)}\delta^a+t^\alpha\right]
                         +C\sum_i w_i(1+j_i)^{-\theta}.
$$
网格平移在一个周期上平均时，每个 $j_i$ 的任一给定值的概率至多 $6/\ell$。故可固定一种平移使末项至多 $C W\ell^{-\theta}$。取 $\ell$ 与 $\delta^{-a/(4-3a)}$ 同阶，$t=\ell^{-(1-\theta)}/2$，得到 $C W\delta^c$。

最后为支付两轮[独立集热浴](sparse.md#使自旋完全相等)，在弦长比较中预先把 $w_i$ 换成 $\sum_{|x-i|_1\le2}w_x$，总和与最大值只增大常数倍。每轮逐点 Pinsker 的带权费用至多 $C\sqrt{W w_* d}$，由 Cauchy 及条件熵链式得到。单点核的邻点变化已由加厚后的权重支付。于是 (4) 成立。

对 $S=A+K$ 取 $w_i=\#\{x\in A:i\in x+K\}$。则 $W=n|K|$，$w_*\le|K|$。将两份律分别按 (4) 与 $\pi$ 耦合后粘合，不等的窗口数至多为带权不等点数。代入 (1) 得 (2)。

## 还能从哪些中心取样

固定 $K$、$\epsilon>0$。将 $A$ 取成 $Q_R$ 内窗口总变差至少 $\epsilon$ 的全部中心，代入 (2) 即得上述异常点计数。若全格态 $\eta$ 在某个固定窗口与 $\pi$ 相距 $\epsilon$，则具有相同偏差的平移在任一半径 $R$ 的立方盒内至多有 $C_{K,\epsilon} R^{2-\sigma}$ 个。这也适用于平移后逐次用不同内部正交变换、只要求在该窗口回到距原态 $\epsilon/2$ 以内的平移，常数中把 $\epsilon$ 降为一半即可。

在[分离层 Fisher 判据](../interface/fisher.md#可直接检验的层律)中，(1) 还将充分条件中的 $2\log L$ 降至 $(2-\sigma)\log L$，必要条件 (3) 中的 $4\log L$ 降至 $(4-2\sigma)\log L$。这是在积分 $\log d_r$ 时只改用新的上界。

指定单点或一条直线的基数仍可能比 $B_R$ 小。以上没有证明任意 Gibbs 态唯一。
