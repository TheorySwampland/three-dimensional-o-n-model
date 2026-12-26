# 任意半径的多中心荷表

**研究推导，待复核。** 沿用[有效荷比](effective.md)的临界自由 XY、$s,r,A,\widetilde\Theta,\Lambda$。记 $V=\Lambda^{1/2}$。以下不要求任何半径属于纪录集，也不要求二荷盒和次幂增长。点下标取相应 $s$ 半径。

取按半径非减排列的不同正中心 $x_1,\ldots,x_m$，重数为正整数 $d_j$。负端有 $k$ 枚二荷 $u_i$，另有四枚普通端 $z_l$，$\sum d_j=2k+4$。设 $R_i=s(u_i)$，满足
$$
      \#\{i:L\le\Lambda_{R_i}<2L\}\le M\qquad(L\ge1).
$$
每个 $u_i$ 到所有其它标签、每个 $z_l$ 到所有正中心的 $r$ 距离至少为 $c_0$ 乘相应两半径的最大值。四个 $z_l$ 可相互重合。所有半径不超过 $R$。置 $l_j=\min_{h<j}r(x_j,x_h)$，则
$$
 \boxed{\begin{aligned}
     & C\left(\sum_j d_j x_j-2\sum_i u_i-\sum_{l=1}^4 z_l\right)\\
     &\quad \le C_*^{1+k} V_R
         \prod_{l=1}^4\frac{A_{z_l}}{V_{z_l}}\,
         \prod_{i=1}^k\frac{A_{R_i}^2}{\widetilde\Theta_{R_i}V_{R_i}^2}\,
         \prod_{j=2}^m V_{l_j}
         \prod_{j=1}^m \left(\frac{V_{x_j}}{\widetilde\Theta_{x_j}}\right)^{d_j-1}.
 \end{aligned}}                                                     \tag{1}
$$

$C_*$ 只依赖模型、$c_0,M$。仍可把 $V_{l_j}$ 换成 $V_{x_j}\min(1,\Lambda_{l_j}/\Lambda_{x_j})$。下文以[固定密度版](density.md)、[重合端](active.md)及[共同源](source.md)为基础，说明去掉其半径条件的改动。

## 任意外点的同步归纳

固定 $c=c(c_0,M)$ 充分小。先处理 $R_i$ 都超过充分大的固定常数时的辅助表。按[有效半径的辅助端 (4)](effective.md#分离的两点与辅助端)选 $v_i$，$s(v_i)=R_i$，$W_i=G_{v_i u_i}$。同时令 $|v_i-u_i|_\infty\le c_0R_i/8$，保证不同层端点的分离。外点只要求距每个偶极的各端至少为 $c$ 乘两半径最大值，无需半径合格。每个半径都有外点，仍按[固定密度版的壳上计数](density.md#结论与假设)。

沿用[三个同时估计 (3)–(6)](density.md#三个同时的估计)中的 $I,J,\beta_0,\eta=1/8$，有以下改动。

* 对 $i\in I,\ J=I\setminus\{i\}$，两个外点 $x,y$ 仍可任意接近。将相对变化 (3) 中的 $\chi_i$ 换为
  $$
       \chi_i(x,y)=\min(1,\Lambda_{R_i}/\Lambda_l,\Lambda_h/\Lambda_{R_i}),
           \quad l=\min(s(x),s(y)),\quad h=\max(s(x),s(y)).
  $$
  因 $[l,h]$ 以外的两列按 $\Lambda$ 倍增求和至多 $C M$，该文 (4) 不变。
* 四腿 (5) 的每对重合标签改用 $\sigma(\{p,p\})=1/\widetilde\Theta_p$。除此以外 $B_I(E),\sigma$ 与该文相同。
* 传递 (6) 保留 $K_I(x,y)/G_{xy}$ 与 $D,\widehat D$ 两个函数。所有半径都在定义域内。

空表四腿直接用[相对四腿 (2)](effective.md)。原[空表验证](span.md#穿过任意径向偶极表的四腿估计)中从 $t$ 到两对各自半径的费用不变，重合项用[有效荷比 (1)](effective.md#半径与真荷)。

由较短表的传递和粗界，改动后的相对变化式按下式得到。记
$$
   L_J(x,y)=K_J(x,y)/G_{xy}.
$$
若 $s(x)\le R_i\le s(y)$，则
$$
       \frac{L_J(x,u_i)L_J(v_i,y)}{L_J(x,y)L_J(v_i,u_i)}
                                \lesssim1
$$
由传递因子的直接消去。反向同理。$R_i<l$ 或 $R_i>h$ 时，右边只须再乘 $\chi_i^{-2\eta}$，由该文 (4)、(6)。故用[两个实际方向经过一层 (5)](effective.md)就得到
$$
       \frac{K_J(x,u_i)K_J(v_i,y)}
             {K_J(x,y)K_J(v_i,u_i)}
                         \lesssim \epsilon\,\chi_i(x,y).            \tag{2}
$$

[四腿归纳步](density.md#四腿的归纳步)现在仍逐项适用。在[换向误差 (5)](span.md#换向后的两个新间隙)中将 $\chi_i$ 换为用四个原端点半径最小值与最大值构成的新 $\chi_i$。在最小端以内、最大端以外，各自可和。单端一侧内层的新增间隙仍给 $\Lambda$ 的 $1-\eta$ 次衰减。分离条件中的 $c$ 不变。重合标签对的 $\sigma$ 在误差乘积里完整保留，证明中未再用 $G\asymp A$。

最后[恢复传递](density.md#从四腿恢复传递)的 (8) 所需的是在两对 $\Lambda$ 相差足够大时
$$
           G_{pa}G_{qb}\asymp G_{pb}G_{qa}.
$$
若 $p,q$ 在内，由[远方两个方向 (3)](effective.md#分离的两点与辅助端)左、右两边都可比于 $G_{0a}G_{0b}$。因此 (8) 对 $L_I$ 仍成立。中间试点及无穷远试点都可照取，恢复传递的常数仍不依赖四腿归纳常数。这样无需在任一外端使用 $G\gtrsim A$。

## 消去辅助标签时保留方向

在[重合端比较](active.md)中，令
$$
     H_I(x,y)=G_{xy}
         \begin{cases}
              D(s(x))/D(s(y)),&s(x)\le s(y),\\
              \widehat D(s(y))/\widehat D(s(x)),&s(x)>s(y).
         \end{cases}
$$
在任一表中增删一层，$H_I$ 只改变固定倍数。比较两个半径上的两个公共外点，用 (2) 和传递即可。同层 $u_i,v_i$ 作为某一端时，只在另一端按半径分离的条件下互换，用[辅助端的相对比较 (4)](effective.md)。此时方向的 $G$ 也只改变固定倍数。此外，若 $x,y$ 与第 $i$ 层均按半径分离，则
$$
                H_I(x,u_i)H_I(v_i,y)\lesssim
                        W_i \chi_i(x,y) H_I(x,y).
$$
这是 (2) 的同一计算，使用传递因子的比值时不必要求 $x,y$ 相对 $I$ 的其它层分离。

对[一次近的异号配对 (2)](active.md#一次近的异号配对)应证
$$
        F_{I\setminus\{i\}}(p,v_i;u_i,u_i)
                   \lesssim K_{I\setminus\{i\}}(p,u_i)
                                     W_i/\widetilde\Theta_{R_i}.
$$
该证明中，删去 $\ell\ne i$ 时第一项的两腿乘积改用
$$
           H_L(v_i,u_\ell)H_L(v_\ell,u_i)/W_\ell
              \lesssim W_i\chi_\ell(v_i,u_i),
$$
$L$ 为其余表，两个半径相同故 $H_L(v_i,u_i)=W_i$，右边除以 $W_i$ 后可和。第二项仍由 (2) 与新间隙的 $\Lambda$ 衰减求和。空表主项改用[近异号腿 (6)](effective.md)，不要求 $v_i,u_i$ 固定倍分离。随后[消去背景负端](active.md#消去背景负端)的第二项把 $A_i$ 改为 $W_i$ 即可。
所以[该文 (1)](active.md)对新 $H_I,\widetilde\Theta$ 仍成立，其中 $\alpha_I(u_i)=\widetilde\Theta_{R_i}$，$\alpha_I(v_i)=W_i$。

## 额外的一枚外端

取 $R_*$ 为首个至少 $8R$ 的 $\mathcal E_*$ 半径，选点 $y$ 满足 $s(y)=R_*$。由定义 $\Lambda_{R_*}\asymp\Lambda_R$。$D$ 统一乘常数使 $D(R_*)=1$。在[共同负源](source.md#倾斜后的两次求和)中额外加一枚 $y$，权 $V_{R_*}/A_{R_*}$。对每个正中心 $p$ 有 $G_{py}\asymp A_{R_*}$，所以该项足以给出 $C_I(p-\omega)\gtrsim D(s(p)) V_R$。其余每个实际端 $a$ 都有 $G_{pa}\lesssim A_{\max(s(p),s(a))}$，故[源权比较 (2)](source.md#倾斜后的两次求和)的上界仍成立。用同样两次求和及同号微分，提取系数时不取额外的 $y$。四枚 $z_l$ 各除以自己的权 $V_{z_l}/A_{z_l}$。这就得到 (1)。

若 $R_i$ 低于辅助端所需的固定阈值，将这枚 $u_i$ 当作两枚普通源标签，按相同权 $V_{R_i}/A_{R_i}$ 提取。它们的数目有固定上界，且 $\widetilde\Theta_{R_i}$ 有界，故仍得 (1)。

## 换回未缩短的荷比

若 $R\to\infty$，$k=o(\log R)$，且每个二进半径壳的中心标签数（按重数计）有统一上界，则 (1) 中 $\widetilde\Theta$ 可以全部换成 $\Theta$，总代价 $R^{o(1)}$。由开头的密度假设，每个二进壳上的负二荷枚数也有统一上界。利用[有效荷比 (1)](effective.md)与 $H$ 的总和控制，额外因子至多
$$
               \left[\frac{C(1+\log R)}{1+k}\right]^{C(1+k)} .
$$
若中心标签数未限，令 $n_b$ 为第 $b$ 个二进壳上的正标签数。还允许再乘 $\prod_b(n_b!)^C$ 即可。例如以 $m_b$ 记包括负二荷在内的标签总数，用
$$
           \prod_{m_b>0}\left(\frac{H_{2^b}}{m_b}\right)^{m_b}
                \le\left(\frac{\sum_{m_b>0} H_{2^b}}{\sum_b m_b}\right)^{\sum_b m_b}
$$
及 $m_b^{m_b}\le e^{m_b}m_b!$ 即得。这样的阶乘代价可与[端点位置和 (3)](position.md)中的预留项相配。

这里仍需负二荷相对中心及彼此按径向半径分离。若相遇表中两位置在大半径上相距甚近，或标记的真实选法不足，单用 (1) 尚不能得到二荷盒和的正增长幂。
