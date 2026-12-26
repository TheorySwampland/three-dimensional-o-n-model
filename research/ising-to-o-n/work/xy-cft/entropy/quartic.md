# 白报告边缘的四阶空间模量

**研究推导，待复核。** 沿用[整半空间的预测模量](swell.md)，$1<q=2\Delta<3/2$，$\gamma=3/2-q$，$P_b$ 给出 $t<b$ 的全部实际白报告。与该文同样，不用柱曲率和单盒恢复。下面在三维薄层的许多不同位置上**同时**估计旧报告的条件矩，随后使用[按振幅选择后验份数](../concentration/sample.md)。

## 结论

对任意 $0<r<\gamma$，当 $t_x,t_y\ge b-C_0|x-y|$ 时，
$$
          \boxed{\quad
          \|P_b(\Phi^a(x)-\Phi^a(y))\|_4\le C_{r,C_0}|x-y|^r.
                  \quad}                                           \tag{1}
$$
允许任意降级及无界截面。由[二阶下界](swell.md#不可增大的指数)，在面上空间位置处 $\gamma$ 也不可增大。此外，给定 $2\le p\le4$，有
$$
        \|(P_d-P_{-d})\Phi^a(0)\|_p
                      \le C_{p,r}d^r,\qquad
                       0<r<\min(\gamma,1/p),\quad 0<d\le1 .         \tag{2}
$$

## 典型旧报告上的所有稀疏子表

取[同一侧的三维表](swell.md#同一侧的三维位置表)中的 $B_i$，每枚为 $K$ 个平行位移差作用在一枚模至多一的等时磁读数上。$e$ 为这些位移的共同法向，各位移至多 $C h$，$0<h<1$。以下先把 $B_i$ 乘 $2^{-K}$，仍记作 $B_i$，使 $|B_i|\le1$。固定 $0<\alpha<1$，取 $D\ge8h^\alpha$，$t_i\ge-D/2$，改在三维间距至少 $h^\alpha$ 的 $n$ 个位置上读数。给定 $J>0$，可取 $K$ 充分大，使所有无重复非空子集 $I$ 同时有
$$
           \left\|P_{-D}\prod_{i\in I}B_i\right\|_2
                            \le h^{5J|I|} .                         \tag{3}
$$
确实，平方用关于 $t=-D$ 的镜面反射，按[孤立点的各自复圆](../isolation/normal.md#复时间可在孤立点各自移动)，所有点和镜像点的邻距至少 $h^\alpha$，故每枚付 $C_K h^{K(1-\alpha)}$。先固定 $K$ 再缩小 $h$。

取 $m_*=\lceil n h^J\rceil$。除旧报告概率至多
$$
              \sum_{m=m_*}^n\binom nm h^{6J m}
                      \le \sum_{m=m_*}^n(e h^{5J})^m                 \tag{4}
$$
之外，对每个 $|I|\ge m_*$ 有
$|P_{-D}\prod_{i\in I}B_i|\le h^{2J |I|}$。
这是 (3)、Chebyshev 及并界。称其余为好旧报告。固定 $h$ 时，(4) 随 $n\to\infty$ 趋零。

在任一好旧报告上，同时对任意子集 $I$、确定符号 $\sigma_i\in\{-1,1\}$、$0\le z\le1$，有
$$
      \log E\!\left[\exp\!\Big(z\sum_{i\in I}\sigma_i B_i\Big)
                                     \,\middle|\,Y_{t<-D}\right]
          \le C z^2|I|+ C_J n h^J\log(2/h) .                        \tag{5}
$$
这里只需 $n h^J\ge1$。确实，每项用 $e^{z\sigma B}\le 1+z\sigma B+2z^2$，右边非负。提出 $(1+2z^2)^{|I|}$ 后展开不同指标的乘积。大小 $\ge m_*$ 的项合计至多 $\exp(n h^{2J})$；小项只付 $\sum_{m<m_*}\binom nm$，其对数至多 $C_J n h^J\log(2/h)$。这就是 (5)。特别没有用条件独立性把同一份旧后验中的各个 $B_i$ 分开。

## 随振幅选择抽样份数

取[一整层的位置平均](swell.md#用一层的位置数吸收其厚度)的 $d,t_*$ 和 $D=8(d+h^\alpha)$，以 $B_i$ 为同一归一读数的平移。仍在 $[t_*-D/4,t_*]\times[-L/2,L/2]^2$ 取表，此时 $n\gtrsim L^2 D h^{-3\alpha}$。在旧报告后加读 $S=(-D,0)\times[-L,L]^2$，记预测为 $P_S$。给定旧报告时，设 $\Lambda_k$ 为旧后验独立抽样 $k$ 次的律，$Q_k$ 为平均增读资料后的新后验独立抽样 $k$ 次的律。按[增读的后验熵](swell.md#先估真实增读的后验熵)保留 $k$ 份，得
$$
                 E\,D_{\rm KL}(Q_k\Vert\Lambda_k)
                              \le C k^2 L^2 D A(D).                 \tag{6}
$$
相对熵按旧报告平均，仍先在有限表上使用[多份抽样 (3)](posterior.md#两类观测)再取极限。

取 $h^2\le u\le1$，$k=\lceil C_J u^{-2}\log(2/h)\rceil$，常数取充分大。令 $\bar B_i$ 为 $k$ 份抽样的经验均值，$N_u$ 为 $|\bar B_i|\ge u/2$ 的位置数。对好旧报告，在 (5) 取 $z=c u$，由 $k$ 份独立及确定符号的并界，
$$
       \Lambda_k\{|\bar B_i|\ge u/2\ (i\in I)\}
            \le h^{J|I|}\exp\{C_J k n h^J\log(2/h)\}.
$$
展开 $e^{N_u}$ 为各位置因子之积，故
$$
         \log E_{\Lambda_k} e^{N_u}
                        \le C_J k n h^J\log(2/h) .
$$
对坏旧报告用 $N_u\le n$ 即可。按旧报告作熵变分后平均，结合 (4)、(6)，得到
$$
    \frac1n E E_{Q_k} N_u
       \le C k^2 h^{3\alpha} A(D)
             + C_J k h^J\log(2/h)
             +\sum_{m=m_*}^n(e h^{5J})^m .                          \tag{7}
$$
反过来，给定增读后的资料，若 $|P_S B_i|\ge u$，则 $k$ 次抽样中该位置被计入的条件概率至少为 $1/2$，因为 $|B_i|\le1$，$k u^2$ 足够大。由 (7) 上盖 $n^{-1}\sum_i\Pr(|P_S B_i|\ge u)$ 的一半。

按 $4u^3$ 积分，$u<h^2$ 时付 $h^8$。取 $J=16$，对固定 $h,d$ 令 $L\to\infty$。和[二阶的位置比较](swell.md#用一层的位置数吸收其厚度)相同，在每个位置都能生成从 $x_*$ 一起平移的任意固定横截面的 $t<0$ 报告。只在得到四阶平均以后使用 Jensen，避免把预测大小的尾概率当作对资料单调。最后扩大该固定横截面，即得
$$
         \boxed{\qquad
           \|P_0 B_*\|_4^4
              \le C_\alpha\big(h^{3\alpha}\log^3(2/h)\,A(D)+h^8\big).
          \qquad}                                                   \tag{8}
$$
可恢复 $B_i$ 的 $2^K$ 常数。估计中 $K$ 由 $\alpha,J$ 确定。

## 位置和预测时间

对 $0<s<\gamma$，由[二阶增量 (1)](swell.md#结论)知 $A(D)\le C_s D^{2s}$。将 (8) 用于 $h^\Delta$ 乘归一磁窗，按[平面切片及三维重构](swell.md#从一圈增量改进下一次上界)先截到 $C\sqrt{\log(2/h)}$ 再取差，四阶截裁余量同样可任意幂小。用该文的 $H_h$，则在 $t_x\ge-d$ 时，
$$
   \|P_0 H_h(x)\|_4+h\|P_0\nabla H_h(x)\|_4
        \le C_{s,\alpha}
            \log^2(2/h)\, h^{3\alpha/4-\Delta}
                                (d+h^\alpha)^{s/2}.                 \tag{9}
$$
可取 $\alpha$ 充分接近一，使 $3\alpha/4>\Delta$。将 $s$ 取近 $\gamma$，则
$$
                    r_* = 3\alpha/4-\Delta+\alpha s/2
$$
可以任意接近 $\gamma$。$|x-y|=d$，$t_x,t_y\ge-C_0d$ 时，对 $h<d$ 在两端直接求和，对 $h\ge d$ 用导数多付 $d/h$，得 (1)。

对 $2\le p\le4$ 及 $h\ge d$，由凸性有
$$
 \begin{aligned}
    c_p\|(P_d-P_{-d})H_h(0)\|_p^p
        &\le\|P_0 H_h(-d,0)\|_p^p-\|P_0 H_h(d,0)\|_p^p\\
        &\le C_{s,\alpha,p}(d/h)
                   \log^{2p}(2/h)\,h^{p r_*}.
 \end{aligned}
$$
首步用 $|a+b|^p\ge|a|^p+p|a|^{p-2}a b+c_p|b|^p$，取 $a=P_{-d}H_h(0)$、$b=(P_d-P_{-d})H_h(0)$，一次项平均为零，再平移。次步对时间平移后的范数幂求导，用 (9)。低频同理付 $O(d)$。取 $p$ 次根并对 $h\ge d$ 相加，再用 (9) 对 $h<d$ 的两端直接求和，得到 (2)。这个时间增量的上界在 $p\gamma>1$ 时没有给出与 (1) 相同的指数。
