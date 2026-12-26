# 删段两端半径不同与第二条路的次序

**研究推导，待复核。** 以下给[任意阶强倾斜估计](cost.md)的确定性求和。采用[真二荷计数](tick.md)中的 $\Lambda$ 与相同的 $A,B,\Theta,k(s),U_s$。为容许删除段只有一个位置，取
$$
      \rho>\max(3-\alpha,59/20),\qquad
      \lambda=7/10,\quad\eta=1/32,\quad\zeta=1/16.
$$
[延拓单段](chain.md)、[较短辅助端](strong.md)及[强倾斜求和](cost.md)在此参数上照旧。确实缩小 $\lambda$ 时，原单段插值的幂仍在 $(0,1)$，较短辅助端只用 $\lambda\le1$，两次求和用 $\zeta>\eta$ 和 $1-\lambda-2\eta-\zeta>0$。外层的 $1/4$ 改为 $3\lambda-2=1/10$。

此页用未缩短的 $\Theta$。记
$$
 \begin{aligned}
    V_s&=\Theta_s^\lambda\Lambda_s^\zeta,\qquad
    P_s=U_s^\lambda\Lambda_s^\zeta,\qquad w_s=s^{3/2}B_s,\\
    F_s(j)&=s^3 P_s^{2+j}/\Theta_s^{1+j},\\
    M_s&=A_s^2/(B_s\Theta_{k(s)}V_s^2),\\
    \chi&=2\rho-3-4\lambda>0,\qquad
    W_s=w_{k(s)}^2 (k(s)/s)^\chi .
 \end{aligned}
$$

$F_s(j)$ 支付半径 $[s,2s)$ 的一个正中心位置并有 $j$ 枚第一条路的端点和两枚第二条路的端点。$M_s$ 支付同一尺度一枚负二荷的位置，除以 $s^3 B_s$ 的标记选法后得到。若标记半径在 $[c s,C s]$，可改用 $M_{\max(1,c s)}$。为免前一真二荷纪录在舍入时改变，以下各点半径均先按同一个固定小倍数向下取二进档，所有标记半径需不小于相应档值。

## 一段的费用

有
$$
           M_t\lesssim(s/t) M_s\qquad (s\le t).                    \tag{1}
$$
事实上 $M_t\asymp A_t\Theta_t^{1-2\lambda}/(\Theta_{k(t)}\Lambda_t^{2\zeta})$，其中 $1-2\lambda<0$，余下按滑动红外。

若一段的首点、末点分别在半径档 $s,t$，且为两个不同位置，则
$$
  \boxed{\quad
   F_s(1) F_t(1) M_s^2 M_t A_{\max(s,t)}
        \lesssim W_s W_t \frac{V_t}{V_s}\min(1,t/s).
  \quad}                                                           \tag{2}
$$
在 $A_{\max(s,t)}$ 一项中已允许对实际删除弦的长度求和，即使弦远短于这一半径。若 $s,t$ 不可比，弦长可比于较大者，直接用 $G\lesssim A$。若可比，第一点固定后在相应盒内对第二点求和，$\sum_{r\lesssim s} r^3 A_r\lesssim s^3 A_s$
按二进求和成立，因为 $\rho<3$。故第二点的体积与实际弦的 $G$ 一同支付即可。

为证明 (2)，记 $\Delta_r=\Theta_r/\Theta_{k(r)}$，$Q_r=U_r/\Theta_r$，则 $M_r\asymp A_r\Delta_r/V_r^2$。左边等于固定倍数内的
$$
          w_s^2 w_t^2\,
              Q_s^{3\lambda} Q_t^{3\lambda}
              \Delta_s^2\Delta_t
              \frac{V_t}{V_s}
              \frac{A_{\max(s,t)}}{A_t}.
$$
对 $h=1,2$，由[两项比的乘积 (2)](chain.md#真二荷之间)，
$$
      Q_r^{3\lambda}\Delta_r^h
          \le (r/k(r))^{3\lambda},\qquad
          w_r^2\asymp w_{k(r)}^2 (k(r)/r)^{2\rho-3}.
$$
最后一项用滑动红外，得 (2)。如首末是同一位置，则
$$
              F_s(2) M_s^2\lesssim W_s/\Theta_s.                   \tag{3}
$$
此时删除弦付一，只有一份正中心位置和一段第二路入边的标记。直接计算左边可比于
$w_s^2 Q_s^{4\lambda}\Delta_s^2/\Theta_s$，再用同一乘积界。

## 两侧的壳表

取中央根 $o$，它的半径档为一。取[有序稀疏叶](../leaf.md)中的一张固定壳表，$J$ 是两侧非零壳总数。按[端点位置和的分块](position.md#分块)取 $L=V$，把倍增门槛改成足够大的固定数。取各非中央块的首末位置，首端半径档为 $s_j$，末端半径档为 $t_j$。
每个首端的档只有固定多种可能。可取门槛使每侧相邻首端的 $V_{s_j}$ 至少倍增，且
$$
                        \prod_j V_{t_j}/V_{s_j}\le C^J.            \tag{4}
$$
两点都由该文 (1)–(2)，因为 $V$ 单调且固定倍率增量有界。若首末同一位置就只作一个顶点，否则两个端点都作顶点。暂设不同块的端点和中央根互不相同。以 $v$ 记非根顶点，档为 $r_v$，数目为 $n\le 2J$。

对一个径向档 $r$ 置 $b(r)=\lfloor\log_2\Lambda_r\rfloor$，$N_b$ 计该档对应的全部非根顶点数。令
$$
      E_0=\sum_v\log(r_v/k(r_v))+\sum_j\log_+(s_j/t_j).
$$
则有
$$
                \boxed{\qquad \sum_b N_b^2\le C(n+E_0).\qquad}     \tag{5}
$$

事实上，一个 $b$ 档由固定多个相邻 $\mathcal T$ 半径之间的半开区间 $[a,a')$ 组成。每侧首端与每侧末端分别求和，最后合并。若一个首端 $s_j$ 在该区间，$\Theta_{k(s_j)}\le 2\Theta_a$。因此
$$
              \log(V_{s_j}/V_a)
                            \le C+C\log(s_j/k(s_j)).
$$
若末端 $t_j$ 在内，则
$$
        \log(V_{s_j}/V_a)
           \le C+C\log(t_j/k(t_j))+C\log_+(s_j/t_j).
$$
在第二种情形，每侧去掉该区间中最早的一个末端后，其余相应的首端均有 $V_{s_j}\ge c V_a$，因为下一块的首端半径至少为上一块末端的固定正倍数。各首端的 $V$ 至少倍增。所以在这两式中，各自左边除去至多一项后求和，下界为 $c n'^2-Cn'$，$n'$ 为该组的端点数。对固定多组作 Cauchy 即得 (5)，不要求相邻真二荷纪录的间距有界。

## 第二条路

让第二路 $B$ 遍历根与全部非根顶点的次序。由根向两侧分别定向。每条边 $e$ 的端档为 $r_{\rm par},r_{\rm ch}$，取标记的尺度
$r_e=\max(r_{\rm par},r_{\rm ch})$。于是
$$
     \prod_{e\in B} M_{r_e}\le
         C^n\prod_v M_{r_v}\,2^{-D_B},\qquad
     D_B=\sum_{e\in B}\log_{2,+}(r_{\rm par}/r_{\rm ch})
$$
由 (1)。若全部档在 $[1,2^N]$，则
$$
         \sum_{B}2^{-D_B}
           \le C^{1+n}\left(\frac{C(N+n+1)}{1+n}\right)^n
                                               \prod_b N_b! .      \tag{6}
$$
确实，两侧的向上跳动总和不超过 $2N+D_B$。先指定左右各有多少顶点、每一步跳动的符号，再给 $n$ 步分配和不超过 $2N+2D_B$ 的非负整数，壳号序列已定。最后按壳号指派有标签顶点，至多 $\prod_b N_b!$。
将
$2^{-D_B}{2N+2D_B+n\choose n}$ 对 $D_B$ 求和即可。可用 $2^{-D_B/2}$ 求和，另一半乘组合数取上确界，用 $\binom mn\le (em/n)^n$。

## 合计

固定两侧的有点壳，$J=o(N)$。每个非中央块给第一路一枚尺度为 $s_j$ 的标记。第二路的标记如上。对每份顶点表，令 $\mathfrak C$ 为
$$
       \prod_v F_{r_v}(j_v)\;
       \prod_{\text{首末异点块}} A_{\max(s_j,t_j)}
       \prod_j M_{s_j}\;
       \prod_{e\in B} M_{r_e},
$$
$j_v=1$ 或 $2$ 视该顶点是一个还是两个端点。删除弦的空间和已包含在此式。允许再乘以下各因子任意固定次幂。

* 各顶点、各标记的 $H$。
* 各 $\Lambda$ 档内顶点及标记总数的阶乘。

还允许各标记相对其指定半径档的固定倍率浮动，费用中仍以下端作 $k$ 的下标。这里每个标记的 $H$ 可用对应的指定档值。浮动时 $\Lambda$ 档至多改变固定格数。每一层的标记都可归在标记半径档对应的顶点上，且每个顶点至多被收三次（两条第二路边和一条第一路连接）。故两类阶乘总对数至多
$$
                C \sum_b N_b\log(2+N_b)+C n .
$$
对 $H$ 由[有效荷比](effective.md)及[局部对数的合计](general.md#换回未缩短的荷比)另付 $e^{o(N)}$ 和同类阶乘。每个二进物理壳只涉及固定多个 $\Lambda$ 档。

因此对于任意 $0<\chi'<\chi$，有
$$
       \boxed{\quad
       \sum_{\text{端点档表},\,B}
          \frac{\mathfrak C}
               {\prod_v [w_{k(r_v)}^2 (k(r_v)/r_v)^{\chi'}]}
                                     \le e^{o(N)} .
       \quad}                                                       \tag{7}
$$
这里不再给各端点加一次空间体积。事实上由 (2)–(4) 和 (6)，左边在每张档表上至多
$$
   e^{o(N)}
       \exp\left(C\sum_b N_b\log(2+N_b)
                        -c E_0\right).
$$
用 $C n\log(2+n)\le\delta n^2+C_\delta n$ 并在 (5) 取 $\delta$ 充分小，尚可留出 $\exp(-c' E_0)$。首端档的选择数逐块有界。设第 $j$ 块所占首末有点壳号是 $a_j,b_j$。其末端档上限是 $b_j+O(1)$，在 $a_j$ 以下有保留的 $(t_j/s_j)^{c'}$ 衰减。因此全部末端的求和只多付
$C^{1+J}\prod_j(1+b_j-a_j)$。由每侧各区间之和至多 $N$，算术几何平均给 $e^{o(N)}$。首末是否重合的选择亦只付 $2^{O(J)}$。这证明 (7)。

(7) 在给定各连接段一枚合格标记的费用后，合并了两个方向的尺度、第二路的次序和局部密度。尚未消去各顶点的 $w^2$。若标记半径远小于其指定端档，或标记贴近另一端而须付大的邻近倍率，这些费用也不在 (7) 内。
