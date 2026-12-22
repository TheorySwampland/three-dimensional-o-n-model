# 一根任意弱磁腿下的报告熵

**研究推导，待复核。** 取[振幅泊松报告](poisson.md)的有限图，$N=3,4$，两块维数均至多二，初始半径一，顶点入边强度和一致有界。$Z$ 是任一块的一个实坐标，在另一块取 $Z'$，令 $z=Z+\mathrm iZ'$。给定 $f,w\ge0$，
$$
      W=\langle Z_w Z_f\rangle>0,\qquad
      H_{wf}(i)=\langle z_i^2\bar z_w\bar z_f\rangle .
$$
用 $\mathbb P$ 表真空报告律，$\mathbb P^{wf}$ 表按 $R=\mathbb E[Z_w Z_f\mid a]/W$ 倾斜后的报告律，$a$ 为第一块平方振幅。允许 $W$ 任意小。$R$ 非负，关于 $a$ 单调，若 $Z$ 在第二块则递减。设 $\|v\|_\infty\le1$。有
$$
 \boxed{\quad
   \operatorname{Ent}(\mathbb P^{wf}\mid\mathbb P)
          \le C\sum_i v_i\,\frac{H_{wf}(i)}{W}
          = 4 C\,\frac{\int T(v)\,d\mu_{wf}}{\|\mu_{wf}\|}.
       \quad}                                                       \tag{1}
$$
这就是一根普通腿的实际时间预算。无需 W 的四点假设，这里大写 $W$ 只表示外端响应。若 $Z$ 在未观测块，该报告倾斜正是单臂的路径测度沿 (1) 式的[逐臂更新](poisson.md#保留路径)给出的报告边缘。若 $Z$ 在观测块，这是**全部**物理同色二点的报告律，不接报告的路径测度为其子测度。

## 一跳的相对熵

在 $t\in[0,1]$ 给定已读报告，写 $\nu$ 为振幅后验，$R_t=\nu R$，$\bar a_i=\nu a_i$，$d_i=\operatorname{Cov}_\nu(R,a_i)$。$R_t$ 为报告密度鞅，点 $i$ 的跳率是 $v_i\bar a_i$，跳跃时增量为 $d_i/\bar a_i$。对 $x\log x$ 用补偿公式，得到
$$
 \begin{aligned}
       \operatorname{Ent}(\mathbb P^{wf}\mid\mathbb P)
       &\le\int_0^1\sum_i v_i
                         \mathbb E\frac{d_i^2}{R_t\bar a_i}\,dt\\
       &\lesssim\int_0^1\sum_i v_i\mathbb E|d_i|\,dt
            \le \sum_i C v_i |\operatorname{Cov}(R,a_i)|.
 \end{aligned}                                                       \tag{2}
$$
首步用 $y\log y-y+1\le(y-1)^2$，$y$ 是跳后的密度除以跳前密度。可先对 $R_t+\epsilon$ 作公式再取极限。第二步用 $0\le a_i\le1$、$|d_i|\le R_t$ 和[后验振幅下界](quiet.md#积分)。末步因为 $d_i$ 符号始终一致，且报告对 $R$ 和 $a_i$ 的两个后验均值的协方差与之同号，见[同向报告的协方差](quiet.md#有报告处保留同一枚协方差)。

在初始图用对 $Z$ 正交补的内部旋转，$\operatorname{Cov}(Z_wZ_f,a_i)$ 的绝对值为另一块维数除以 $N$ 乘
$$
       \langle Z_w Z_f (Z_i^2-(Z'_i)^2)\rangle
                         = H_{wf}(i)/4 .
$$
由[一枚实际时间切口](../traceaxis/active.md#普通链的绝对时间)，$\int T_i\,d\mu_{wf}=H_{wf}(i)/2$，$\|\mu_{wf}\|=2W$，得到 (1)。

## 临界点的转移

取[磁窗集中 (1)](quiet.md#结论)的尺度列。若另有 $\sum_i v_i H_{wf}(i)\lesssim W$，则同页 (2) 在 $\mathbb P^{wf}$ 下原样成立。确实 (1) 给任意事件 $E$ 以
$$
            \mathbb P^{wf}(E)\le
          \frac{\operatorname{Ent}(\mathbb P^{wf}\mid\mathbb P)+\log2}
                         {\log(1/\mathbb P(E))}.
$$
先得到依概率收敛。以下给出高阶的统一可积性，不对 $R$ 本身假设 $L^{1+\epsilon}$ 界。

记 $F_j=\mathbb E[Z_f^{2j}\mid a]$，归一化为 $\langle Z_f^2\rangle=1$。于是对与弱腿同一块内的坐标及任意正整数 $k$，
$$
   \mathbb E^{wf}[(\mathbb E_1 F_j)^k]
         \le\mathbb E[(\mathbb E_1 R)(\mathbb E_1 F_{jk})]
         \le\mathbb E[R F_{jk}]
         \le(2jk+1)!! .
$$
先用条件 Jensen；第二步是最终后验的 FKG。末步给定振幅后用同轴单项式正关联，再用[单弱腿全部高矩 (1)](../amplitude/tilt.md#一根外腿的高阶相对估计)。对另一块坐标，第二步改用报告律下两后验均值反向单调，以上界 $\langle Z_f^{2jk}\rangle$ 结束。若换块则按相应坐标定义 $F_j$。因每一时刻报告给出的同块后验与 $R$ 正关联，同块时还有
$$
                  \mathbb E_t F_j\le
                        \mathbb E^{wf}[F_j\mid\mathcal F_t].
$$
故同块的极大估计可在倾斜律下直接取得。另一块的 $\mathbb E_t F_j$ 关于截至 $t$ 的计数与 $R$ 反向单调，故其上确界的正次幂也与终端 $R_1$ 反向单调。对有理时刻先取有限网格，报告各点各段的计数增量联合正关联，因为给定 $a$ 后独立泊松且参数同向，故其极大矩不超过真空律的相应极大矩。用右连续性再放开网格。受 $f$ 支配的各单项式由非负性和给定振幅后的角度比较控制，插值即得全部有限阶。

具体在边长 $s$ 的二荷纪录取 $f$ 为整胞 $D$ 的归一化常数窗，$v$ 支在 $D$ 且 $v_i\lesssim1/m_s$。则[弱腿的时间矩 (1)](weak.md)给所需额外上界，因而 $w$ 任意弱都成立。若规定普通臂不接报告，按[精确保留式](poisson.md#保留路径)将倾斜后的报告律再乘保留权，只要保留比例有统一正下界仍可归一化使用。这一步不能直接在第二根也任意弱的腿存在时沿用。
