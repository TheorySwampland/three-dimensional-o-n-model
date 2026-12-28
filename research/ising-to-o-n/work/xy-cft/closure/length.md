# 在活动同阶的真实弧长内保持低速

**原格推导，待复核。** C146 取 [C142](endpoint.md#附近聚点都在同一磁零层图上) 的荷群阶数局部最小聚点 $Q$。沿用 [C139](epoch.md#结论) 的选择，$s_j$ 为到两端的步数，$w_j$ 为全局速度包络加格长尾，$a_i=|e_i|$。$D_*(t)$ 为真实对称矩阵，$v(t)=|V(t)|$。仍假设 W 失败。

## 结论

存在 $c>0$ 和趋于 $Q$ 的一列实际段 $[l,r]$，中心 $i$，$a=a_i=d^{\gamma+o(1)}$，$d=r_i\to0$，使
$$
 \boxed{\begin{aligned}
    &\sup_{l\le j\le r}(w_j+s_j^{-2})=o(a^2),\\
    & c a\le\int_{t_l}^{t_i}v(t)\,dt\le C a,\qquad
      c a\le\int_{t_i}^{t_r}v(t)\,dt\le C a,\\
    &\tfrac12 a\le |e_j|\le2a,\qquad
          |e_j-h_j|=o(a),\qquad r_j=d^{1+o(1)},\\
    &|D_*(t_j)-D_*(t_i)|+|x_j^\sharp-x_i^\sharp|\le C a .
 \end{aligned}}                                                     \tag{1}
$$
第三、四行在两端各删去至多 $o(a)$ 真实弧长后成立，所余每一步均为第二种内点。也可先将两端略缩后令全部结论在整段成立。由 (1) 每一侧的时间长度都是 $1/a$ 的发散倍。与 C139 的区别在于两侧各有一份固定正倍 $a$ 的**实际弧长下界**，仍未断言两端的净位移有此下界。

## 以弧长截取内外两段

令
$$
                  b_j=w_j+s_j^{-2}.
$$
相邻比和其倒数均有共同上盖。第一种内点沿用 [C138 的分配](brake.md#分配原函数的增量)。对第二种内点 $i$，若 $a_i s_i\le A$，留给端部处理，$A$ 足够大固定。其余位置有 $b_i=o(a_i)$，因为 $w_i\le r_i^{\gamma+\eta}$ 和 [C137 (5)](hull.md#两种峰)。

从 $i$ 向每一侧按次序累计 $b_j$，各自不计 $i$，直到首次达到 $\lambda a_i$，两段合并加中心得 $I_i$。以 $K\lambda a_i$ 重作得 $J_i$，$K$ 是比相邻比上盖大得多的固定数。$\lambda>0$ 取充分小，$A$ 可在其后取大。两侧都能达到，因每侧到端点必含一份 $s_j^{-2}=1$。最后一步的超出只损共同常数，故
$$
         \sum_{I_i}b_j\le C_0\lambda a_i,\qquad
                  \sum_{J_i}b_j\le C_0 K\lambda a_i ,
                        \qquad K>4 C_0 .
$$
常数 $C_0$ 只用相邻比的上盖及 $b_i=o(a_i)$，先定 $C_0$ 再定 $K$。有
$$
 \boxed{\quad
       s_l\gtrsim a_i^{-1},\qquad
       |h_l-h_i|\le a_i/10,\qquad
             |h_l|\asymp a_i\qquad(l\in J_i) .
       \quad}                                                       \tag{2}
$$
确实 $1/s_l\le 1/s_i+C\sum_{J_i}s_j^{-2}$，又有 $m_l\gtrsim s_l^\xi$。因此所有格长和段端指数尾在 $J_i$ 内求和后仍是 $O_B(a_i^B)$，$B$ 任意预定。这里整个原段每个 $s_j$ 最多出现两次。按 [C139 (2)、(4)](epoch.md#正向行给沿途的共同标尺) 取 $\lambda$ 足够小即得其余两项。

## 从局部一次较高读数取得正弧长

反设无法在以上中心中选到 $\max_{I_i} b_j=o(a_i^2)$ 的列。按缩邻域选择，有固定 $c_1>0$ 使每个这样的中心都在 $I_i$ 中有一点 $k$ 满足 $b_k\ge c_1 a_i^2$。断言有固定 $c_2,c_3>0$ 使
$$
             G_i=\{j\in J_i:b_j\ge c_2 a_i^2\},\qquad
                   \sum_{j\in G_i} b_j\ge c_3 a_i .                \tag{3}
$$
若 $s_k^{-2}\ge c_1a_i^2/2$，从 $k$ 向最近的原段端点走，$s_j^{-2}$ 不减，直至 $J_i$ 的对应端已有足够多的弧长，得 (3)。

余下 $w_k\ge c_1 a_i^2/2$。给定小的固定 $q>0$，若 $b_k\ge q a_i$ 已足够。否则从 $k$ 向每侧各找首次累计 $q a_i$ 的位置，不计 $k$。$q<\lambda$ 即可保证都在 $J_i$，所过整段的 $b$ 和至多 $C q a_i$。若有一侧所有这些位置都满足 $b_j\ge c_2 a_i^2$，即得结论。否则两侧各有一个例外 $l',r'$，在其间冻结 $D=D_*(t_k)$。按 [C139 的两向估计](epoch.md#对固定倒数长度求和)，
$$
 \begin{aligned}
       \int_{t_{l'}}^{t_{r'}} |V'(t)+D V(t)|\,dt
                              &\le C q^2 a_i^2+o(a_i^2),\\
          c' c_1 a_i^2\le v(t_k)&\le
                   C(c_2+q^2)a_i^2+o(a_i^2).
 \end{aligned}
$$
第一行只用总弧长，矩阵变化至多 $Cq a_i+o(a_i)$，$\sum w_j^2\le(\sum w_j)^2$。第二行用非负谱从左、负谱从右。取 $q$ 及 $c_2$ 足够小即矛盾，证得 (3)。

## 只按弧长收取

采用 [C141](smooth.md#结论) 的 $\bar{\mathcal E}$，参数 $\theta,\epsilon,\delta$ 按 [C139](epoch.md#结论)。不加速度模的差。在内点有
$$
   \Delta\bar{\mathcal E}_i\ge c_4 w_i^2-\mathrm{tail}_i-
        \begin{cases}
            C r_i^{2\rho-2\epsilon},&\text{第一种},\\
            \varepsilon_0 w_i a_i^2,&\text{第二种}.
        \end{cases}                                                 \tag{4}
$$
$\varepsilon_0$ 可在其它固定常数后任取。对有 $J_i$ 的第二种内点，从每个 $j\in G_i$ 分配给 $i$ 的数额为
$$
              p_{ij}=\mu a_i^2 w_i\,
                             \frac{b_j}{\sum_{k\in G_i}b_k} .
$$
主要改变是总数额含 $w_i$，允许收取位置在时间轴上任意多。

每个 $j$ 的总支出至多 $C\mu b_j^2$。确实每一项至多 $C\mu a_i w_i b_j$，所有相关 $i$ 有 $a_i\asymp |h_j|$，并且从 $i$ 到 $j$ 的整段 $b$ 和至多 $C|h_j|$。在 $j$ 左右各只须看最远一个这样的 $i$，便得相关各 $i$ 的 $w_i$ 和也至多 $C|h_j|$。最后 $|h_j|^2\le C b_j$ 由 $j\in G_i$。同理用 [C138 的切口修改](brake.md#分配原函数的增量)，跨过切口 $l$ 的这批费用至多
$$
           \sum_{i:\ l\in J_i}\mu a_i^2 w_i
                      \le C\mu |h_l|^3
                      \le C\mu (d_l')^{3(\gamma-\epsilon)} .       \tag{5}
$$
$d_l'$ 如 [C139 (3)](epoch.md#正向行给沿途的共同标尺)，余量由 (2) 保证。两处都未用 $J_i$ 的时间宽度。

取 $\mu$ 使总支出中 $w_j^2$ 的部分至多 $(c_4/4)w_j^2$，取 $\varepsilon_0<\mu/2$。写 $\mathcal E'$ 为作完两种实际分配的原函数，另在全段每一步加 $C_A s_j^{-4}$，按 [C139 的左右累加](epoch.md#短于倒数长度的端部) 写成 $z_{j+1}-z_j$，$|z_j|\le C_A' s_j^{-3}$。系数取足够大，支付总支出中 $s_j^{-4}$ 的部分及全部指数尾。对于没有 $J_i$ 的第二种内点，用
$$
             \mu w_i a_i^2\le (c_4/4)w_i^2+C_{\mu,A}s_i^{-4}.
$$
故对内点置 $F_i=w_i+r_i^{\beta+\delta}$ 于第一种、$F_i=w_i+a_i^2$ 于第二种，有
$$
        \Delta(\mathcal E'+z)_i\ge c w_i F_i,\qquad
                  |\mathcal E_i'|+|\mathcal E_{i+1}'|
                                         \le C F_i^{1+\theta} .
$$
第二式仍用 C139 的切口上盖，因为 (5) 与该处相同。取有号的 $\theta/(1+\theta)$ 次根后，若 $F_i\ge s_i^{-3/(1+\theta)}$，增量至少 $c w_i$，否则根非减，$w_i$ 已是可和尾。非内点照用 $r_i\le C m_i^{-1/\delta}$ 及 $z$ 非减。按 [C144 的首出](kernel.md#在固定邻域排除首出)，全部 $r_i$ 在固定首出段上一致趋零，故得矛盾。

## 返回所选内段

于是有 $\max_{I_i} b_j=o(a_i^2)$ 的一列。取 $[l,r]=I_i$，$a=a_i$。$a\min_{I_i}s_j\to\infty$，所以 $\sum_{I_i}s_j^{-2}=o(a)$，每侧的 $\sum w_j$ 与 $\lambda a$ 等价到 $1+o(1)$。由[实际速度与包络](../extended/matrix.md#结论)和步内包络可比，删去指数尾后两侧的真实弧长均在 $c a$ 与 $C a$ 之间。

(2) 给全段 $|h_j|\asymp a$。对任一距所选两端至少 $2/a$ 步的位置，按 [C139 末节](epoch.md#恢复整个窗口的活动) 的同一证明，其峰在 $I_i$ 内，且该位置必为第二种内点。于是 $e_j=h_j+o(a)$，$|e_j|\in[a/2,2a]$，$r_j=d^{1+o(1)}$。距端不足 $2/a$ 步的总弧长为 $o(a)$。最后矩阵及点矩的运动至多为整段弧长的固定倍加指数尾，得 (1)。
