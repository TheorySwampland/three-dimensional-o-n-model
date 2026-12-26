# 有噪分隔的整段首荷响应与精度曲线

**条件推导，待复核。** 取[小真盒与完整外部](exterior.md)的假设与记号。内侧 $U=Q_r$，外侧 $V$ 含 $\partial Q_n$，外侧可只读 $\{n\le|x|_\infty<\ell n\}$ 的真表，$\ell>1$ 固定。以下用
$$
       \rho=r/n,\qquad d=u_1(n)/u_1(r),\qquad
       B=B_{1,r},\quad H=H_{1,n},\quad b_r=E|B|^2 .
$$

## 任意向量测量

给定 $V$ 读任一有限维有界实向量 $X=X(V)$ 的 Brownian 报告 $Y_s=sX+W_s$，独立标准噪声。写
$$
 \begin{aligned}
       A_s&=E_P[X\mid U,Y_s]-E_P[X\mid Y_s],\\
       J_s&=2d\Re\!\left(\bar B\operatorname{Cov}(X,H\mid Y_s)\right).
 \end{aligned}
$$
复协方差取双线性，第二行只用外侧边缘的后验。$P,Q$ 为真实两端及独立两端加上同一报告。存在 $\delta>0$ 使
$$
 \boxed{\qquad
           E_P\int_0^\infty |A_s-J_s|^2ds\le C d^2\rho^\delta .
     \qquad}                                                         \tag{1}
$$
误差不依赖维数、幅度或读数类型。对任何依 $U$ 及整份报告选取的算子范数至多一的可测矩阵 $D_s$，
$$
    \left|E_P\int|D_s A_s|^2ds-E_Q\int|D_s J_s|^2ds\right|
                                              \le C d^2\rho^{\delta/2}.
                                                                    \tag{2}
$$
若 $X$ 恢复 $H$，对任意只依 $Y$ 过程的停时 $\sigma$，右端的比较项取停后全坐标即给
$$
        E_P\int_\sigma^\infty |A_s|^2ds
              =2d^2 b_r E|H-E[H\mid\mathcal Y_\sigma]|^2
                                           +O(d^2\rho^{\delta/2}),  \tag{3}
$$
$\mathcal Y_\sigma$ 为停时报告资料。特别是确定时间 $\sigma=t$ 时给定 $Y_t$ 即可。

在 $\rho$ 充分小时用 $K=2d\Re(\bar B H)$ 和 $L=(1+K)Q$。据[外部熵估计 (8)](exterior.md)，$D_{\rm KL}(P\Vert L)\le C d^2\rho^{\delta_0}$。取 $\delta\le\delta_0$ 使 $d^2\le C\rho^\delta$。按[两份报告漂移](brownian.md#先用线性密度换掉两端联合律)，
$$
 E_P\int\left|A_s-\frac{J_s}{1+E_Q[K\mid U,Y_s]}\right|^2ds
                                   \le 2D_{\rm KL}(P\Vert L).
$$
在 $Q$ 下 $\int |J_s|^2ds$ 是有界预测鞅的二次变差，尺度 $Cd^2$ 上有[一致指数矩](brownian.md#协方差的二次变差)，在 $L$ 下亦然。故在 $P$ 下均值至多 $Cd^2$，去分母只付 $Cd^4$，得 (1)。对 $D_s$ 选出的 $J_s$ 平方积分，$Q$ 与 $L$ 均值差至多 $Cd^3$，$L$ 与 $P$ 均值差由[指数矩换测度](martingale.md#有界预测的平方和)至多 $Cd^2\sqrt{D_{\rm KL}(P\Vert L)}$。再用 (1) 及 Cauchy 得 (2)。其余 $\rho$ 用总能量界并放大常数。最后 $Q$ 下 $B$ 与报告独立，$E B^2=0$。对 $H$ 的预测鞅在停后使用等距即为 (3)。

两只分离真盒也有相同结论。用[两盒的首荷与相对熵 (5)](principal.md)的 $c,B_r,B_s$ 分别代替 $d,B,H$，$\rho$ 按该文定义。

## 原始磁报告

现在只取 $V=\{n\le|x|_\infty<\ell n\}$。用 $1/n$ 作格距，$a_n=u_1(n)$，格胞信号
$$
          X_i={s_i\over n^{3/2}a_n},\qquad i\in V .
$$
精度 $t$ 的报告除以 $\sqrt t$ 后是[逐点磁化报告](../pressure/response.md)的格胞坐标。写
$$
      C=(-1,1)^3,\quad W=\ell C\setminus\overline C,\qquad
      R_\ell(t)=E|H_1(C)-E[H_1(C)\mid \sqrt t\,\Phi|_W+N]|^2 ,
$$
$\Phi$ 为同一二点单位的两分量磁场，$N$ 为独立两分量白噪声，$H_1(C)=P_{\overline C^c} Z_1$ 为[外侧首荷极限](exterior.md#外侧预测的强极限)。$t=0$ 时不读表，$t=\infty$ 时给定整个 $W$ 的磁场。则 $R_\ell$ 连续非增，$R_\ell(0)=h_1(C)$，$R_\ell(\infty)=0$。当 $n\to\infty,\ r/n\to0$，允许固定 $r$，
$$
 \boxed{\qquad
     \sup_{0\le t\le\infty}
     \left|{1\over 2d^2 b_r}\,
          E_P\int_t^\infty\frac{\sum_{i\in V}
                |E[s_i\mid U,Y_s]-E[s_i\mid Y_s]|^2}{n^3a_n^2}\,ds
                              -R_\ell(t)\right|\longrightarrow0 .
       \qquad}                                                       \tag{4}
$$
因而在这里的联合极限，任意趋于无穷的精度序列都消去首荷尺度的全部尾能量，任意趋于零的精度都保留全部首荷能量。

为证 (4)，由 (3) 只须处理 $E|H-E[H\mid Y_t]|^2$。对 $m=\lfloor(1-\epsilon)n\rfloor$ 用 $H_{1,m}$ 代替 $H$，有
$$
 \begin{aligned}
   E|H_{1,m}-H|^2
      &= h_m+h_n-2{u_1(n)\over u_1(m)}h_n\\
      &\longrightarrow 2h_1(C)\big(1-(1-\epsilon)^\Delta\big).
 \end{aligned}
$$
第一式用壳预测塔性，$h_j=E|H_{1,j}|^2$。这一步留下固定正隙，且均方替换误差对任意精度都相同。固定 $\epsilon$，$H_{1,m}$ 的极限为 $\mathscr D_{1-\epsilon}H_1(C)$，它可从 $(1-\epsilon)C$ 内读取。由[给定真内盒和固定精度报告的强极限 (5)](../entropy/conditioned.md#一端无噪的强极限)，任一 $t_n\to t<\infty$ 时对该有界变量的预测平方收敛。具体地，在内盒真边缘乘独立白噪声上有报告条件密度的一阶强收敛，和 $H_{1,m}$ 的乘积亦然。对所有模不超过固定常数的报告函数取最小均方误差，此误差因两份系数的一阶收敛而收敛。舍去余量得有限 $t$ 的结论，也给连续性。

最后 $H_1(C)$ 可从 $W$ 的固定磁窗逐次逼近，而任一固定光滑磁窗在精度趋于无穷时可由报告恢复，故 $R_\ell(\infty)=0$ 并且在此连续。预测误差非增，所以 $t_n\to\infty$ 也有收敛。精度紧化后即得一致收敛。(4) 的极限次序有几何比趋零，未单由此证明任一固定比上的屏蔽。
