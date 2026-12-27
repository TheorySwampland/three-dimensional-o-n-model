# 只在小于指定距离幂的一侧检验角势

**研究推导，待复核。** 仍取[交替求和](sum.md)的片、坐标、步长 $\ell$ 和时间尾。$K$ 为临界自由 XY 的全部磁聚点，$m_\infty$ 为共同角势。实际角势 $G_t$ 取[同一真格校正](../equator/step.md)，令
$$
       E_i=m_\infty-G_{t_i},\qquad
       B_i=\int_{t_i}^\infty H_\nu(t)^2\,dt,\qquad
                       R_i=H_\nu(t_i).
$$
$B_i$ 是全轴的量，允许其积分窗离开当前片。这里不把 $\rho_i$ 解释为到解析驻定集的距离，仍是到全部同片真实聚点柱的距离。

## 一步的两个用途

写 $L(r)=\log(e/r)$，$r>0$ 充分小。固定 $M\ge2$，$\mathcal S_M$ 如[两类步](sum.md#绝对长度)。任给正的非减函数 $\omega$ 满足
$$
                        \int_0^1\omega(r)\,\frac{dr}{r}<\infty .
$$
定义
$$
       \mathcal B_M=\{i\in\mathcal S_M:E_i>w_i\omega(w_i)\}.
$$
对留在片内的任一列晚期访问，若两端的柱极限不同，则
$$
            \boxed{\qquad
              \frac{\sum_{i\in[a,b)\cap\mathcal B_M}w_i}
                   {\sum_{a\le i<b}w_i}\longrightarrow1 .
                  \qquad}                                         \tag{1}
$$

特别地，若 W 失败，在任意原始的非空无非磁三次正底片内，先给定 $M$、$\omega$，就能取到一列满足 (1) 的访问。只须对该次选片的更小非空相对开片，在 $\mathcal S_M$ 上证明 $E_i\le Cw_i/L(w_i)^{1+\epsilon}$，便能推出 W。常数及任意 $\epsilon>0$ 可在选片后固定。前者是必要条件，后者仍是充分条件。

### 先付角势小的步

由[整轴亏损 (1)](../equator/deficit.md#整轴及单次访问)和[全轴平方和](../equator/global.md)，
$$
 \begin{aligned}
             B_i&\le C(E_i+C'R_i^2+C'e^{-c t_i^{\xi/2}}),\\
           B_i-B_{i+1}&\asymp_\ell R_i^2,\qquad B_i\to0 .
 \end{aligned}                                                     \tag{2}
$$
第二行用固定间隔和指数包络。若原角势估计的包络指数与柱检测不同，可选两处共同足够小的 $\nu$ 并再定片，见所引整轴式。令 $\mathcal D$ 为片内所有满足 $w_i\ge2s_i$ 且 $E_i\le w_i\omega(w_i)$ 的步。任取 $2^{-k-1}<w_i\le 2^{-k}$ 的首个此类指标。由 $s_i=e^{-t_i^\beta}$、$\beta<\xi/2$ 有
$$
                B_i\le C 2^{-k}(\omega(2^{-k})+2^{-k}) .
$$

在该档的所有 $\mathcal D$ 指标上有 $w_j\le C2^k(B_j-B_{j+1})$。因此
$$
    \sum_{\substack{j\in\mathcal D\\2^{-k-1}<w_j\le2^{-k}}}w_j
                         \le C(\omega(2^{-k})+2^{-k}).
$$
对 $k$ 求和可收敛。此处允许这些步散在任意多次访问中，夹着任意多次速度比它们大得多的步。现在用[交替式 (2)](sum.md#绝对长度)，$\mathcal P_M$ 在总长中占比趋零，$\mathcal D$ 和时间尾的总和在尾段趋零，而每次非退化访问有固定长度下界。即得 (1)。

### 只须在一个小片

若 $K$ 非单点，取前述任意小片内一点 $P$。可选一只以 $P$ 为中心的小闭球，落在有效实际邻域内，且有另一聚点在球外。沿固定 $\ell$ 的实际轴，每一聚点仍可由子列取得。取趋于 $P$ 的时刻及此后首次出球，末端子列趋向同一有效片内球面上的 $Q$，因单步弱位移趋零。两端字母柱极限可由共同规则取得且相异，于是有一列如 (1) 的访问。这也证明了所述充分条件，因为它使 $\mathcal B_M$ 为空，取 $\omega(r)=C/L(r)^{1+\epsilon}$ 即可。这里使用的是比[每个完美子族的判据](../isolation/passage.md)更强的上游结论 $K=F$。
