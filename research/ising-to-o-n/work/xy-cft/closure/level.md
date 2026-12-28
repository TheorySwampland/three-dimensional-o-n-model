# 真实速度在整个倒数长窗口保持同一方向和大小

**原格推导，待复核。** C145 用 [C144](kernel.md#结论) 的假设、符号和端点。特别 $Q$ 的荷群阶数局部最小，$s_i$ 为到两端的步数，$D_*(t)$ 是真实对称矩阵，$v_i=|V(t_i)|$。固定 $P>6$。下面只有一份 $v_i$ 分母，允许 $v_i/a_i^2$ 比 $a_i$ 的每个幂都小。

## 结论

若 W 失败，可在 C144 的同一列选择中进一步要求，对每个固定 $C>0$，
$$
 \boxed{\begin{aligned}
       \sum_{|j-i|\le C/a} v_j\Lambda_j&=o(a v_i),\\
      \sup_{|t-t_i|\le C/a}
         \left(\frac{|V(t)-V(t_i)|}{v_i}
              +\frac{|D_*(t)V(t)|}{a v_i}\right)&\longrightarrow0 .
 \end{aligned}}                                                    \tag{1}
$$
这里 $a=|e_i|$，$\Lambda_j=|D_*(t_j)V(t_j)/v_j|^2$，$v_j=0$ 时取零。$v_i>0$，$w_i\ge s_i^{-P/2}$，$a s_i\to\infty$。所有 [C139 (1)](epoch.md#结论) 的结论均保留。与 C144 的差别在于**整段**速度的相对误差趋零。证明同时给 C144 的另一条路线，只用 [C143 (1)](bend.md#两份估计) 的前两行。

## 区间的分配

先求第一行。设无法取得，则如 [C144 的四类](kernel.md#假定没有同时的选择)，有固定 $B\ge1$、$c_1,c_2>0$，可使充分小的固定邻域内每个第二种内点依次满足下列至少一条。写 $a_i=|e_i|$，$I_i=\{j: |j-i|\le B/a_i\}$。
1. $a_i s_i\le10(B+2)$。
2. $w_i<s_i^{-P/2}$。
3. $\sup_{j\in I_i} w_j\ge c_1 a_i^2$。
4. $\sum_{j\in I_i} L_j\ge c_2 a_i w_i$，其中 $L_j=v_j\Lambda_j$。

只给首次满足的类别分配。反设给出的 $B$ 可加大，$c_1$ 可降低，故可令 $B c_1$ 足够小。第四类有
$$
                   |h_l|\asymp a_i\quad(l\in I_i)
                                                                    \tag{2}
$$
由 [C139 (2)、(4)](epoch.md#正向行给沿途的共同标尺)，因为 $I_i$ 内 $s_l\asymp s_i$，$\sum_{l\in I_i} w_l\le 3B c_1 a_i$，两端和格长指数尾在 $I_i$ 上总共小于 $a_i$ 的任意预定幂。

在 [C144 (3)](kernel.md#先修正速度模的差) 的原函数 $E_i=\bar{\mathcal E}_i+q\Delta_-v_i$ 中，照旧先保留 $c_3(w_i^2+L_i)$ 正项，$c_3>0$。对第一种内点及第二种内点中的第一至三类，完全按 C144 作分配和端部累加。只替换第四类的办法。对这类每个 $i$，从 $j\in I_i$ 向 $i$ 分配
$$
                    b_{ij}=\mu a_i^2 w_i\,
                               \frac{L_j}{\sum_{k\in I_i}L_k},
                           \qquad \mu>0 .
$$
第四类总共从每个 $j$ 支出至多 $C\mu L_j$。确实每项至多 $\mu a_i L_j/c_2$。按 (2) 有 $a_i\asymp |h_j|$，且这样的 $i$ 至多 $C/|h_j|$ 个。取 $\mu$ 充分小，再把 C144 (3) 中的 $\varepsilon_1$ 取到小于 $\mu/2$。第四类得到的增量仍至少为 $c(w_i^2+L_i+a_i^2w_i)$，扣去指数尾即可。

切口 $l$ 处修改原函数值，仍按 [C138 的指示差](brake.md#分配原函数的增量)。第四类发生跨越时 $|h_l|\asymp a_i$，该 $i$ 的全部分配至多 $\mu c_1 a_i^4$，故这批修改至多 $C|h_l|^3\le C(d_l')^{3(\gamma-\epsilon)}$，与 [C139 (8)](epoch.md#只用附近最先累计的速度) 相同。若端部余量过小则没有跨越。

## 长度估计

在每一内点置
$$
        G_i=w_i+\sqrt{L_i}+
              \begin{cases}
                 r_i^{\beta+\delta},&\text{第一种},\\
                 a_i^2,&\text{第二种}.
              \end{cases}
$$
$E_i'$ 为实际分配后的原函数，$E_i''=E_i'+z_i$，$z_i$ 包括第一类端部的 $\mu' a_i^4$、第二类的 $C s_i^{-P/2}$ 及指数尾，按 C144 取，$|z_i|\le C s_i^{1-P_1}$，$P_1=\min(4,P/2)$。于是所有内点均有
$$
       \begin{aligned}
            E_{i+1}''-E_i''&\ge c w_i G_i,\\
         |E_i'|+|E_{i+1}'|&\le C G_i^{1+\theta}.
       \end{aligned}                                                \tag{3}
$$
第一行用 $w_i\sqrt{L_i}\le(w_i^2+L_i)/2$。第二类虽未收足 $a_i^4$，但 $w_i a_i^2\le C s_i^{-P/2}$，故把该上盖系数加大即可。第二行在这两类低速步也适用，因为 $G_i$ 始终包含 $a_i^2$，详见 [C144 (4)](kernel.md#分配与端尾)。

取 $\phi(x)=\operatorname{sgn}(x)|x|^{\theta/(1+\theta)}$。当 $G_i\ge s_i^{-(P_1-1)/(1+\theta)}$ 时，由 (3) 有 $\Delta\phi(E_i'')\ge c w_i$。否则 $\Delta\phi(E_i'')\ge0$ 而 $w_i$ 至多为这份可和端尾。非内点仍用 $z_i$ 非减和 $r_i\le C m_i^{-1/\delta}$。因此 [C144 (5)](kernel.md#同时取根和加斜率) 以 $A_i^\circ=\phi(E_i'')$ 成立。按同页[固定邻域首出](kernel.md#在固定邻域排除首出) 得矛盾。于是有 C139 的全部结论及 (1) 第一行。

## 从平均平方恢复逐点方向

固定 $C$，下文可把 $C$ 换为更大的固定数，报告步长 $\ell$ 的换算也包括在内。记 $U=\max_{|j-i|\le C/a}w_j$。在这一段 $U=o(a^2)$，$s_j\asymp s_i$，$v_i\asymp w_i\ge s_i^{-P/2}$。任意所需的指数尾在整个区间求和后仍可使其为 $o(a^B v_i)$，$B$ 任意固定，因为 $s_i a\to\infty$ 且 $m_j\gtrsim s_i^\xi$。

在 $[t_j,t_{j+1}]$ 上按[真实矩阵方程](../extended/matrix.md#结论)，
$$
                 |V(t)-V(t_j)|\le C(v_j\sqrt{\Lambda_j}+w_j^2)
                                                +\mathrm{tail}_j .
$$
确实在本步用 $\Delta D_*=O(w_j)+\mathrm{tail}_j$ 及 $\|D_*\|=o(1)$ 吸收 $V(t)-V(t_j)$ 即可，不需要该步速度的下界。整段求和得到
$$
 \begin{aligned}
       \sup_t |V(t)-V(t_i)|
         &\le C\left(\sum_j v_j\Lambda_j\right)^{1/2}
                     \left(\sum_j v_j\right)^{1/2}
                        +O(U^2/a)+o(v_i)\\
         &=o(\sqrt{U v_i})+o(U)+o(v_i) .
 \end{aligned}
$$
$\sup_t$ 和求和用同一整数端点区间。由 $w_j\le C v_j+\mathrm{tail}_j$ 先得 $U=O(v_i)$，再得 $\sup_t |V(t)-V(t_i)|=o(v_i)$。于是整个实段有 $|V|\asymp v_i$ 且 $D_*(t)-D_*(t_i)=O(v_i/a)+o(a)=o(a)$。

给较小窗口中任意 $t$，在其左右各取一份长度 $\ell/a$ 的区间，按 (1) 第一行在其中分别有报告端 $t_l,t_r$ 使
$$
                   |D_*(t)V(t_l)|+|D_*(t)V(t_r)|=o(a v_i) .
$$
冻结 $D=D_*(t)$，则 $V'=-D V+G$，$\sup|G|=o(a v_i)$。非负谱从 $t_l$ 正向传递，负谱从 $t_r$ 反向传递。对每个本征值 $\lambda$，将传递式乘 $\lambda$ 后，误差的绝对积分核为 $|\lambda|e^{-|\lambda|s}$，在正半轴的积分不超过一。维数固定，故 $|D V(t)|=o(a v_i)$，得 (1) 第二行。此处无需有 $\|D\|=O(a)$。

## 按实际位移取放大

取上述列，再令 $u=\lim V(t_i)/v_i$，$\tau$ 取任意固定紧区间，$j=i+\lfloor \tau/(\ell a)\rfloor$。有
$$
 \boxed{\begin{aligned}
   \frac{a}{v_i}(x_j^\sharp-x_i^\sharp)&\longrightarrow
                                            \tau\mathcal J u_{\rm m},\\
   \frac{a}{v_i}(\bar e_j-\bar e_i)&\longrightarrow\tau u_{\rm bot},\\
   \frac{a}{v_i}(D_*(t_i+\tau/a)-D_*(t_i))&\longrightarrow
                                             -4\pi\tau\mathcal C(u),\\
   \frac{a}{v_i}(r^\pm_O(t_i+\tau/a)-r^\pm_O(t_i))
                           &\longrightarrow\tau c_{\pm,O}\langle e_O,u\rangle
                                      \qquad(d_O=3).
 \end{aligned}}                                                     \tag{4}
$$
各极限关于 $\tau$ 一致。前三式分别用 [Ca7](../calibration/common.md#固定坐标)、[C141 (2)](smooth.md#结论)、[真实矩阵的导数](../extended/codazzi.md#结论)，由 (1) 在每步误差一致为 $o(v_i)$，格长尾和端尾按上节处理。末式先对[两向全纯坐标的导数](../extended/slope.md#结论)积分，再用[两端值的近似](../extended/scalar.md#结论)，代价 $O(v_i)$ 在本尺度可忽略。对 $d_O\ne3$，末式左侧极限为零。第二行不将 $\bar e$ 换回 $e$。

特别若 $\langle e_O,u\rangle\ne0$，则两向都必有
$$
                  \boxed{\qquad
                   \frac{a}{v_i}\min(r_O^+(t_i),r_O^-(t_i))
                                      \longrightarrow+\infty .
                     \qquad}                                       \tag{5}
$$
确实 [两向下盖](../extended/ray.md#两个实际坐标) 给出负部只有指数尾。取符号使 (4) 末式严格为负，再令 $|\tau|$ 任意大即得。(5) 允许这些坐标仍是 $o(a)$，尚不能由此断言 $u_{\rm bot}$ 仅支在 $v_*$ 的正分量上。
