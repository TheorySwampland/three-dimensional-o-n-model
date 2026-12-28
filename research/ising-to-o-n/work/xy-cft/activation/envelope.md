# 用代数衰减的时间权选最高矩的峰

**研究推导，待复核。** 取[单矩判据](../sixshell/summation.md#充分的单一输入)在任一磁聚点 $Q$ 的规则、$D_i,x_i,p_i,z_i,u_i,f$。取 $N<\rho\le N+1,\ \rho\ge2$，并在中间插入两个数
$$
                    N<\beta<\alpha<\rho .
$$
$h$ 恒零时仍按 $N=1,\ f=0$ 理解。先用固定的深度上限 $t_i^\xi$，$\xi>0$ 足够小。设 $\delta>0$ 充分小，特别 $\delta<\alpha-\beta$。下文只要求这个时间指数为正。

## 结论

若 W 失败，可取趋于 $Q$ 的实际时刻列 $i$，$d=D_i>0,\ d\to0$，使
$$
 \boxed{\begin{aligned}
         |f(x_i)|&=o(d^\beta),\\
         D_{i+j}+|f(x_{i+j})|^{1/\beta}
                     &\le C_\delta d\qquad(|j|\le d^{-\delta}/2).
 \end{aligned}}                                                     \tag{1}
$$
全段磁律一致趋于 $Q$，两端的实际余量及 $t_i^\xi$ 乘 $d^\delta$ 趋于无穷。第二行用每处自己的实零层参照。以任一处为中心，另在其固定倍数 $\log(\mathrm e/d)$ 步内共用这一处的参照时，上盖仍为 $d^{1-o(1)}$。在半宽 $d^{-\delta}/3$ 内，
$$
            |x_{i+j}-z_{i+j}|\le C d^{\beta/N},\qquad
                           |u_{i+j}|\le C d^\beta .                \tag{2}
$$
区别在于，下面允许把一处正常步的原函数增量分给附近许多小步。只在固定时间上运送 $f$ 的主项不能支持 (1) 的长度。

## 时间上盖

沿用[同一份参照的根距离估计 (2)](../sixshell/summation.md#对同一份参照取折扣峰)。在优先规则邻域 $U$ 内截晚期实际轴的一段，设 $J$ 为其中连续的好时刻。可以取一次访问的整个区间，或再从中截段。以
$$
    m_i=\min\{t_i^\xi,\ \operatorname{dist}(i,\mathbb Z\setminus J)\}
        \quad (i\in J)
$$
记余量，其 Lipschitz 常数至多固定 $C_0\ge1$。取
$$
  A_i=\max(D_i,|f(x_i)|^{1/\beta}),\qquad
  r_i^{-\delta}=\min_{j\in J}\{A_j^{-\delta}+|j-i|\}.             \tag{3}
$$
零的负幂作无穷。若全零可直接用 $u_i=0$。否则最小值总达到，取一个达到处 $k(i)$。$r^{-\delta}$ 为一阶 Lipschitz，$A_i\le r_i$。在所连的 $i,k=k(i)$ 之间，每个点 $l$ 都有
$$
           r_l^{-\delta}=A_k^{-\delta}+|l-k|,
                \qquad r_k=A_k .
$$
因此峰 $k$ 的 $A_k^{-\delta}/2$ 步以内有 $A_l\le 2^{1/\delta} A_k$。$r_i$ 可由缩小 $U$ 和推迟初始门槛一致取得任意小。

若有邻域缩到 $Q$、初始门槛趋于无穷、峰的 $m_k A_k^\delta\to\infty$ 且 $|f(x_k)|/A_k^\beta\to0$ 的列，则 $A_k=D_k$，已经得到 (1)。其余推论用任一处自己的参照，在固定倍对数段按根距离逐项求和，至多多付对数。随后[主化比较 (2)–(3)](../sixshell/divide.md#输入和结论)给 (2)。$f=0$ 时由[高阶磁步](../extended/model.md#结论)直接得到。若想包含 (1) 的边界处，稍放宽 $1/2$ 到 $2/3$ 仍有相同类型的上盖。

假定没有上述峰列。则在一个固定小邻域内的所有晚期段，有 $c_*,C_*>0$ 使
$$
      k=k(i),\quad m_k\ge C_* r_k^{-\delta}
               \quad\Longrightarrow\quad |f(x_k)|\ge c_* r_k^\beta .
                                                                    \tag{4}
$$
这是按 $C_*\uparrow\infty,\ c_*\downarrow0$ 取反例的逆否。称 $i$ 为内点若 $m_i\ge C_1 r_i^{-\delta}$，$C_1>C_*+2C_0$。则 $k(i)$ 也是内点，因 $m_k\ge m_i-C_0|i-k|$。对每一内点 $i$，有
$$
             |u_i-f(x_i)|\le\eta |f(x_i)|+ C r_i^\alpha .         \tag{5}
$$
$\eta>0$ 预先取足够小。确实沿任意缩邻域的内点反例列，所有固定倍 $\log(\mathrm e/r_i)$ 步内有 $A_j\le2r_i$，直接用 (2) 的论证，以 $r_i$ 代 $d$，在 $\alpha$ 与 $\rho$ 之间留严格余量。

## 调整每一步的增量

用[解析配对的弱原函数 (4)](../arrival/select.md#解析配对给长度)，记 $V_i=V(x_i)$，$|V_i|\le C|f(x_i)|^{1+1/N}$。$f=0$ 时取 $V=0$。在内点上按 (5) 及正定性有
$$
              V_{i+1}-V_i\ge c|f(x_i)|^2-C r_i^{2\alpha}.
                                                                    \tag{6}
$$
在每个内点分配正数 $b_i=2 r_i^{2\beta+2\delta}$，由 $k(i)$ 的增量支付。对一个峰 $k$，
$$
     \sum_{i\ {\rm 内点}:\ k(i)=k}b_i
        \le 2\sum_{l\in\mathbb Z}
                   (r_k^{-\delta}+|l|)^{-(2\beta+2\delta)/\delta}
        \le C_\delta r_k^{2\beta+\delta}
        \le (c/2)|f(x_k)|^2 .
$$
末步用 (4) 再缩小邻域。将 $V_{i+1}-V_i$ 加上本步收到的数，减去本步支付的总数。调整后的原函数可写成
$$
    \widetilde V_l=V_l+
       \sum_{i\ {\rm 内点}} b_i
             \left(\mathbf1_{\{i<l\}}-\mathbf1_{\{k(i)<l\}}\right).
$$
只看有限段即可。除非 $l$ 在 $i,k(i)$ 之间，否则对应项为零。若不为零，$r_i^{-\delta}\ge r_l^{-\delta}$ 且 $r_i^{-\delta}\ge|i-l|$。由此又有
$$
                   |\widetilde V_l-V_l|\le C_\delta r_l^{2\beta+\delta}.
                                                                    \tag{7}
$$

记 $F_i=|f(x_i)|+r_i^{\beta+\delta}$，取 $0<\theta\le\min(1/N,1/2)$，$\delta<\beta/4$。每个内点都满足
$$
 \begin{aligned}
       \widetilde V_{i+1}-\widetilde V_i&\ge c' F_i^2,\qquad
                |u_i|\le C F_i,\\
       |\widetilde V_{i+1}|+|\widetilde V_i|&\le C F_i^{1+\theta}.
 \end{aligned}
$$
首行由 $\alpha>\beta+\delta$ 和 (6) 得到。第二行用 (7)、$r_{i+1}\le2 r_i$、$|f(x_{i+1})|\le C F_i$ 及 $(\beta+\delta)(1+\theta)\le 2\beta+\delta$。因此 $\mathcal H_l=\operatorname{sgn}(\widetilde V_l)|\widetilde V_l|^{\theta/(1+\theta)}$ 满足 $\mathcal H_{i+1}-\mathcal H_i\ge c'' F_i$，即使跨零也成立。

在非内点，$r_i\le C m_i^{-1/\delta}$，$|u_i|\le C D_i\le C r_i$，因为以本处的 $p_i$ 同时算一步。由 (3)、(7) 及 $r_{i+1}\le2r_i$，$|\mathcal H_i|+|\mathcal H_{i+1}|\le C r_i^{c_2}$，$c_2>0$ 可独立于小 $\delta$。故每一相邻对都有
$$
     \boxed{\quad
       |u_i|+F_i\le C(\mathcal H_{i+1}-\mathcal H_i)+ C m_i^{-P_0},
                       \qquad P_0=\min(1,c_2)/\delta .
            \quad}                                                  \tag{8}
$$
预取 $\delta$ 使 $P_0>2+2/\xi$。

## 从一次穿出到反例列

若 W 失败，在充分小固定邻域选一列从趋于 $Q$ 的时刻出发、第一次穿出该邻域的段。可在上述工作邻域的内部取界，$J=[a,b]$ 取这整段。长 $b-a$ 趋于无穷，终点取极限 $Q'\ne Q$，闭包内仍用[同一报告的单射性](../relative/step.md#在同一邻域重启)。每个固定步数的端内偏移都保持同一端的磁极限和报告极限，见[首出论证](../sixshell/summation.md#解析原函数和两端)。

由 (8) 在整个 $J$ 的总和有共同上界 $C$。给充分大固定整数 $M$，分别在 $[a+M,a+2M]$ 和 $[b-2M,b-M]$ 选出 $l,r$ 使 $F_l+F_r\le 2C/M$。于是由 (7) 两处 $|\mathcal H|$ 都至多 $C' M^{-c_3}$，某个 $c_3>0$。在 $[l,r)$ 再求和，得到
$$
      |x_r-x_l|\le C''\left(M^{-c_3}+M^{1-P_0}
                                         +\sum_{i\ge a}t_i^{-\xi P_0}\right).
$$
先送访问列，$x_l\to0,\ x_r\to x(Q')$。再送 $M\to\infty$，即有 $x(Q')=0$。而 $D_r\le r_r\le (2C/M)^{1/(\beta+\delta)}$，且 $|x_r-z_r|\le C |f(x_r)|^{1/N}$。按每个固定盒的连续性让 $M\to\infty$，$Q'$ 的报告恰为 $p(0)$，与单射矛盾。故 (4) 不可能，证明 (1)。这个证明没有对不连续选取的 $z_i$ 使用端点连续性。
