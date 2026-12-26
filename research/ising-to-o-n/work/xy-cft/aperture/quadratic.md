# 真实截锥等于外楔交及一般二次增长切口

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$ 的任一磁聚点。用[磁外网](../pulserow/join.md#时空中的同一代数) $\mathcal N$，它含磁网 $M$ 且在楔上两网相同。用 $u=x+t,\ v=x-t$，横向坐标 $y$。以下不需要 W、纯幂二点、共形或模对数的共同算子域。

## 结论

令 $h:\mathbb R\to\mathbb R$ 连续，$|h(y)|\le C(1+y^2)$。写
$$
 \begin{aligned}
   W_h&=\operatorname{int}\left\{u>0,\quad
               v>\sup_z\big(h(z)-(y-z)^2/u\big)\right\},\\
   \mathcal B_h&=\mathcal N(W_h),\qquad
              V_h(s)=\Delta_{\mathcal B_h}^{-is/(2\pi)} .
 \end{aligned}
$$
取[外楔光面群](../action/horizon.md#结论)的 $U_h(t)=e^{-it\widehat P_h}$，以[共同测度的二阶矩](../action/moment.md#无穷远不留权)定义任意上述 $h$。即把所引文的 $v$ 变号，置 $\mathcal A_h=U_h(1) M(W_0) U_h(-1)$。则
$$
 \boxed{\quad
      \mathcal B_h=\mathcal A_h,\qquad
                  V_h(s)=U_h(1-e^{-s})V_0(s).
 \quad}                                                             \tag{1}
$$
特别对 $q(y)=y^2/d,\ d>0$，
$$
 \boxed{\quad
    \mathcal N(F_d)=\bigcap_{\ell\le q,\ \ell\ {\rm 仿射}} M(W_\ell),
           \qquad F_d=\{0<u<d,\ v>y^2/(d-u)\}.
 \quad}                                                             \tag{2}
$$
因此[二阶矩比较 (1)](parabola.md#三种读数)中的 $Q_N,\widehat Q$ 相同，与[已识别的有界剖面](../fixed/fold.md#结论)合用也识别该处的中项。本推导没有把 $M(F_d)$ 与 $\mathcal N(F_d)$ 等同。

## 两份切圆盘的模酉之差

先设 $h\ge0$ 局部 Lipschitz，且在一段有界区间外等于 $q$。令 $g\ge0$ 为任意紧支 Lipschitz 函数。主张
$$
                    V_{h+g}(s)V_h(-s)=U_g(1-e^{-s}).                \tag{3}
$$
证明比较两只[前缘改动的切圆盘](cap.md)与两份平直外框上的切口。取 $M$ 充分大，使 $g$ 和 $h-q$ 支在 $(-M,M)$。在 $[-4M,4M]$ 上按同一细网作非负连续折线插值 $p$ 和 $b$，分别逼近 $h,g$，取 $b$ 延零且支在 $(-M,M)$。选 $0\le\beta,\gamma\le1$，$\beta$ 在 $[-3M,3M]$ 恒一且支在 $(-4M,4M)$，$\gamma$ 在 $[-2M,2M]$ 恒一且支在 $(-3M,3M)$，均可取折线。用[原圆盘前缘](cap.md#原来的圆盘) $H_N$，给出两份替代前缘
$$
                  H_N^*=\beta p+(1-\beta)H_N,\qquad H_N^*+b .
$$
后缘不动，物理格点处仍按 $z=Ny$、纵向除以 $N^2$ 读数。对应极限剖面为 $a=\beta p+(1-\beta)q$ 与 $a+b$。在一个固定大外框内另取两份
$$
         C_N(H,L),\quad C_N(H+b,L),\qquad H=\gamma p,\qquad
         C_N(H,L)=\{H(Ny)/N^2<x<L,\ |y|<L\}.
$$
外框取 $L>2d+2$。$H\le H_N^*$，且在活动区间的一个固定邻域中前缘完全相同。因此四份集合的最大者为 $H$ 框，最小者为 $a+b$ 的切圆盘。$a$ 的切圆盘与 $H+b$ 框之并和交恰为上述两者。此处格点取同一半开规则也保持等式。

这四份真实切分的条件信息可在[共同转角试验](../selection/chart.md#矩形和共同方向)中趋零，对每个固定充分大的整数 $L$ 都成立。详细说，同时沿 $H_N^*+\tau b$ 和 $H+\tau b$ 扫过活动点，$0\le\tau\le1$。在 $b$ 的支撑附近两条前缘都是 $p+\tau b$，按[局部上盖 (1)](../selection/chart.md#有界剖面的局部上盖)取有限多个小框。所有框半宽为物理 $c_i/N$，在该邻域内，且最终都不碰圆盘的后缘和其余外框。因每个活动根处较小集合的给定包含于较大集合的给定，根增量差逐个按同一小框的双侧截断上盖。圆盘的后缘虽然也随横坐标改变，但在框外，完全不影响这个上盖。故平均费用为 $O_{p,b}(1/N)$。这一步先固定折线，未对细化中的折点总数要求统一界。

把[真实四切分的群关系 (2)](../fixed/cross.md#四份真实切分的群关系)应用到此表，得
$$
                 V_{H+b}(s)V_H(-s)=V_{a+b}(s)V_a(-s).              \tag{4}
$$
说明适用范围。两份圆盘先用[整片图的约化 (1)](cap.md#前缘改动)，两外框用[有界剖面约化 (1)–(2)](../fixed/reduction.md#结论)。在取外框穷竭以前，最小切分含固定小双锥的强制备。只须在 $W_{a+b}$ 中取 $u$ 严格位于 $(0,d)$、$y$ 有界、$v$ 充分大的小双锥，用[紧内包含](cap.md#紧内包含)及[整圆盘速度](../cofinal/speed.md#磁双锥的强实现)。最大切分的补侧含反楔内固定小双锥的强制备。两处有界制备的真空向量各自复稠密，故每个固定大 $L$ 的四张图在磁输入上均无端点谱质量。于是[四模不等式及紧时间段虚幂](../equality/compression.md#压缩的模读数与虚幂)给出
$$
   \langle V_{H+b,L}(-s)J\xi,V_{H,L}(-s)J\eta\rangle
       =\langle V_{a+b}(-s)\xi,V_a(-s)\eta\rangle .
$$
左边仅指两层超积上尚未放开外框的两份单酉作用，$J$ 是同一磁嵌入。右边两份圆盘已经约化。送 $L\to\infty$，左边由递增实图和端点截断趋于对应磁内积，即得 (4)。这里没有假定有限外框就约化磁空间。

由[有界连续剖面 (1)](../fixed/fold.md#结论)，(4) 的左边正是 $U_b(1-e^{-s})$。撤去折线逼近，$a\to h,\ b\to g$ 一致。右边两份模群均强收敛，因一致误差 $\epsilon$ 给沿 $v$ 平移 $\pm\epsilon$ 的两张图夹逼，图投影强收敛再用谱演算。左边用外楔共同测度。故有 (3)。

## 把改动区送到无穷远

取光滑紧支 $0\le\chi_m\uparrow1$，在 $[-m,m]$ 上恒一。置
$$
              g_m=\chi_m q,\qquad h_m=q-g_m .
$$
则 $W_{h_m}$ 递增，且
$$
                    \bigcup_m W_{h_m}=\{0<u<d,\ v>0\}.
$$
确实每个 $h_m$ 在无穷远仍为 $q$，故纵深不能超过 $d$。反向在任一紧含光带的部分，$u$ 有严格上界小于 $d$，上确界中 $q(z)-(y-z)^2/u$ 在大 $|z|$ 一致为负，剩余有界段的 $h_m$ 最终全零。故由[固定纵深的光带](strip.md)及递增图，
$$
                         V_{h_m}(s)\longrightarrow V_0(s)
                              \qquad\text{强算子意义下}.
$$
把 (3) 用于 $h_m,g_m$，利用共同测度的有限二阶矩送 $m\to\infty$，得到
$$
                V_q(s)V_0(-s)=U_q(1-e^{-s}).
$$
故 $\mathcal B_q$ 与 $\mathcal A_q$ 有同一模群。因 $q$ 凸，$\mathcal A_q$ 为外楔交，已经有 $\mathcal B_q\subset\mathcal A_q$。前者在后者的模群下不变，保真空条件期望在真空上是恒等，由真空分离得相等。这证明 (2)。

对任一非负局部 Lipschitz 的 $h=q+$ 紧支改动，将 $h$ 和 $q$ 各与 $\min(h,q)$ 比较，(3) 给 $V_h(s)=U_h(1-e^{-s})V_0(s)$。由 $\mathcal B_h\subset M(W_0)$ 以及模不变性，
$$
          \mathcal B_h\subset V_h(s) M(W_0)V_h(-s)
                  =U_h(1-e^{-s})M(W_0)U_h(e^{-s}-1).
$$
送 $s\to+\infty$ 得 $\mathcal B_h\subset\mathcal A_h$，再由同一模群和条件期望得相等。连续非负的紧支改动可一致逼近，仍在稍大紧段外等于 $q$。例如先插值逼近再用紧支截断混回 $q$，保持非负。图夹逼和同样的包含证明给出 (1)。

## 任意二次增长的上、下尾

现令 $h$ 为结论中的函数。设
$$
             c=\max\{0,\limsup_{|y|\to\infty}h(y)/y^2\} .
$$
$W_h$ 中只须取 $0<u<1/c$，$c=0$ 时无上限。事实上 $u>1/c$ 时上确界无穷，端点因取开内部不在其中；在严格内部，上确界在任一紧集上一致只用有界 $z$ 段。取 $c_j>c$ 严格递减至 $c$，取紧支连续窗 $0\le w_j\uparrow1$，在 $[-j,j]$ 恒一，且在所有 $c_jy^2-j<h(y)$ 的位置也恒一。可递归扩大平台使这些条件同时成立。置
$$
            h_j=w_j\max(h,-j)+(1-w_j)(c_jy^2-j).
$$
则 $h_j\downarrow h$，局部最终相同。确实两份被混合函数均随 $j$ 递减，旧窗未取满处旧的第二份不小于旧的第一份。$h_j+j$ 非负且在紧段外为 $c_jy^2$，故上一节和平移协变给 $\mathcal B_{h_j}=\mathcal A_{h_j}$。

对 $W_h$ 的任一紧内集，取 $j_0$ 充分大使 $u$ 一致小于 $1/c_{j_0}$。随后用 $h_{j_0}$ 上盖所有 $h_j$，上确界一致只需有界段，故最终在 $W_{h_j}$ 内。因此 $\mathcal B_h=\bigvee_j\mathcal B_{h_j}$。另一方面，各 $h_j$ 有共同二次上盖和下盖，$U_{h_j}(1)$ 和伴随均强收敛至 $U_h(1)$ 和伴随，且 $\mathcal A_{h_j}\subset\mathcal A_h$。将 $M(W_0)$ 的每个元素按这些酉共轭后取强极限，便有 $\bigvee_j\mathcal A_{h_j}=\mathcal A_h$。这完成 (1)。
