# 同一缺口附近的大荷二信号与三荷下界

**研究稿，待复核。** 采用[纪录缺口](jump.md)的三维临界自由 XY、W 和全部记号。下文用 $k_m(r)$ 表示 $m$ 次谐波的轴向二点，$g=k_1$，$k=k_2$。置
$$
  a_i=2^{-3i/2}X_{2^i},\quad h_i=2^{3i/2}g(2^i),\quad
  w_i=2^{3i} k_2(2^i),\quad
  U_i=2^{3i}\sqrt{k_3(2^i)g(2^i)},\quad
  V_i=\max_{j\le i}2^{-(i-j)/4}\sqrt{w_j}.
$$
由[背景核的反向乘积界](../../switch/background.md)，$U_i\le w_i$。本页把[荷二尺度密度](../../embedding/association/peak.md)中的大信号和[平面三荷检测](../../embedding/association/third-peak.md)中的三荷下界放到同一组短指标区间。改进在于保留**局部荷二峰的高度**，将按整个半径计的次幂损失换成这一高度的固定幂。同时只取普通二点也有严格幂增长的指标。单独的荷二计数结论已见前引文献。

## 结论

固定 $0<\sigma<1/2$，沿任意满足 $a_N\ge 2^{\sigma N}$ 的 $N\to\infty$ 的列。对依赖 $\sigma$ 的充分小的固定 $\epsilon>0$ 记
$$
              \mathcal W_j=1+\max_{l\ge0}2^{-\epsilon |l-j|}w_l .
$$
有 $c>0,\ C<\infty$ 只依赖固定参数与模型。任取固定 $T<\infty$，所有充分大的 $N$ 都有至少 $cN$ 个指标 $0\le j\le N$ 同时满足
$$
 \boxed{\qquad
    h_j\ge 2^{cN},\qquad \mathcal W_j\ge T,\qquad
        U_j\ge \mathcal W_j^{-C},\qquad U_j/w_j\ge \mathcal W_j^{-C}.
 \qquad}                                                         \tag{1}
$$
此外至少 $cN$ 个指标 $0\le i\le N$ 同时满足
$$
 \boxed{\qquad
    h_i\ge 2^{cN},\qquad \sqrt{w_i}=V_i,\qquad w_i\ge T,\qquad
    U_j\ge w_i^{-C}\quad
    \text{在某个 }[i-C\log w_i,i]\text{ 中长度至少 }c\log w_i
                       \text{ 的指标段上}.
 \qquad}                                                         \tag{2}
$$
(2) 中这些 $i$ 还满足[单尺度荷比传递](../spectrum/transfer.md)的起点条件，因为 $V_i=\sqrt{w_i}$ 给出 $\sqrt{k(r)}\lesssim(2^i/r)^{7/4}\sqrt{k(2^i)}$ 对 $1\le r\le 2^i$ 成立，且[磁化率窗口](../../embedding/association/linkage.md)给 $g(2^i)\asymp A_{2^i}$。未将三荷下界主张在 (2) 的 $i$ 处本身。

例如在 W 下，若对每个 $\delta>0$ 及一列 $\epsilon\downarrow0$，于 $h_j\ge 2^{\delta j}$ 的指标上，$k_3(2^j)g(2^j)/k_2(2^j)^2$ 随 $\mathcal W_j\to\infty$ 比 $\mathcal W_j$ 的每个固定负幂更小，则 $\limsup_R\log X_R/\log R=3/2$。允许有上密度零的例外指标。所述衰减尚未证明。

## 普通单臂的长步

记 $L(x)$ 为[普通无限臂](../../xy-threshold/arm.md)访问 $x$ 的概率，令
$$
       t_i=L(2^i e_1)/g(2^i),\qquad \alpha_i=2^{3i/2}L(2^i e_1).
$$
用 $\mathcal I$ 表示 $2^{i/4}a_i$ 创历史纪录的指标。对相邻的 $s<t$ 属于 $\mathcal I$，置 $d=t-s$，$R_i=1+\log_2(1+W_i)$，其中 $W_i$ 取[缺口估计](jump.md)的卷积。断言
$$
               \left(\log_2(t_s/t_t)\right)_+
                    \le C\min\{d,\ R_s+R_t\}.                     \tag{3}
$$
第一项由[磁纪录间的行列式比较 (5)](../../embedding/association/peak.md#两个磁化率纪录之间)，该比较适用于这里的纪录，因为只要求两端的固定倍率比较。第二项是[长步 (3)](jump.md#传递量和结论)对普通单臂的版本。给出改变传递量的细节。

取 $l=2^s,\ r=2^t$，$x=r e_1,\ y=-r e_1$。沿用该长步的背景核 $D^y$，不过 $y$ 现在是单个轴点。若 $t_t\ge c_0 t_s$ 结论直接成立。否则取 $c_0$ 充分小，和[磁纪录间的二访](../../embedding/association/peak.md#两个磁化率纪录之间)相同，在
$$
   A=\{z:l/6\le z_1\le l/5,\ |z_2|,|z_3|\le l/100\}
$$
有 $D^y_{0z}\gtrsim t_s A_l$，$D^y_{0x}\lesssim t_t A_r$。这是单臂三角式和 $L$ 的位置比较。取 $T_0=\lceil C_1(R_s+R_t)\rceil$，只需 $d>64T_0$。按[预移停止](jump.md#分离两根独立普通开迹的起点)在 $[l,2^{T_0}l]$ 选 $u_*$，取过渡集
$$
                E=\{u:4u_*\le u_1<5u_*,\ |u_2|,|u_3|\le l/100\}.
$$
该页 (4) 给 $D^y_{ux}\gtrsim A_r$，因为两根独立普通开迹的端点 $0,y,u,x$ 仍满足组间距至少 $4u_*$，两条端距均在外纪录的固定倍率内。对 $z\in A,u\in E$，$|u-z|_1\le u_1-l/8$，$G(y-z)\le G(y)$，故该页 (7)–(8) 给 $D^y_{zu}\gtrsim 2^{-C T_0}A_l$。连续两次用其 (9)，列和至多为 $C X_l$ 和 $2^{C T_0}X_l$，得到 $D^y_{0x}\gtrsim 2^{-C T_0}t_s A_r$，即 (3)。

## 在高振幅区重新起算

固定 $0<\gamma<1/32$。写 $u_l=\log_2\sqrt{w_l}$，为每个指标 $v$ 选一个
$$
        k=k(v)\ \in\ \arg\max_{l\ge0}\{u_l-\gamma|l-v|\}.
$$
由 W，$w_l\le 2^{o(l)}$，故最大值可取到。由
$$
       W_v\le C\sum_{l\ge0}2^{-|v-l|/8}w_l
            \le C_\gamma\,2^{2(u_k-\gamma|k-v|)}
$$
可知，只要 $R_v>H_0$，$H_0$ 充分大固定，置 $P=u_k$，则
$$
   P\ge c R_v,\qquad |k-v|\le P/\gamma,\qquad
             u_l\le P+\gamma|l-k|\quad(l\ge0).                      \tag{4}
$$
特别 $V_k=\sqrt{w_k}$。对 $v\le N$ 上述 $P=o(N)$ 一致，据 W 的次幂上界即知。

对 $v\in\mathcal I,\ v\le N$，有
$$
 R_v>H_0,\quad a_v\le 2^{\sigma N/8}
               \quad\Longrightarrow\quad t_v\ge 2^{-\sigma N/8-o(N)} .
                                                                    \tag{5}
$$
事实上 $V_k=\sqrt{w_k}$ 给 $\alpha_k\gtrsim\sqrt{w_k}\ge1$，见[合格壳 (3)](../../embedding/association/residence-power.md)。若 $k\ge v$，用 $L$ 轴向不增及 $k-v=o(N)$ 即可。若 $0<v-k<8$，合格壳的固定倍率比较同样足够。若 $v-k\ge8$，用[跨壳比较 (1)](../../embedding/association/transit.md)从 $k$ 传至 $v$，得
$$
            t_v\ge 2^{-o(N)}
                      \frac{\alpha_k}{\max_{k\le l\le v} a_l}.
$$
其中跨壳加权和是 $2^{o(N)}$，因为 $\alpha_l^2+w_l\lesssim Y_{2^l}=2^{o(l)}$。由固定倍数比较，分母至多 $2^{\sigma N/8+o(N)}$。这证明 (5)。固定有界的指标可直接用 $t_v>0$。

## 长缺口的成对区间

令 $n$ 为不超过 $N$ 的最后一个 $\mathcal I$ 纪录，则 $a_n\ge a_N\ge 2^{\sigma N}$，故 $t_n\lesssim\alpha_n/a_n\le 2^{-\sigma N+o(N)}$。在所有不超过 $n$ 的纪录中取最后一个满足 (5) 左侧的，从该处起算，若不存在则取固定的充分大首纪录。由 (5)，到 $n$ 的总对数下降至少为 $\sigma N/2$。

取充分大的固定 $M$。从起算点开始，若前方 $M$ 步内有纪录，走到其中不超过 $n$ 的最远者，否则走到下一纪录。到达 $n$ 前的总步数至多 $2N/M+2$。短步的对数损失有与 $M$ 无关的上界，由[固定跨度比较 (6)](../../embedding/association/peak.md#两个磁化率纪录之间)。该证明适用于 $X_{2^i}/2^{5i/4}$ 的纪录。长步的损失由 (3) 控制。因此从起算点发出的第一步损失是 $o(N)$，短步合计至多 $C N/M+O(1)$。舍去它们，再舍去对数损失小于 $\sigma d/8$ 的长步，仍有一组内部不交的缺口 $[s,t]$ 满足
$$
       \sum d\ge c_\sigma N,\quad d=t-s>M,\qquad
       c_\sigma d\le \log_2(t_s/t_t)\le C(R_s+R_t).
$$
每个缺口取两端 $R$ 较大者 $v$，则 $R_v\gtrsim_\sigma d>H_0$，而 (5) 和最后一次起算的选法强制 $a_v>2^{\sigma N/8}$。取 (4) 的 $k,P$，则 $P\gtrsim_\sigma d$，整个缺口都在 $k$ 的 $C_\sigma P$ 邻域内。$\gamma$ 在取 $\sigma$ 以后仍可固定为同一个数。

按[平面三荷估计 (5)–(7)](../../embedding/association/third-peak.md#平面上的窗口)，固定 $\gamma<q<1/4$，令
$$
 B=1+\sup_{l\ge0}2^{-q\,{\rm dist}(l,[s,t])}\alpha_l .
$$
由 $\alpha_l\lesssim V_l$ 及 (4) 得 $V_l\le 2^{P+\gamma|l-k|}$，故 $\log_2 B\le C_\sigma P$。取
$$
                      m=\lceil C_2 P\rceil ,
$$
$C_2$ 可依赖 $\sigma$，取到既大于该三荷估计所需的 $C_0(1+d+\log_2 B)/P$，又使 $s-m\le k-P$。这是合法的，因为所引窄带证明只用 $m$ 的下界和 $s\ge 2m$。具体地，增加 $m$ 只会缩小先剔除的窄带，保留下的部分用 $r=2^{s-m}$ 反射时付 $2^{O(m)}$，再按轴向单调性延到 $[s-2m,s-m]$。这里 $v\gtrsim_\sigma N$ 来自 $a_v\lesssim 2^{v/2}$，而 $m=o(N)$，所以 $s\ge2m$ 对充分大的 $N$ 一致成立。取 $M$ 大到 $t_t/t_s$ 低于该文固定门槛，便得
$$
              U_j\ge 2^{-C_\sigma P}\qquad (s-2m\le j\le s-m).     \tag{6}
$$

每个缺口及两段 $[s-2m,s-m]$、$[k-\lfloor P/8\rfloor,k]$ 都在 $k$ 的 $C_3P$ 邻域内，其中 $C_3$ 只依赖 $\sigma$ 和固定常数。$\epsilon>0$ 取到 $\epsilon C_3\le1$。故在 (6) 的整段上
$$
                 \mathcal W_j\ge 2^{2P-\epsilon|k-j|}\ge 2^P .
$$
又 $w_j\le\mathcal W_j$，这给出 (1) 中两项多项式下界。$j<s\le v$，故 $g(2^j)\ge g(2^v)\gtrsim A_{2^v}$。由于 $v-j=o(N)$，可知 $h_j\ge 2^{\sigma N/9}$。

## 同步计数

在 $[k-\lfloor P/8\rfloor,k]$ 有 $u_i\ge P/2$，由 $w_{i+1}\le8w_i$。其中还有至少 $cP$ 个指标满足 $\sqrt{w_i}=V_i$。确实，写 $D_l'=\log_2(2^{l/4} V_l)$，则 $D_l'$ 不减，每步增量至多 $7/4$，严格增加时必为所需指标。由 (4)，
$$
           D_k'-D_{k-\lfloor P/8\rfloor}'\ge
                          (1/4-\gamma)\lfloor P/8\rfloor.
$$
对每个这样的 $i$，由固定倍数比较 $a_i\ge 2^{\sigma N/9}$，且 $h_i\gtrsim a_i$ 由[磁化率窗口 (2)](../../embedding/association/linkage.md)。由 $P/2\le u_i\le P+\gamma P/8$，(6) 的段及其下界正给出 (2) 所需的相对位置、长度与幂次。

最后，将上述所有 $[k-C_3P,k+C_3P]$ 按长度从大到小贪心取两两不交的一族。可先舍去 $k>N$ 的项，因为这些区间在 $[0,N]$ 中合计只覆盖末尾的 $o(N)$ 个指标。每个未选区间都在与它相交的某个已选区间的同心三倍内。由于原缺口内部不交且总长至少 $c_\sigma N$，故所选 $P$ 的总和至少为 $c'_\sigma N$。每个已选区间同时提供上述两组指标。$P\gtrsim_\sigma M$，所以对给定 $T$ 只需将 $M$ 取到充分大，再取充分大的 $N$。其余常数与 $M$ 无关。由此同时得到 (1)、(2)。

这里没有要求 $w_j$ 本身在 (1) 的那组指标上趋于无穷。用实际单壳权替代双侧平滑权，或者把 (2) 的三荷下界移到 $i$ 本身，都还需进一步的输入。
