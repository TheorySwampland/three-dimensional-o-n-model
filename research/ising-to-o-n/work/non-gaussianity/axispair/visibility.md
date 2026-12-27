# 真三荷投影的内向指数放到六以下

**研究推导，待复核。** 沿用[三色稳定检验](../blocktilt/testcharge.md#结论)的模型、周期极限 $\pi$、W 及 $z,g_R,b_R,k_R,f$，固定有限 $N\ge3$。以下保留该页的一张普通桥和余图两色，直接对非负读数取高矩。关键是只在**分开的标记点**上放开同块条件。

## 结论

取 $R\to\infty$ 为宽二荷纪录。假设全部向内二进半径 $1\le d\le R$ 也是共同常数、$3/2<\rho<2$ 的宽二荷纪录，且对某个 $\sigma<6$ 有
$$
                  k_d\lesssim (R/d)^\sigma k_R .                  \tag{1}
$$
则对支在 $cR\le|i|\le CR$ 的任意非负概率窗 $f$，$\|f\|_\infty\le C/R^3$，有
$$
              \boxed{\quad
                  \pi[z_0^3\bar z_f^3]\asymp\sqrt{k_R}\,g_R^{3/2}.
               \quad}                                             \tag{2}
$$
末节允许部分内档不合格。结论没有把右侧的 $\sqrt{k_R}$ 换成 $b_R^2/\sqrt{g_R}$，两者之间仍需下向比较。

## 余图上的两色

(1) 蕴涵 $k_{\lfloor cR\rfloor}\lesssim_c k_R$，由轴值单调。上界及下界失败时的两盒构造都用[检验 (4)–(7)](../blocktilt/testcharge.md#先让两个一次系数消失)。具体地，沿下界失败的进一步子列，取 $0,e_1$ 附近两个小盒 $A,B$ 及远侧非负光滑体窗 $w$，已按磁单位归一，$\pi|z_w|^2\lesssim1$。先在有限体积抽一条 $w\to w$ 的未归一普通桥，记实际时间为 $T_i$。在余下平方半径 $1-T$ 上抽自旋，给两根实轴 $a=1,2$ 分别开 Ising 簇。记 $y_i^a$ 为该轴实色绝对值，包含余图半径及 $\sqrt2$，$D_i^a$ 为含 $i$ 的开块，$v_D^a=\sum_{j\in D}w_j y_j^a$。置
$$
       Y_i=\sum_{a=1}^2 T_i y_i^a v_{D_i^a}^a,\qquad
       H(E)=\frac{\sum_{i\in E}Y_i}{R^3\sqrt{k_R}} .
$$
$E$ 取格点集，下文盒名直接指放大 $R$ 倍后的格点集。$\mathbb E_*$ 指全部未归一积分。该页按[单次和两次切口](../replica/vanishing.md#一条普通桥上的非负读数)已得
$$
       \limsup_R\limsup_{\rm vol}\mathbb E_*[H(A)+H(B)]=0,\qquad
       \liminf_R\liminf_{\rm vol}\mathbb E_*[H(A)H(B)]>0 .         \tag{3}
$$

取任一固定偶数 $m\ge4$。对每点 $i$ 有
$$
                        \limsup_{\rm vol}\mathbb E_*Y_i^m
                                     \lesssim_m1.                  \tag{4}
$$
确实 $T_i\le1,\ y_i^a\le\sqrt2$。给定开块后对块符号取均值，有 $(v_D^a)^m\le(\sum_C (v_C^a)^2)^{m/2}$，后者由 Jensen 至多为该轴 $w$ 磁窗的条件 $m$ 阶矩。把磁腿与普通桥在[同一张图](../traceaxis/active.md#普通链的绝对时间)上合并，放开桥的两端配法，由非负性只须初图的 $m+2$ 阶实磁矩，按[单侧荷源 (2)](../../phase-diagram/charge.md)及旋转不变性有界。

若 $i_1,\dots,i_m$ 在 $A$ 或 $B$ 的一个边长 $d$ 格盒内，彼此距离至少 $d/L$，$L$ 固定，$d$ 为宽纪录，则
$$
         \limsup_{\rm vol}\mathbb E_*\prod_{j=1}^m Y_{i_j}
                    \lesssim_{m,L} k_{1\vee\lfloor c_L d\rfloor}^{m/2}.
                                                                    \tag{5}
$$
$c_L>0$ 还可依赖 $m$。将每个 $Y$ 选择一轴展开。逐轴保留开块条件时，因每对腿在同一块上，每块总腿数为偶。故放大为该轴全部腿作一次符号平均，再用实配对非负放开两轴的配法限制。此时每处 $i_j$ 在余图只有一枚普通腿，另有 $m$ 枚 $w$ 腿。对各标记时序切开原桥，每个 $i_j$ 再有两枚腿，一条接前一处、一条接后一处，首末处与窗相接。标记彼此互异，故三枚腿之间无自配。合并回初图，逐配法用[任意多处混色三荷 (4)](triple.md#一座小盒和远窗)，含 $m+2$ 枚 $w$ 腿，空带按 $d$ 支付。所有时序和配法数均只依赖 $m$，得到 (5)。

## 按标记分格

取 $m$ 使 $\delta=m(3-\sigma/2)-3>0$，再取大二幂整数 $L$。对 $d=L^j\le R$，以嵌套边长 $d$ 的格胞分割 $A$，记
$$
               F_j=\limsup_{\rm vol}
                          \sum_{E\text{ 为该档格胞}}\mathbb E_*H(E)^m.
$$
边界格胞与 $A$ 相交后计入。按[普通桥分格](../twoplane/average.md#普通桥分格)，对固定配置在 $E$ 内按 $Y_i/\sum_E Y$ 独立抽 $m$ 次，零和不计。若彼此距离均至少 $d/L$ 的概率不到一半，某一直接子胞的质量至少为整胞的 $1/(54m^2)$。这是因为一个子胞的距离小于 $d/L$ 的伙伴至多来自 $27$ 个相邻子胞，含本身。其余配置用两倍分离部分的 $m$ 阶和上控。于是由 (4)、(5)、(1) 和 $O((R/d)^3)$ 个格胞，
$$
 \begin{aligned}
       F_0&\lesssim_m R^{3-3m}k_R^{-m/2}\lesssim_m R^{-\delta},\\
       F_j&\le(54m^2)^m F_{j-1}
                  + C_{m,L}(d/R)^{3m-3}
                              (k_{1\vee\lfloor c_Ld\rfloor}/k_R)^{m/2}\\
           &\le(54m^2)^m F_{j-1}+C'_{m,L}(d/R)^\delta .
 \end{aligned}
$$
取 $L$ 使 $(54m^2)^m<L^\delta$。迭代到最大档，该档只有 $O_L(1)$ 个格胞。对 $B$ 相同，得到 $\limsup_R\limsup_{\rm vol}\mathbb E_*[H(A)^m+H(B)^m]<\infty$。与 (3) 首式插值，两盒的二阶矩都趋零，和 (3) 次式矛盾。证明 (2)。

## 在不合格内档的代价

给出不需要所有内档合格的版本。取 $R=L^J$ 为宽纪录，$r_j=L^j$。称在一份固定常数和指数下为宽纪录的档为好，余者为坏，置 $E_j$ 为 $(0,j]$ 内的坏档数。若某个 $\sigma<6,\ \nu>6$ 满足
$$
    k_{r_j}/k_R\lesssim
               L^{\sigma(J-j)-\nu(E_J-E_j)}
                           \qquad (0\le j\le J),                   \tag{6}
$$
则取 $m,L$ 如上，仍有 (2)。确实在坏档用 $F_j\le L^{3m-3}F_{j-1}$。好档的增加额用前面递推的第二行，并以 $j-a$ 代替内缩后的下标，$a$ 固定，低于零取零。由 (6) 至多为
$$
                      C_{m,L}L^{-\delta(J-j)-\nu m(E_J-E_j)/2}.
$$
底层费用也是如此。每经过一个坏档的放大被最后一项吸收，所有好档放大至多 $(54m^2)^{m(J-j)}$，求和有界。

例如若沿一列 $r$ 有 $k_r\gtrsim r^{-\kappa},\ b_r\gtrsim r^{-\beta}$ 且
$$
                           \kappa+6(\beta-1)<6,                   \tag{7}
$$
则取 $\sigma$ 充分靠近六、$\nu$ 充分靠近六、$\rho<2$ 充分靠近二，使 $\sigma-\kappa>\nu(\beta-1+\epsilon)/(\rho-1+\epsilon)$，$\epsilon>0$ 充分小。重复[计入坏段的纪录 (4)–(6)](../blocktilt/payment.md#计入坏段的纪录)，以 $\sigma$ 代 $4-\delta$，即有正对数上密度的 $R$ 满足 (6)。具体地该页 (5) 给坏档个数，$\sigma j+\log_L k_{r_j}-\nu E_j$ 在所选大下标上至少线性增长，在坏档严格下降，每步上升有界，所以严格刷新纪录的好档具所需密度且满足 (6)。由 $k_r\lesssim b_r^3$，仅假设 $\liminf(-\log k_r)/\log r<4$ 也足够。
