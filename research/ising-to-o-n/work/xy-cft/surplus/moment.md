# 振幅增序下的高阶纵向响应

**原格推导，待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$ 取自由穷竭，假设[非零全格距磁极限 W](../normalization.md)。采用[混合场](turn.md)的一荷二荷点单位 $a_s^2=g_s,b_s$，$H_s=(s^3 a_s)^{-1}$、$\Gamma_s=s^3 b_s$。全格齐次场为
$$
          h X_i+\lambda\cos2\theta_i,\qquad X_i=\cos\theta_i,\qquad
                       0<h\le H_s,\quad 0\le\lambda\le A/\Gamma_s,
$$
$A$ 固定。对任意根 $a$，写
$$
       m=\langle X_a\rangle,\qquad
       L(F)=\operatorname{Cov}(X_a,F),\qquad
       L(P)=L(\cos(P\cdot\theta))
$$
最后一个写法用于整数荷表 $P$。

## 结论

取 $1\le t\le s$，令 $f,w$ 为非负有限支撑概率权，各点至多 $C_0/t^3$。置
$$
 \begin{gathered}
 S=X_f=\sum_i f_i X_i,\qquad W_w=\sum_i w_i\cos2\theta_i,\qquad
         H=1+\log^+(a_t/m),\\
             d=\frac{L(S^2)}{m g_t},\qquad
             u=\frac{L(W_w)}{m b_t}.
 \end{gathered}
$$
对每个固定整数 $n\ge1$ 和任意 $0<\epsilon<1$，
$$
 \boxed{\begin{aligned}
       0\le L(S^{2n})&\lesssim m g_t^n d^{1-\epsilon},\\
       0\le L(W_w S^{2n})
            &\lesssim m b_t g_t^n H (d+u)^{1-\epsilon}.
 \end{aligned}}                                                     \tag{1}
$$
常数可依赖 $n,\epsilon,C_0,A$。这也逐项控制任一固定符号的 $2n$ 个按 $f$ 取平均的普通标签，后一式另有一个按 $w$ 取平均的双荷。确实乘积展开是各符号荷的正组合，每一项在 $L$ 下都非负，符号数固定。相应的无响应上界为
$$
 \begin{aligned}
     \langle S^{2n}\rangle&\lesssim g_t^n,
       &\langle W_w S^{2n}\rangle&\lesssim b_t g_t^n .
 \end{aligned}                                                       \tag{2}
$$

## 按一枚纵腿改权

先在充分大的有限自由图中作。给定 $r_i=|X_i|$ 的表 $r$，纵号 $\sigma_i$ 为铁磁 Ising，边强 $\beta_\chi r_i r_j$，场强 $h r_i$。其条件期望记 $E_r$，振幅律记 $\nu$。定义
$$
 B_n(r)=E_r S^{2n},\quad M(r)=E_r X_a,\quad
 A_n(r)=E_r[X_a S^{2n}],\qquad D_n(r)=A_n(r)-M(r)B_n(r).
$$
均非负，$M,B_n,A_n$ 逐坐标不减，$A_0=M$、$B_0=1$。本节有限图用 $m=\int M\,d\nu$，对充分大体积它与全格值可比。涉及振幅的高矩均在固定场、位置、权重后先取充分大体积。

对固定整数 $j\ge0$、实数 $p\ge1$，
$$
 \begin{aligned}
     \int B_j\,d\nu&\lesssim_j g_t^j,\qquad
       &\int A_j\,d\nu&\lesssim_j m g_t^j ,\\
     \int B_j |W_w|^p\,d\nu&\lesssim_{j,p} g_t^j b_t^p,\qquad
       &\int A_j |W_w|^p\,d\nu&\lesssim_{j,p} m g_t^j (b_t H)^p .
 \end{aligned}                                                       \tag{3}
$$
第一行用[带一枚补奇偶标签的交换](../pulse/tilt.md#加一枚补奇偶的标签)，普通偶表配空表抽取任意二腿，奇表补 $\star$ 后同理，与 $\star$ 配的一根付一次 $m$。在全格对 $s$ 或任意更小的 $t$，有
$$
  \langle X_i X_j\rangle\lesssim g_{\min(t,1\vee|i-j|_\infty)} .
$$
这是[一荷盒熵与轴向反射](../pulse/alltime.md#一条指定的实路)所用的上界，允许一次、二次场不超过对应尺度的固定倍剂量。因正规变化，$H_s\lesssim H_t$，$1/\Gamma_s\lesssim1/\Gamma_t$。在一枚按 $f$ 平均的腿上，以上核的行和至多 $C g_t$，因 $2\Delta<3$。插入一枚根时它或直接与 $\star$ 配，或与一根按 $f$ 平均的腿配，其余腿中另有一根与 $\star$ 配。固定开关次数的 Wick 上界即得第一行。

在 (3) 第一行的两个未归一期望中另乘 $\exp(|W_w|/b_t)$。条件于振幅后 $A_j,B_j$ 非负，故可先上盖为二倍双曲余弦。由于逐次展开的各个余弦矩非负，又可把双曲余弦换成正指数。其配分倍数至多为常数，沿局部剂量积分，用[混合场上界](turn.md#结论)在 $t$ 的齐次上盖图中给每个二荷至多 $C b_t$。在有这批额外点权的图中，再用 Ginibre 上盖为同一齐次图，第一行的两种代价分别为 $C_j g_t^j,C_j a_t g_t^j$。把以 $A_j/(m g_t^j)$ 作权的 $|W_w|/b_t$ 尾上盖为
$$
                       C_j\min\{1,(a_t/m)e^{-v}\}
$$
并积分，得到 (3) 第二行。$B_j$ 的情形没有 $a_t/m$。特别这证明 (2)。

## 同振幅的两份条件 Ising

先固定 $r$，取两份独立条件 Ising，带撇号区分。记
$$
            P=(S+S')/2,\qquad Q=(S-S')/2,\qquad
                          Q_a=(X_a-X'_a)/2 .
$$
令 $\tau_i=\sigma_i\sigma_i'$。给定 $\tau$ 后，一致点与相反点两组符号成为相互独立的铁磁 Ising，耦合在各自内部加倍，一致点场强加倍，相反点无场。$P$ 是一致点组的非负系数线性形，$Q,Q_a$ 是相反点组的非负系数线性形。记条件期望为 $E_\tau$，置
$$
       Z=E_\tau(P^2+Q^2),\qquad J=4E_\tau[Q_a P Q].
$$
有 $J\ge0,\ E[J\mid r]=D_1(r)$。对每个 $n\ge1$ 有
$$
 c_n J Z^{n-1}
   \le 2\sum_{\substack{1\le k\le 2n\\ k\ \mathrm{奇}}}
              \binom{2n}{k} E_\tau[Q_a P^{2n-k}Q^k]
   \le C_n J Z^{n-1}.                                               \tag{4}
$$
中间量对 $\tau$ 求均值恰为 $D_n(r)$。下界将一枚 $P$ 和一枚 $Q$ 留给 $Q_a$，其余各组按对用 Griffiths 乘积下界。上界用 Ising 偶矩的配对上界，有场的奇矩加一枚共同的固定正号。在相反点组 $Q_a$ 必配一枚 $Q$，一致点组有一枚 $P$ 配固定正号。两组独立即得。所用配对上界也可由[偶表换表式](../../non-gaussianity/radiallaw/charge.md#任意标号同时换表)在加公共点后的零场 Ising 上配空表逐对抽出，Ising 稳定性可由易轴趋于无穷取得。

由 (4) 的下界及 $D_n\le A_n$，对固定整数 $j\ge0$ 和 $p\ge0$，
$$
              E[J Z^j |W_w|^p]
                         \lesssim_{j,p} m g_t^{j+1}(b_t H)^p .      \tag{5}
$$
这里及下文 $E$ 还平均振幅。实指数 $j\ge0$ 可在相邻整数之间插值。保留 $J$ 一次作权，(4) 的上界和 Hölder 给
$$
 \begin{aligned}
   \int D_n\,d\nu&\lesssim m g_t^n
                       \left(\frac{\int D_1\,d\nu}{m g_t}\right)^{1-\epsilon},\\
   \int |W_w|D_n\,d\nu&\lesssim m g_t^n b_t H
                       \left(\frac{\int D_1\,d\nu}{m g_t}\right)^{1-\epsilon}.
 \end{aligned}                                                       \tag{6}
$$
具体将 $J/(m g_t)$ 的 $1-\epsilon$ 次幂单独提出，另一因子用 (5) 取相应固定高阶。这里未在固定 $\tau$ 时用原 Ising 图的二点上盖加倍耦合后的二点。

## 增序振幅的两份条件 Ising

振幅律有[格条件](../amplitude/patch.md#两个振幅向量)，二次场只是逐点因子。故 $M(r)\,d\nu/m$ 随机支配 $\nu$。取有序耦合 $r^+\ge r$，上标 $+$ 表在 $r^+$ 处求值。这次给定两表后，在两张条件 Ising 中独立取符号，令
$$
                P=(S^++S)/2,\qquad Q=(S^+-S)/2 .
$$
仍给定逐点相对号 $\tau_i=\sigma_i^+\sigma_i$，保留 $\sigma_i^+$。此时边强、场强分别为
$$
  \beta_\chi(r_i^+r_j^++\tau_i\tau_j r_i r_j),\qquad
                         h(r_i^++\tau_i r_i),
$$
均非负。$P,Q$ 也都是这些符号的非负系数线性形。记
$$
             Z=E_\tau(P^2+Q^2),\qquad J=4 E_\tau P Q .
$$
有 $J\ge0,\ E[J\mid r^+,r]=B_1^+-B_1$。由每个 $P^{2n-k}Q^k$、$k$ 奇数的配对中必有一对 $P,Q$ 跨组配对，
$$
         0\le B_n^+-B_n
                \le C_n E[J Z^{n-1}\mid r^+,r] .                   \tag{7}
$$
这里用 $E_\tau PQ\le Z/2$ 即可控制多余的跨组配对。又 $J\le2Z$，对每个固定整数 $j\ge1$，
$$
       E Z^j\le C_j E(B_j^++B_j)\lesssim_j g_t^j .
$$
最后用 (3) 及 $M B_j\le A_j$。由 (7) 和 Hölder，
$$
 \begin{aligned}
 E(B_n^+-B_n)&\lesssim g_t^n
               \left(\frac{E(B_1^+-B_1)}{g_t}\right)^{1-\epsilon},\\
 E[|W_w|(B_n^+-B_n)]&\lesssim b_t g_t^n
               \left(\frac{E(B_1^+-B_1)}{g_t}\right)^{1-\epsilon}.
 \end{aligned}                                                       \tag{8}
$$
确实提出 $(J/g_t)^{1-\epsilon}$，剩余只需 $Z/g_t$ 及 $|W_w|/b_t$ 的固定高矩。$W_w^+-W_w\ge0$，且由 (3)，$W_w^+/(b_t H)$ 的各固定阶绝对矩有界，所以同样有
$$
 E[(W_w^+-W_w) B_n^+]\lesssim b_t H g_t^n
                     \left(\frac{E(W_w^+-W_w)}{b_t}\right)^{1-\epsilon}.
                                                                    \tag{9}
$$

## 合并

按条件均值拆开，
$$
 \begin{aligned}
 L(S^{2n})&=\int D_n\,d\nu+m E(B_n^+-B_n),\\
 L(W_w S^{2n})
          &=\int W_wD_n\,d\nu
                  +m E\big[ W_w (B_n^+-B_n)+(W_w^+-W_w)B_n^+\big].
 \end{aligned}
$$
第一式取 $n=1$ 的两项均非负，且 $m E(W_w^+-W_w)=L(W_w)$。将 (6)、(8)、(9) 代回并取自由穷竭极限，即得 (1)。


## 两个不同大小的普通窗

若根 $a$ 距普通标签的全部支撑至少 $t$，在 (1)、(2) 中还可取
$$
                 S=X_{f'}/a_{r'}+X_{f''}/a_{r''},
                 \qquad 1\le r',r''\le t .
$$
$f',f''$ 分别是各点权至多 $C_0/(r')^3,C_0/(r'')^3$ 的非负概率权。这时删去右侧 $g_t^n$，并改用 $d=L(S^2)/m$。$w,b_t,H$ 不变。

只需在 (3) 第一行和其另乘指数的版本中改配对估计。两枚普通窗腿配对的费用均有常数上界，异宽时可用两个窗均值的 Cauchy。若根与一枚普通窗腿配对，则代价至多 $C g_t/a_{r'}\le C a_t$，另一枚腿接 $\star$ 时至多付 $m/a_{r''}\le m/a_t$，乘积仍为 $O(m)$。加指数的版本将 $m$ 换成 $C a_t$。若根直接接 $\star$ 则更直接。后续的两次条件 Ising 计算只要求 $S$ 是纵号的非负系数线性形，因此其余估计全部成立。这条变式允许两座窗重叠，也允许其大小相差任意倍。
