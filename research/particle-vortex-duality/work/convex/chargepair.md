# 两种质量下的单极配分比与热场正核

**研究推导，待复核。** 用[异质量和差核](../gauge/pair.md#两个核)和[单极两面比较](upper.md)。固定物理紧集内的整数荷列表，总荷为零。以 $m$ 表逐站的物理质量平方增量，$0\le m\le T_*$。在本页的正核中只对互离的单位荷插入作空间平均。这样可以避开相同格点上两份大荷合并时的发散，且下文由[有限部分的连续性](merge.md)回到所有点表。

## 有限格恒等式

在共同环面取两张质量表 $m_0\le m_1$，两份真空相互独立，$T_i$ 取[共同中心的热场](../gauge/thermal.md#结论)，$\mathfrak f_i$ 为最细真面除以 $g_N$。令 $f\ge0$ 为固定有界紧支热窗，记
$$
     L_i(q)=\mathbb E_{m_i,q} T_i(f),\qquad H_i(q)=H_{m_i}(q).
$$
带荷一律按自己的配分归一。$q=0$ 表无荷，$H_i(0)=1$。有如下以中性整数荷表为指标的半正定核，
$$
 \boxed{\quad
       K_f(q,r)=H_1(q+r)H_0(q-r)
                     [L_0(q-r)-L_1(q+r)] .
 \quad}                                                            \tag{1}
$$
确实取任意整数面串 $s(q)$ 使 $d s(q)=q$，令 $v_q=2\pi P s(q)/g_N$，$P$ 为到闭面的正交投影，含常量模式。给原面整数加该串，扣去完整 Coulomb 能，得到
$$
          H_i(q)=
             \mathbb E_{m_i}\exp[-(v_q,\mathfrak f_i)
                                           -\|v_q\|^2/2] .
$$
在右边同时乘 $T_i(f)$ 就给 $H_i(q)L_i(q)$。因为 $T_i$ 只读模长，换元不改变它。对和差两列用函数
$$
                        F_q(Y)=e^{-(v_q,Y)-\|v_q\|^2}.
$$
相加的一列放 $F_q$，相减的一列放 $F_r$，乘 $T_0(f)-T_1(f)$ 再取期望，即得 (1)。两份串取 $s(q)\pm s(r)$，平方常数按平行四边形等式抵消。和差核允许这些实指数，故有正性。不同串给同一个核。

对固定 $f$ 还有
$$
                      |L_i(q)|\le C_f ,                            \tag{2}
$$
适用于给定紧集内的任意固定有界荷数，含重合及两表的和与差，按每层先送热力学极限、再送 $N$ 的有界上极限理解。具体地，
$$
   \mathbb E_{m_i,q}e^{z T_i(f)}
       =\mathbb E_{m_i} e^{z T_i(f)}
                  \frac{H_{m_i-2ezf}(q)}{H_{m_i}(q)} .
$$
对固定实 $z$，真空指数由[径向序](../gauge/limit.md#热场的全律)用两份齐次端点夹住，后者由[热压强](../gauge/thermal.md#从压强到全部紧支窗)控制。分母用[逐站有界表的下界](readout.md#外部任意有界正质量)，分子只需把质量提高到一份足够大的常数，因而得到一致上界。即使 $m_i-2ezf$ 有负值也适用。这给出 (2)，且对表的变动及由此得到的紧区间积分一致。

## 单位荷的空间平均

设 $\mathbf d=(d_1,\ldots,d_k)$ 各项为 $\pm1$，和为零。各位置取在固定有界且闭包互离的物理小盒 $B_i$ 中。记 $q_{\mathbf x}$ 为格点表，$\int_{\mathbf x}$ 表示在 $\prod_i B_i$ 中按体积元 $\epsilon^{3k}$ 求和，$a=k\Delta_1$。则
$$
 \begin{aligned}
     c\epsilon^{2a}&\le H_1(q_{\mathbf x}) H_0(q_{\mathbf x})
                                   \le C\epsilon^{2a},\\
   \int_{\mathbf x}\!\int_{\mathbf y}
       H_1(q_{\mathbf x}+q_{\mathbf y}) H_0(q_{\mathbf x}-q_{\mathbf y})
                           &\le C\epsilon^{4a}.                     \tag{3}
 \end{aligned}
$$
首行是[分离幂次](upper.md#结论)。第二行只需一个粗的碰撞界。取 $r_i$ 为同盒两站间的格步距离与 $c_0/\epsilon$ 的较小者，再加一。取 $c_0>0$ 充分小于最小盒距。对两种符号都有
$$
         \mathcal D(q_{\mathbf x}\pm q_{\mathbf y})
                         \ge 2\Delta_1\sum_i\log r_i-C .
$$
确实每个 $r_i$ 足够大时，对该盒两个单荷分别保留根点在各自 $r_i/10$ 球内、长度 $l\le r_i^2$ 的回路。各球互离。由[回路根点尾界](../lattice/string.md#每一回路长度的相位损失)，该球外的单荷根点损失至多 $C\sqrt l/r_i$，其它荷在该球内的相位因子与一之差的平方和同样至多 $C\sqrt l/r_i$。这里求和均含回返概率。用 $1-\cos\Phi=|1-e^{i\Phi}|^2/2$ 及 Cauchy–Schwarz，将实际损失换成该单荷的全部根点损失只差 $C(\sqrt l/r_i)^{1/2}$。乘 $1/l$ 求和损失有界。单荷部分由[可和的桥比较](../lattice/fusion.md#逐点常数和全表公式)为 $\Delta_1\log r_i+O(1)$。$r_i$ 有界时只用非负性。

故第二行被积函数至多
$$
         C\epsilon^{4a}
                \prod_i(\epsilon+|\mathbf x_i-\mathbf y_i|)^{-4\Delta_1},
$$
距离用物理单位。按[单荷指数](../lattice/index.md#级数)，$4\Delta_1<3$，以上格和一致有界。特别同点项也在内。没有把 $H_i(2q)$ 估成 $H_i(q)^4$。

## 共同质量变化的比较

令 $\delta_f=L_0(0)-L_1(0)\ge0$。对任意 $|b(\mathbf x)|\le1$，以 $\int_{\mathbf x}\epsilon^{-2a} b(\mathbf x)F_{q_{\mathbf x}}$ 和 $1$ 在 (1) 用 Cauchy–Schwarz，得到
$$
 \left|\int_{\mathbf x}\epsilon^{-2a}b(\mathbf x)
          H_1(q_{\mathbf x})H_0(q_{\mathbf x})
              [L_0(q_{\mathbf x})-L_1(q_{\mathbf x})]\right|
                            \le C_f\sqrt{\delta_f}.
$$
确实对角核的绝对积分由 (2) 和 (3) 控制，且核在 $0,0$ 为 $\delta_f$。允许取括号的符号，用 (3) 首行，
$$
       \int_{\mathbf x}|L_0(q_{\mathbf x})-L_1(q_{\mathbf x})|
                                      \le C_f\sqrt{\delta_f}.       \tag{4}
$$
常数界按 (2) 的量词。特别若质量表都沿 $m_i(u)=m_i+u f$ 变动，$H_{i,u}$ 为对应的余因子，则沿保持两表在 $[0,T_*]$ 内的任一固定有界区间 $I$，
$$
   \int_{\mathbf x}\int_I
      \left|\frac{d}{du}\log
          \frac{H_{1,u}(q_{\mathbf x})}{H_{0,u}(q_{\mathbf x})}\right|du
         \le C_f\int_I\big(\sqrt{\delta_f(u)}+\delta_f(u)\big)\,du .
                                                                    \tag{5}
$$
这是有限环面逐项微分，导数恰为 $[L_{0,u}(q)-L_{1,u}(q)-\delta_f(u)]/(2e)$。对各 $u$ 的极限可以先取统一有界的上极限，或用实质量改权的联合矩收敛。

## 实际周期律与盒内耗尽

取 $t>0$ 为[压强可微点](../gauge/unique.md#结论)，先避开所有固定层的例外集。令 $m_1=t,\ m_0=t\mathbf1_{Q_R}$，$Q_R$ 是以原点为中心、物理边长 $R$ 的立方。则
$$
 \boxed{\quad
     \lim_{R\to\infty}\limsup_N\limsup_n
          \int_{\mathbf x}
          \left|\log\frac{H_t(q_{\mathbf x})}
                             {H_{t\mathbf1_{Q_R}}(q_{\mathbf x})}\right|
                                                         =0 .
 \quad}                                                            \tag{6}
$$
若给两份质量分别加共同的趋零误差，同样成立。证明固定 $L<R$，取 $f=\mathbf1_{Q_L}$，$I=[-t,0]$。对 (5) 右边，先固定 $L,R$ 送周期及细层极限。$m_1$ 端用[联合唯一性](../gauge/unique.md#结论)，$m_0$ 端用[零增量上的局部改权](../diagonal/reconstruct.md#质量参数及局部改权)，两端的共同变化由实指数改权得到。随后 $R\to\infty$，$m_0$ 的热场律也趋于 $m_1$ 的律，见[热耗尽的饱和](../gauge/limit.md#热场的全律)。固定的 $u f$ 改权仍有相同极限，由[局部指数矩](../gauge/thermal.md#从压强到全部紧支窗)及径向序在 $u\in I$ 一致可积。故 $\delta_f(u)\to0$，(5) 右边按上述次序趋零。

在 $u=-t$ 处，较大表是 $t\mathbf1_{Q_L^c}$，较小表是 $t\mathbf1_{Q_R\setminus Q_L}$。故该端的对数比非负且不大于
$$
          \log\big(H_{t\mathbf1_{Q_L^c}}(q)/H_0(q)\big) .
$$
按[内区回到零增量](deplete.md#结论)，在 $R\to\infty$ 后再令 $L\to\infty$，这一上界一致趋零。于是由 (5) 得 (6)。这一步不需要带荷热场满足径向单调，也没有假定两个极限真空使用相同的辅助粗标量律。
