# 宽纪录上夹在两个半空间之间的一枚二荷

**研究推导，待复核。** 将[相向读数 (2)](facing.md#中间一个格点)推广到宽纪录。先只作横向平均。[分层物理矩](../frame/layer.md#单层内的实权)给转移 $s$ 步后的二荷平均一个 $(R/s)^{\rho-1}$ 的代价。用在两侧已经过转移的测试之积上，一次时间差在略高于一阶的范数中可给任意接近一的幂。因此 $\rho<2$ 时可求和，即使一侧测试只有略高于一阶的矩。

## 结论

三维零场最近邻单位球面自旋，固定有限 $N\ge3$，先在[偶周期磁化率端点](../../continuity/endpoint.md)取原温度周期热力学极限。用[真面二荷预测](../frame/layer.md#宽纪录上真面二荷预测的全部固定阶矩)的二荷单位 $b_R$，假设二进纪录
$$
        b_j\le C b_R(R/j)^\rho\quad(1\le j\le R),
        \qquad 1<\rho<2 .
$$
择一坐标为时间。对 $1\le d\le R$，$F_-,F_+$ 分别只读时间不大于 $-d$、不小于 $d$ 的全部自旋。设 $1<a,b<\infty$，$1/a+1/b<1$。取实对称无迹矩阵 $H$，$\|H\|_{\rm HS}\le1$，$q_i=s_i^\top Hs_i$。则
$$
 \boxed{\qquad
          |\mathbb E F_- q_0 F_+|
          \le C_{a,b}\,b_R(R/d)^\rho\,\|F_-\|_a\|F_+\|_b .
       \qquad}                                                     \tag{1}
$$
不需 W。测试不必同色或同形。下文将先给出一份对任何正自伴 Markov 转移都成立的乘积估计。

## 已转移的两个函数

设 $P$ 是概率空间上的 Markov 转移，作为二阶算子正自伴，$J$ 为平稳一步链。记 $f=P^d f_0,\ g=P^d g_0$，$\|f_0\|_a,\|g_0\|_b\le1$。对任意 $\lambda<1$、$\lambda>0$，有 $r>1$ 使得
$$
        \|(I-P^s)(fg)\|_r\le C_{a,b,\lambda}(s/d)^\lambda
                        \qquad(1\le s\le d).
                                                                    \tag{2}
$$
先说明任意固定 $1<p<\infty$ 都有
$$
             \|(I-P^s)P^d\|_{p\to p}\le C_p s/d .                 \tag{3}
$$
取 $k$ 阶差。由谱在 $[0,1]$，二阶空间的算子界为 $C_k(s/d)^k$，一次与无穷次空间用 $2^k$。插值得 $p$ 阶界 $C_k(s/d)^{k\gamma_p}$，其中 $\gamma_p=2\min(1/p,1-1/p)$。取 $k$ 使 $k\gamma_p>1$，固定 $1<\lambda_0<\min(2,k\gamma_p)$。令 $D_s=I-P^s$。用
$D_{2s}^j=2^j D_s^j+D_s^{j+1}P_j(D_s)$，$P_j$ 是固定多项式。从 $k$ 向下递推，沿 $s,2s,\dots$ 展开到 $d$，第 $j$ 步的费用为
$$
      C_j(s/d)^j+C_j
         \sum_{2^i s\le d}2^{-ij}(2^is/d)^{\lambda_0}.
$$
当 $j\ge2$ 时仍有 $\lambda_0$ 次幂，$j=1$ 时给 (3)。

在平稳联合律 $(J_0,J_s)$ 下，撇号表示在第二点取值。恒等式
$$
       P^s(fg)-fg=g(P^s-I)f+f(P^s-I)g+
                     \mathbb E[(f'-f)(g'-g)\mid J_0]
$$
中前两项在一次范数由 (3) 给 $O(s/d)$。若 $a,b\ge2$，用
$\mathbb E|f'-f|^2=2\langle f,(I-P^s)f\rangle$
及 $g$ 的同式即可对末项用 Cauchy。余下不妨 $1<b<2$，这时 $1/a+1/b<1$ 强制 $a>2$。

记 $\delta=2-b$。用 $u\mapsto |u|^{b-2}u$ 的单调性及差商下界，
$$
 \mathbb E\frac{|g'-g|^2}{(|g'|+|g|)^\delta}
 \le C_b\langle |g|^{b-2}g,(I-P^s)g\rangle\le C_b s/d,
                                                                    \tag{4}
$$
零处令分式为零。为控制配对的反向权，置
$$
      h=(I+d(I-P))g,\qquad w=(I+d(I-P))^{-1}|h| .
$$
由 (3) 有 $\|h\|_b\le C_b$。逆算子是转移幂的几何概率平均，故 $w\ge|g|$，$\|w\|_b\le C_b$。其方程给 $P w\le(1+1/d)w$。因 $0<\delta<1$，
$$
           P^s w^\delta\le (P^s w)^\delta
                          \le (1+C s/d)w^\delta .
$$
从而
$$
 \begin{aligned}
   \mathbb E\big[w^\delta|f'-f|^2\big]
      &=\langle f^2,(P^s-I)w^\delta\rangle
                       +2\langle f w^\delta,(I-P^s)f\rangle\\
      &\le C_{a,b}s/d .
 \end{aligned}
$$
此处 $2/a+\delta/b<1$ 正由前提给出。交换两点再相加，即可给 (4) 配上 $(|g|+|g'|)^\delta$ 用 Cauchy。这证得乘积差的一次界。另一方面其 $1/(1/a+1/b)$ 阶界至多二，插值得 (2)。

## 转移时间的倍增求和

回到格点，令 $P$ 为真面转移，正自伴性见[两种反射](facing.md#同指数的短移)。由整层 Markov 性，两份测试可先按 $-d,d$ 层取条件平均，再各自转移 $d$ 步到零面，得 $f,g$。以下按端点范数归一。

在零面取任意横向实权 $v$，支撑直径至多 $R$，令
$Q=\sum_y v_y q_{(0,y)}$。取 (2) 的 $\rho-1<\lambda<1$。选足够大固定偶数 $p\ge r/(r-1)$，使 $\rho-1<1-1/p$。由[单层内实权 (2)](../frame/layer.md#单层内的实权)及该处同层原始矩，对 $0\le s\le d$，
$$
       \|P^s Q\|_p\le C_p R b_R
                       \left(\frac R{1\vee s}\right)^{\rho-1}\|v\|_2 .
                                                                    \tag{5}
$$
该处估计先用于两个实轴的平方差，再由 $H$ 的本征分解作有限线性组合。

取最大二幂 $D\le d$。用自伴性，
$$
 \langle Q,fg\rangle
   =\langle P^D Q,fg\rangle+\langle Q,(I-P)(fg)\rangle
        +\sum_{s=1,2,4,\dots<D}\langle P^s Q,(I-P^s)(fg)\rangle .
$$
将 (2)、(5) 代入，求和的比值由 $\lambda>\rho-1$ 控制，得到
$$
       |\mathbb E F_- Q F_+|
          \le C_{a,b} R b_R (R/d)^{\rho-1}\|v\|_2 .                \tag{6}
$$
特别有宽度 $h\le d/4$ 的横向方窗均值时，右边只是 $C_{a,b}(d/h)b_R(R/d)^\rho$。

## 回到点值及高阶差

按[相向读数的短移](facing.md#同指数的短移)，将 (6) 用于 $h=\lfloor\eta d\rfloor$ 的横向方窗均值。点值和平均之差中，将横移换到两份测试，先各转移到距零面 $\lfloor d/2\rfloor$ 的近面。此时作差的一边在原范数有 $C_{a,b}\eta^{\min(\gamma_a,\gamma_b)}$ 的节省，另一边收缩。故点值上确界 $M(d)$ 满足
$$
        M(d)\le C_{a,b,\eta} b_R(R/d)^\rho+
                C_{a,b}\eta^{\min(\gamma_a,\gamma_b)}
                               M(\lfloor d/2\rfloor).
$$
取 $\eta$ 足够小，$d<2/\eta$ 时用 $|q_0|\le1$ 和 $R^\rho b_R\gtrsim1$，归纳得 (1)。还可如[有序插入](facing.md#时间分开的多次插入)按时间间距逐枚使用 (1)。

最后说明与点值配套的一份差分界。对任意固定整数 $m\ge1$，在时间或横向坐标作 $m$ 次单位差 $\Delta^m q_0$，当 $d\ge4m$ 时仍有 (1) 的右侧乘 $C_{a,b,m}d^{-m}$。时间差通过同时改变两端转移次数取得，每一次差分落到一边，(3) 分摊各自时间即得。横向亦然，因单个方向的层内单位平移 $U$ 满足
$$
                 \|(I-U)P^d\|_{p\to p}\le C_p/d .
$$
确实按[谱锥](../../ward/flux/cone.md#联合谱的下界)，对 $(I-U^s)^k P^d$ 有与 (3) 证明相同的二阶界，倍增递推逐字适用。混合差中各方向可共用分段转移，始终留下一段 $\lfloor d/2\rfloor$ 使用 (1)。
