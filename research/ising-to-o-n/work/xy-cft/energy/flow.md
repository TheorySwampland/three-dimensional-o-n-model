# 真实方形内的局部时间平移酉群

**条件定理，研究推导待复核。** 对自由端点 $\beta_\chi$ 的 XY 磁复返列，保留[正时间核分解](warm.md#正时间核分解)的带权压强条件。以下将[共同生成元](generator.md)的四阶控制改成一阶，取得自伴性、局部平移的精确实现及真实格点上的群逼近。尚未证明无须压强前提，也未证明不同位置的这些算子可由同一密度相加而得。

## 结论

采用[全补因子极限](generator.md#结论)的 $\mathcal N_r$、物理时间生成元 $H$ 和 $G=1+rH$。取
$$
             O_\rho=\{(t,x): |t|+|x|_\infty<\rho\}
$$
并允许任意固定空间中心。存在自伴算子 $T$ 从属于 $\mathcal N_r'$，使
$$
 \boxed{\begin{split}
     &\operatorname{Dom}H\subset\operatorname{Dom}T,\qquad
           \|T\xi\|\le(C_r/r)\|G\xi\|,\qquad  T\Omega\ne0,\\
     &e^{itT}X e^{-itT}=e^{itH}X e^{-itH},\qquad
             X\in M(O_{r/32}),\qquad |t|\le r/32 .
 \end{split}}                                                        \tag{1}
$$
可以取 $\langle\Omega,T\Omega\rangle=0$。此时 $e^{itT}$ 在 $\mathcal N_r'$ 中，是支在 $Q_r$ 内同一列真实格点有界自伴读数所生成的酉群的强极限，在各紧时间窗上一致。这里没有对产生该极限的格点读数要求一致算子范数。

给定 $\nu>1$，还可令
$$
       \|\operatorname{ad}_{rH}^j(rT)\xi\|
               \le C_r^{j+1}(j!)^\nu\|G\xi\|\qquad(j\ge0),            \tag{2}
$$
其中各交换子先在光滑能量域上按型定义。故 $\|(1+rH)^j rT\Omega\|\le (C'_r)^{j+1}(j!)^\nu$。对 $\mathcal D_\infty=\bigcap_{j\ge0}\operatorname{Dom}H^j$，两算子 $T$ 和 $e^{itT}$ 均保持此域。常数可依赖 $\nu$，若[压强条件](warm.md#正时间核分解)在各半径一致则常数亦一致。

## 加宽外代数

以下使用无量纲时间单位，$K=rH$，$\alpha_s=e^{isK}(\cdot)e^{-isK}$。取
$$
  \mathcal M=M(O_{r/4}),\qquad \mathcal M_0=M(O_{r/8}),\qquad
  \mathcal C=\left(\bigcup_{|s|<1/8}\alpha_s(\mathcal N_r)\right)'' .
$$
此时对 $|s|<1/4$ 有 $[\alpha_s(\mathcal M),\mathcal C]=0$，由[单位速度的实现](radius.md#局部实现)即得。对 $|s|<1/8$ 有 $\alpha_s(\mathcal M_0)\subset\mathcal M$。[热映射](generator.md#内区的热映射)给 $\mathcal M$ 上的核分解。

用[联合正映射的一阶能量界](linear.md)代替[共同生成元的 (8)](generator.md#从联合态导数到局部作用)，其余证明对 $\mathcal M_0$ 与 $\mathcal C$ 不变。具体地，在每个有限参考上对正表示曲线的导数用实正交关系和 Riesz 表示，再对有限输入表的纯化作极小极大，此时取输入权 $J=G^{-1}$。相应的受控导数在每个有限输入表连续，见[平移内测试](linear.md#平移内测试以固定所求的导数)。得到定义在 $\mathcal D=\operatorname{Dom}K$ 上的对称 $S$，满足
$$
 \begin{split}
   &\|S\xi\|\le C_r\|G\xi\|,\qquad
       \langle S\xi,Y\eta\rangle=\langle\xi,YS\eta\rangle
                                    \quad(Y\in\mathcal C),\\
   &i\big(\langle S\xi,XY\eta\rangle
               -\langle Y^*X^*\xi,S\eta\rangle\big)
           =\left.\partial_s\right|_0
                       \langle\xi,\alpha_s(X)Y\eta\rangle
                     \quad(X\in\mathcal M_0,\ Y\in\mathcal C).
 \end{split}                                                         \tag{3}
$$
两端在 $\mathcal D$ 中。减去真空均值不改这些等式。

## 平滑与自伴性

取支在 $(-1/32,1/32)$ 的实非负 Gevrey 阶 $\nu$ 光滑函数 $g$，积分为一，在 $\mathcal D$ 上定义
$$
                   L=\int g(s)e^{isK}S e^{-isK}\,ds .
$$
向量积分连续，因为 $\mathcal D$ 的图范数下时间平移仍强连续。此时 (3) 中的 $S$ 可换成 $L$，只须取 $X\in M(O_{r/16})$ 和 $Y\in\mathcal N_r$，甚至允许 $Y$ 在 $|s|<1/16$ 的 $\alpha_s(\mathcal N_r)$ 的并所生成的代数中。对 $\alpha_s(L)$ 在 $\mathcal D$ 上取导数，等于把导数移到 $g$，于是 (2) 对 $L$ 代 $rT$ 成立。

令 $B=[G,L]$ 按型定义。由 (2) 知 $\|B\xi\|\le C_r\|G\xi\|$。置 $R_\epsilon=(1+\epsilon G)^{-1}$。在 $\mathcal D$ 上有
$$
          [L,R_\epsilon]=\epsilon R_\epsilon B R_\epsilon .
$$
此式只需在型中将两端乘 $R_\epsilon$。右端一致有界且强趋零，因 $\epsilon G R_\epsilon$ 强趋零。若 $\eta\in\operatorname{Dom}L^*$，用对称性将此式延至
$$
          L R_\epsilon\eta=R_\epsilon L^*\eta+
                               \epsilon R_\epsilon B R_\epsilon\eta .
$$
由此 $\eta$ 属于 $L$ 的闭包的定义域，即 $L$ 本质自伴。取 $T=\overline L/r$。对任意 $Y\in\mathcal N_r$，(3) 的第一行表示 $Y\eta\in\operatorname{Dom}L^*$ 且 $L^*Y\eta=YL\eta$ 对 $\eta\in\mathcal D$ 成立。通过图闭包即知 $T$ 从属于 $\mathcal N_r'$。

## 实现内区群作用

先把 $X\in M(O_{r/32})$ 在时间上作充分窄的光滑小平均。对任意 $|s|<1/32$ 的紧子区间，平均后 $\alpha_s(X)\in M(O_{r/16})$。此族范数可微，保持 $\mathcal D$，所以
$$
                   [rT,\alpha_s(X)]=[K,\alpha_s(X)]
$$
在 $\mathcal D$ 上成立，右侧有界。因 $\mathcal D$ 为 $T$ 的核心，等式延至 $\operatorname{Dom}T$，且 $\alpha_s(X)$ 保持此域。因此 $e^{-isrT}\alpha_s(X)e^{isrT}$ 在该域上求导为零。撤去小平均并用强连续性得到 (1) 的第二式及端点。若 $T\Omega=0$，由[远处的局部循环性](generator.md#时间平均和磁场)和从属性得 $T=0$，由 (1) 知内磁场真空向量静止，与非零的中心化二点及聚簇矛盾。

交换子界 (2) 给出 $L\mathcal D_\infty\subset\mathcal D_\infty$，只需将左端各次 $G$ 移向右端。对群的域不变性，取有界自伴 $L_\epsilon=R_\epsilon L R_\epsilon$。它对各 $j$ 保持 $\operatorname{Dom}G^j$，该图范数下有界，且在光滑域上
$$
           \|[G^j,L_\epsilon]\xi\|\le C_{r,j}\|G^j\xi\| ,
$$
常数与 $\epsilon$ 无关。事实上 $[G^j,L]$ 展开成正阶 $\operatorname{ad}_G^k(L)$ 乘 $G^{j-k}$ 的有限和，$G$ 与 $R_\epsilon$ 交换。故可对 $e^{isL_\epsilon}$ 的图范数平方求导，用 Gronwall 得图范数增长至多 $e^{C_{r,j}|s|}$。在 $\mathcal D$ 上 $L_\epsilon\xi\to L\xi$，因而其预解式在 $(L\pm i)\mathcal D$ 上强收敛，继而在全空间强收敛。由自伴算子演算其群强收敛，由图范数下半连续性得所述域不变性。

对支在 $O_{r/32}$ 的任意光滑紧支磁测试 $f$，在 $\mathcal D_\infty$ 上还有
$$
              [T,\phi(f)]\xi=[H,\phi(f)]\xi .                        \tag{4}
$$
由 (3) 的平滑版本对场指数参数求导，使用[涂抹场的能量域](../modular/local.md)，再由两种算子均保持光滑域即得。故可在同一域上对这些场的任一有限词使用 Leibniz 律。

## 同一列格点读数

$a$ 为格距。沿上述磁列，对任一 $\xi\in\mathcal H$，用 $\xi_a\to\xi$ 表示[真平面的强代表](../action/transfer.md)。存在同一列支在 $Q_r$ 的有界自伴格点算子 $T_a$，使对每个 $\xi_a\to\xi$ 和每个 $t_0<\infty$，
$$
                   e^{itT_a}\xi_a\longrightarrow e^{itT}\xi
                           \quad (|t|\le t_0\text{ 一致}).             \tag{5}
$$
还可要求在任一事先指定的可数 $\mathcal D$ 输入表及其固定强代表上有 $T_a\xi_a\to T\xi$。

确实，$T$ 的实谱截断是 $\mathcal N_r'$ 中的有界自伴算子，它在每个固定 $\mathcal D$ 输入上按范数逼近 $T$。按[真格点局部逼近](generator.md#真实格点逼近)，对可数表可逐级选择所需的 $T_a$。在表中并入 $T$ 的可数图核心。对每个核心向量 $\xi$，以 $(T_a\pm i)\xi_a$ 作为 $(T\pm i)\xi$ 的强代表，即知预解式强收敛。由稠密性及预解式范数上界一，收敛可用于任意向量和任意强代表。进而由预解式多项式稠密性，对 $C_0(\mathbb R)$ 的函数演算均有强收敛。先用紧谱光滑截断逼近给定向量，格点侧的相应尾范数也小；在固定紧谱上带截断的 $e^{itx}$ 随 $|t|\le t_0$ 为范数紧集，即得 (5)。这里可分性只用于磁空间取可数核心，群收敛对代表的变更不再有误差放大。
