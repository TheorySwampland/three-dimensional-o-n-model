# 普通泡图有幂增长时，同时选出两种荷的增长区间

**研究稿，待复核。** 接续[大壳正密度](shellfrequency.md)。在三维最近邻零场铁磁 XY 的自由磁化率阈值 $\beta_\chi$，先取自由盒穷竭。用最大范数，$Q_R=\{|x|\le R\}$，$z_x=e^{\mathrm i\theta_x}$。记
$$
 \begin{gathered}
 G(x)=\langle z_x\bar z_0\rangle,\qquad K(x)=\langle z_x^2\bar z_0^2\rangle,
 \qquad X_R=\sum_{Q_R}G,\quad \mathcal B_R=\sum_{Q_R}G^2,\quad
 \mathcal K_R=\sum_{Q_R}K,\\
 A_i=2^{-3i/2} X_{2^i},\qquad w_i=2^{3i} K(2^i e_1).
 \end{gathered}
$$
W 表示按方差归一的磁场每个标度子列极限的四点都满足 Wick 分解。采用等权磁窗
$$
 M_s=\left(\sum_{x\in Q_s}z_x\right)
       \bigg/\sqrt{\sum_{x,y\in Q_s}G(x-y)},\qquad
 P_s=\sum_{x\in Q_s}\langle z_x^2\bar M_s^2\rangle^2,\qquad
 d_s=1-\tfrac12\langle |M_s|^4\rangle .
$$
$P_s$ 是[差方向相遇](encounter.md)中的同点融合平方和。

## 结论

假设 W，且沿一列 $N\to\infty$ 有 $\mathcal B_{2^N}\ge 2^{\sigma N}$，$\sigma>0$ 固定。存在只依赖 $\sigma$ 与模型的 $\delta,\gamma,c>0$ 和 $C<\infty$。对每个固定整数 $h\ge1$ 和实数 $B\ge1$，沿该列的充分大 $N$，至少 $\delta N$ 个 $h\le i\le N$ 同时满足以下各式，写 $R=2^i$，
$$
 \boxed{\begin{aligned}
  &w_i>B,\qquad P_{32R}\ge c w_i,\qquad
                         \mathcal K_{2^{i-h}}\ge B w_i,\\
  &w_{i-l}\le 2^{-\gamma l}w_i,\qquad
    \frac{X_{2^{i-l}}}{X_R}\le C 2^{-(3/2+\gamma/2)l}
                                    &&(0\le l\le h),\\
  &w_{i-l}\le 2^{l/8} w_i,\qquad
    \frac{X_{2^{i-l}}}{X_R}\le C 2^{-23l/16}
                                    &&(0\le l\le i).
 \end{aligned}}                                                       \tag{1}
$$
特别地，在同一批半径上，相遇量与旧壳质量之比满足 $P_{32R}/\mathcal K_{2^{i-h}}\to0$，固定 $h,B$ 后对所选指标一致。

可以先取 $h=B=1,2,\ldots$，每次取充分大的 $N$，再取其中一个指标。这样在一列越来越长的区间上，两种荷在右端都有正幂增益，普通二点的增长指数严格超过 $3/2$。在这些区间，$\sum_{l=0}^h w_{i-l}\lesssim w_i$，全部区间内的荷二质量均由 $P_{32R}$ 控制。相遇方法中仍可能主导二阶矩的部分位于相对半径趋零的更早尺度。

另一个只用二点的充分条件随之得到。若普通泡图沿某列有上述幂增长，且对每个 $\epsilon>0$，
$$
 \frac1N\#\{1\le i\le N:w_i>2^\epsilon w_{i-1}\}\longrightarrow0
                                                                         \tag{2}
$$
沿同一列成立，则有非高斯重构子列。事实上只用 (1) 的 $l=1$。此判据允许 $w_i$ 几乎处处很大，也容许稀疏的任意深下降使逐区间的[单向比较](ratiolock.md)失败。

## 长步上必有大幅变化

先用[大壳正密度 (11)–(12)](shellfrequency.md)的纪录和长步。具体写
$$
 Z_l=\log_2(1+w_l),\qquad F_e=\max_{l\ge0}(Z_l-|l-e|/4).
$$
W 给 $Z_l=o(l)$。以 $2^{-5i/4}X_{2^i}$ 的历史最大值定义纪录。对任何充分大固定跳步门槛 $M$，在原列的充分大 $N$，有互不交的半开长步 $[a,b)\subset[0,N)$，两端为相邻纪录，$m=b-a>M$。并且
$$
        \sum_{[a,b)} \min(m,1+F_a+F_b)\ge c_0 N .                    \tag{3}
$$
$c_0>0$ 不依赖 $M$。这里用到了按实际轴值选择中间盒的对数损失，只有分数矩损失不足以给出 (3)。

为控制更早的全部尺度，**重新取** $\eta=1/16$，定义
$$
 V_d=\max_{0\le l\le d}2^{-\eta(d-l)}\sqrt{w_l},\qquad
 L_d=\max_{0\le l\le d}2^{-\eta(d-l)}A_l,\qquad
 U_d=\log_2 V_d^2.
$$
长步的选法保持不变。由 $w_{d+1}\le 8w_d$ 得
$$
                  -1/8\le U_{d+1}-U_d\le3 .
$$
在任一长步 $a\le d<b$ 有
$$
             U_a-(d-a)/8\le U_d\le U_a-(d-a)/8+C_1 .                \tag{4}
$$
确实，$A_l\le 2^{-(l-a)/4}A_a$ 对 $a\le l<b$ 成立，故 $L_d=2^{-\eta(d-a)}L_a$，包括 $L_a$ 来自更早位置的情况。用[平滑荷比 (1)](chargeratio.md)的 $V_d/L_d\le C V_a/L_a$ 得上界，定义给下界。

令 $H=\log_2 B$、$u_d=(U_d-H)_+$。先固定一个充分大的 $D_0$，可依赖 $H,h$，其后才选 $M$。断言可以在 $[0,N]$ 中找到内部不交的整数端点区间 $[p,q]$，每段长至少 $D_0/10$，使
$$
                     \sum |u_q-u_p|\ge c_2 N ,                      \tag{5}
$$
$c_2>0$ 与 $D_0,H,h$ 无关。将 $D_0$ 取得大于 $100(1+C_1+H)$。在 (3) 置
$$
 \Delta=\min(m,\max(F_a,F_b)).
$$
每步少计至多一个常数及一个固定倍率。舍去 $\Delta<D_0$ 的步，因步数至多 $N/M$，选 $M$ 足够大后仍有 $\sum\Delta\ge c_3N$。对每个保留步选 $e\in\{a,b\}$ 使 $F_e$ 最大，选 $l$ 达到 $F_e$。有
$$
     Z_l\ge\Delta,\quad |l-e|\le4Z_l,\quad U_l\ge Z_l-1.
$$
取 $[a,b-1]$ 内靠 $e$ 一端、长度 $\lfloor\Delta/2\rfloor$ 的整数端点区间（若 $e=b$，取右端 $b-1$）。

* 若这段上处处 $U_d\ge H$，由 (4)，$u$ 在两端的降幅至少 $\Delta/32$。这些区间内部不交。
* 否则段内某点 $d$ 有 $u_d=0$。在 $d,l$ 两端的区间上，$u$ 的绝对变化至少为 $Z_l/2$，长度至多 $6 Z_l$，又因每步至多变化三，长度至少 $Z_l/6$。

若第一类已占所保留 $\Delta$ 总和的一半，取第一类即得 (5)。否则对第二类的 $d,l$ 区间按长到短贪心选互不相交者。每个原来靠 $e$ 的小段都落在对应 $d,l$ 区间的固定倍扩大内，因包含 $d$ 且长度至多 $Z_l/2$。每个未选区间又与一个不短于它的已选区间相交。因此已选区间固定倍扩大覆盖全部第二类靠端小段。后者内部不交且总长至少 $cN$，所以已选区间总长至少 $c'N$，绝对变化总和至少为总长的 $1/12$。若有 $l>N$，由 $l\le N+4 Z_l$ 和 $Z_l=o(l)$，这样的已选区间至多一个且长 $o(N)$，删去即可。证明 (5)。

## 从净上升选择区间右端

由 (5) 可取内部不交的区间 $[p,q]\subset[0,N]$，总数不超过 $10N/D_0+1$，且
$$
                   \sum(u_q-u_p)\ge c_4 N                           \tag{6}
$$
对充分大 $N$ 成立。若 (5) 的上升项至少贡献一半，直接保留它们。否则把下降项的区间去掉，取所有补区间，利用 $u_N-u_0\ge0$，因为 $w_0\le1\le B$。

在 (6) 各区间内从左向右读 $u_j-\gamma j$ 的严格纪录。先取 $\gamma>0$ 足够小，使 $\gamma<c_4/4$。这些纪录的总上升量至少 $c_4N-\gamma N$，每次上升至多三。丢弃各区间起始的 $h$ 个位置，至多丢 $h(10N/D_0+1)$ 个指标。将 $D_0$ 事先取得充分大，因此仍有至少 $c_5N$ 个不同指标 $i$，其中 $c_5$ 与 $h,H$ 无关。它们满足
$$
             U_i>H,\qquad U_i-U_{i-l}\ge\gamma l
                                  \quad(1\le l\le h).                \tag{7}
$$
确实严格纪录给 $u_i>0$ 和相同的 $u$ 差分下界，由截断的方向即可去掉正部。所有常数的选择顺序合法，因为 (5)、(6) 的线性系数只依赖 $c_0$ 和固定模型。

由 (7) 中 $l=1$，$V_i^2=w_i$，现时壳必亲自达到平滑最大值。于是 $w_i>B$，所述两种 $w$ 比较由 (7) 和 $V_i$ 的定义直接得到。对普通二点，由[平滑荷比](chargeratio.md)有
$$
             L_{i-l}\lesssim 2^{-\gamma l/2} L_i
                                      \qquad (0\le l\le h).
$$
选固定 $l_0$ 使右边在 $l=l_0$ 时至多 $L_i/2$。选取指标时可一开始就将 $h$ 增大到 $\max(h,l_0)$。因此 $L_i$ 的最大化位置必在 $i-l_0$ 之后，否则 $L_i\le L_{i-l_0}$。由 $X_R$ 不减，$A_i\gtrsim L_i$，常数可依赖 $l_0$。于是 (1) 中的普通二点两项分别由刚证比较和 $L_{i-l}\le 2^{l/16}L_i$ 得到。

## 相遇质量来自哪个尺度

用 $X$ 的全区间比较向上取整，得 $X_s/X_R\le C(s/R)^{23/16}$ 对 $1\le s\le R$ 一致成立。又 $w_{i-l}\le 2^{l/8}w_i$，而 $1/8<(23/16)/6$，故[单尺度下界 (2)](localcost.md)给
$$
                 d_{32R}+P_{32R}/w_i\ge c_6 .
$$
在 W 下 $d_{32R}\to0$。可用非负光滑窗覆盖等权盒，未定标的四阶亏损逐项非负，方差由固定倍增可比，故由光滑窗矩收敛推出，见[荷二严格幂](chargedrop.md)。[近腿估计 (2)](nearleg.md)还给 $P_{32R}\lesssim V_{i+5}^2\lesssim w_i$。因此这些指标有
$$
                         P_{32R}\asymp w_i .                          \tag{8}
$$

最后令 $S_j=\sum_{l=0}^j w_l\asymp\mathcal K_{2^j}$，可比性由一范数、最大范数分壳及荷二位置比较得到。由[荷二增长判据](chargecriterion.md)和 W，$\log(2+S_N)=o(N)$。使用
$$
                 \sum_{i=1}^N \frac{w_i}{S_i}
                      \le \log(S_N/S_0)
$$
及 Markov 不等式，至多丢去 $c_5 N/2$ 个指标，可要求 $S_i/w_i\gtrsim N/\log(2+S_N)$。由 (7) 知 $\sum_{l=0}^{h-1}w_{i-l}\le C_\gamma w_i$，故实际上还有
$$
 \boxed{\qquad
 \frac{\mathcal K_{2^{i-h}}}{w_i}
      \gtrsim \frac{N}{\log(2+\mathcal K_{2^N})}
                            \longrightarrow\infty .\qquad}          \tag{9}
$$
这就证明了 (1) 和定理所述的相对小量。若预先增大过 $h$，回到原 $h$ 只会增大 (9) 的左边。这里没有在缺少荷二和相对增长时套用[相遇二阶矩 (3)](encounter.md)。

临界性用于 (3) 的桥合并与磁场紧性、两种荷的比较和单尺度亏损估计。即使在这些右端，(9) 仍允许更早的壳使同点相遇次数的二阶矩远大于 $w_i^2$。要沿这条路线推出矛盾，可以尝试只对相距至少 $2^{i-h}$ 的相遇簇作计数，同时证明合并近邻后同号连接概率的下界不消失。还须另行处理普通泡图没有正幂增长的情形。
