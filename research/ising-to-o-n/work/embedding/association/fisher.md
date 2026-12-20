# 块内旋转的两色条件信息

采用[块边界划分](block.md)的有限块 $V$、任意固定外自旋和分解代价 $\mathscr C$。所有估计的常数只依赖 $\beta$。取确定速度 $f$，块外为零。把内点写成
$$
    s_i=(r_i\sigma_i,u_i\tau_i),\qquad
    r_i=\cos\alpha_i,\quad u_i=\sin\alpha_i,\quad
                       0<\alpha_i<\pi/2.
$$
外邻的坐标绝对值也记为 $r_i,u_i$，若某坐标为零，其符号选定任一值。写
$$
 H_X=\beta\sum_{ij} r_i r_j\sigma_i\sigma_j,\qquad
 H_Y=\beta\sum_{ij} u_i u_j\tau_i\tau_j ,
$$
每条接触 $V$ 的最近邻边只计一次。给定 $\alpha$，两份独立的符号律记为 $K_X,K_Y$，分子权为 $e^{H_X},e^{H_Y}$，配分为 $Z_X,Z_Y$。$p$ 是 $\alpha$ 对平坦测度的密度，正比于 $Z_X Z_Y$。以下 $\partial_i$ 对 $\alpha_i$ 求导。

记实际符号均值为 $m_i,n_i$，正边界符号均值为 $M_i,N_i$。正边界只改外符号，不改外振幅。把外邻的实际均值取成其固定符号，正均值取成一。由 Ising 单调性，$|m_i|\le M_i$、$|n_i|\le N_i$。令
$$
 v_i=m_i n_i,\qquad D_i=\{i\}\cup\partial i,\qquad
            q_i^*=\max_{x,y\in D_i} M_x N_y .
$$
不要求各均值严格正。角分数为
$$
 L_i=\beta\sum_{j\sim i}s_i\wedge s_j
     =\sigma_i\tau_i\partial_i(H_X+H_Y),\qquad Z=\sum_i f_i L_i .
$$
记 $R_i=\mathbb E[L_i\mid\alpha]$，$R=\sum_i f_i R_i$。则
$$
   R_i=\beta\sum_{j\sim i}(r_i m_i u_j n_j-u_i n_i r_j m_j)
       =p^{-1}\partial_i(pv_i),\qquad
             |R_i|+|v_i|\le C_\beta q_i^*.                           \tag{1}
$$
后一等式通过对均值分子微分得到。$v_i$ 在 $\alpha_i=0,\pi/2$ 都为零，因为相应的一色在该点脱耦。故给定其余振幅时 $R_i$ 均值为零。

## 先平均不探索的颜色

在[单臂估计 (2)](block.md#单点中心量与一个颜色的探索)的证明中，用
$$
 \widehat L_i=\mathbb E[L_i\mid (X_j)_j]
    =\beta\sum_{j\sim i}(X_i u_j n_j-u_i n_i X_j)
$$
取代星形闭边修正中的 $L_i$，保留速度 $f_i$。这是可行的，因为给定 $X$ 后第一色开闭与余下第二色符号独立，故任意第一色边界划分读数 $F$ 及强制本星全闭后的 $F_{i,0}$ 都有
$$
     \mathbb E[\widehat L_i F]=\mathbb E[L_i F],\qquad
     \mathbb E[\widehat L_i F_{i,0}]=\mathbb E[L_i F_{i,0}]=0.
$$
其余鞅差证明不变，由此
$$
 \mathscr C(Z)\le \mathbb E Z^2+
    C_\beta\sum_i f_i^2\mathbb E\big[\mathbf1_{A_i^X}
                                       \max_{j\in D_i}N_j^2\big].     \tag{2}
$$
在[增密双臂估计 (5)](block.md#两条路径的版本)中也可作相同替换。给定振幅后，$A_i^X$ 的概率至多为 $\sum_{x\in D_i} M_x$，因为可先放回删去的星，再用任意固定外符号下的到界概率与全接线比较，见[无穷簇的计数](recurrence.md#无穷簇的计数)。

## 只剩振幅的分解问题

把 $Z-R$ 写成
$$
         Z-\mathbb E[Z\mid\alpha,\sigma]
                +\mathbb E[Z\mid\alpha,\sigma]-R .
$$
第一项给定第一色边界划分 $\Pi_X$ 后中心化，第二项给定 $\Pi_Y$ 后中心化。两项正交，平方范数之和至多 $\mathbb E Z^2$。因此若有只读 $(\alpha,\sigma,\omega^X)$ 的 $K$ 满足
$$
            \mathbb E[K\mid\alpha]=0,\qquad
            \mathbb E[K\mid\Pi_X]=\mathbb E[R\mid\Pi_X],              \tag{3}
$$
可将 $K$ 和 $R-K$ 分别加入上述第二项和第一项，得到
$$
             \mathscr C(Z)\le 2\mathbb E Z^2+4\mathbb E K^2 .
                                                                         \tag{4}
$$
这里 $K$ 给定 $\Pi_Y$ 后仍中心，且 $\mathbb E[RK]=0$，所以两对分解各自的平方和之和为 $\mathbb E Z^2+2\mathbb E K^2$。

### 给定振幅后的闭星比

记 $C_i=\{\omega_i^X=\varnothing\}$ 表示第一色在接触 $i$ 的六条边上均闭。用两种不同的归一
$$
               b_i=\Pr(C_i\mid\alpha),\qquad
               c_i=\Pr(C_i\mid s),
$$
它们都至少为 $e^{-12\beta}$。第一种选择为
$$
              K=\sum_i f_i R_i\psi_i,\qquad
                          \psi_i=1-\mathbf1_{C_i}/b_i .
$$
这满足 (3)。事实上给定 $\alpha,C_i$ 后，第一色其余开边的律是删去 $i$ 星的图上的律，故不再依赖 $\alpha_i$。这是因为每条所闭边对给定端号的未归一化权恰为 $e^{-\beta r_i r_j}$。对内角 $\alpha_i$ 用 (1) 积分，即得 $\mathbb E[R_i(1-\psi_i) F(\Pi_X)]=0$。

以 $Z_X^{-S}$ 表示删去接触 $S$ 的边而保留独立内点先验的符号配分。两个不同的非邻点有
$$
         \mathbb E[\psi_i\psi_j\mid\alpha]
             =\frac{Z_X^{-\{i,j\}} Z_X}
                    {Z_X^{-\{i\}} Z_X^{-\{j\}}}-1 .                  \tag{5}
$$
分子分母中的全闭边权完全相消。令 $G_X^+(x,y)$ 为第一色正边界未截断符号二点，按外符号为正延至 $V\cup\partial V$。记
$$
        g_{ij}^X=\sum_{x\in D_i,y\in D_j}G_X^+(x,y),\qquad
        M_i^*=\max_{x\in D_i} M_x .
$$
对所有 $i,j$，
$$
       |\mathbb E[\psi_i\psi_j\mid\alpha]|
                  \le C_\beta (g_{ij}^X)^2,\qquad
       |\partial_i m_j|\le C_\beta M_i^* g_{ij}^X .                     \tag{6}
$$

### 混号场下的两个局部协方差

令 $P$ 为第一色正边界律，$K_0$ 为实际第一色律。分别独立抽取 $\sigma^+,\sigma$，令 $A=(\sigma^++\sigma)/2,B=(\sigma^+-\sigma)/2$，外符号也如此。给定分歧集，$A,B$ 各在自己的诱导子图上取非负场，两组独立。根据[两份不同场的比较](sandwich.md#两份不同场)，对任意点表 $S,T$，
$$
          0\le \mathbb E[A_S B_T]\le\mathbb E[A_S]\,\mathbb E[B_T].
$$
下标表示连乘。条件图上的边强为原强度的两倍，在下面的估计中始终先对分歧集平均再比较原边强二点。

给定分歧集后，每组符号奇数表的期望至多为各单点均值之和。两张奇数表的乘积均值至多为各跨表二点之和。两式均由非负场的开边表示得到，因为每个不接正鬼点的开簇必须含偶数枚标签。平均后仍有这两条上界，而
$$
  \mathbb E A_x,\mathbb E B_x\le M_x,\qquad
  \mathbb E[A_x A_y],\mathbb E[B_x B_y]\le G_X^+(x,y).
$$
最后两项由展开、$|K_0(\sigma_x\sigma_y)|\le G_X^+(x,y)$ 和 $M_xM_y\le G_X^+(x,y)$ 直接得到。

取局部符号单项式 $F,G$，支在 $D_i,D_j$，计入固定外符号。令 $\delta F=F(\sigma^+)-F(\sigma)$，$\delta G$ 同理。有恒等式
$$
 \operatorname{Cov}_{K_0}(F,G)=
     \mathbb E[\delta F\,\delta G]-\operatorname{Cov}_P(F,G)
                     -\mathbb E[\delta F]\mathbb E[\delta G].
$$
当 $F,G$ 都为偶数次时，差的展开在两色各含奇数枚标签。因此
$\mathbb E[\delta F\,\delta G]\le C (g_{ij}^X)^2$，
$\mathbb E[\delta F]\le C (M_i^*)^2$，对 $G$ 同理，且以上各量非负。由 $M_i^*M_j^*\le g_{ij}^X$，最后一个乘积也有相同平方上界。取 $K_0=P$ 重复第一项的估计即可界定 $\operatorname{Cov}_P(F,G)$。若 $F$ 为偶数次而 $G=\sigma_j$，此时 $\delta G=2B_j$，故第一项至多为 $C M_i^*g_{ij}^X$，其余两项的绝对值也同样受控。常数只需覆盖单星上无重复标签的单项式。

两星点集重合时 (6) 的第一式直接由对角二点为一得到。其余情形令 $W_i=\exp(-\beta r_i\sigma_i\sum_{x\sim i}r_x\sigma_x)$。式 (5) 即
$\operatorname{Cov}_{K_0}(W_i,W_j)/(K_0(W_i)K_0(W_j))$。将 $W_i,W_j$ 分别展开为星上的偶次单项式，系数绝对值和一致有界，故第一式成立。第二式直接使用
$\partial_i m_j=\operatorname{Cov}_{K_0}(\partial_i H_X,\sigma_j)$。这是对任意固定外符号的比较。

## 整个角分数的条件 Fisher 信息

以下换用给定自旋的闭星概率 $c_i$，并引入一个导数修正。记
$$
 \begin{aligned}
   A_i^X&=\partial_i\log K_X(\sigma)
           =\partial_i H_X-K_X(\partial_i H_X),\\
   A_i^Y&=\partial_i\log K_Y(\tau)
           =\partial_i H_Y-K_Y(\partial_i H_Y),\\
   W_X&=\sum_i f_i v_i A_i^X,\qquad
   W_Y=\sum_i f_i v_i A_i^Y .
 \end{aligned}
$$
这里 $A_i^X$ 在本节改指条件角分数。两份分数给定振幅后独立且中心。定义
$$
     \Phi_i=R_i+v_i A_i^X
       =\frac{\partial_i(p\,K_X(\sigma)v_i)}{p\,K_X(\sigma)},\qquad
     K=R-\sum_i f_i\Phi_i\frac{\mathbf1_{C_i}}{c_i}.
$$
于是 (3) 再次成立。第一式由先给定自旋再给定振幅得到。第二式中，对任意 $F(\Pi_X)$，读出 $\mathbf1_{C_i}/c_i$ 后相当于强制本星全闭。给定 $\sigma$，其余第一色开边的分布不读 $\alpha_i$，故对 $\alpha_i$ 的积分为一个全导数，两端 $v_i=0$。

给定自旋，$K$ 的均值为 $-W_X$，闭星噪声在同一奇偶类内独立。因 $|\Phi_i|\le C_\beta q_i^*$，从而
$$
              \mathbb E K^2\le \mathbb E W_X^2
                         +C_\beta\sum_i f_i^2\mathbb E[(q_i^*)^2].
                                                                         \tag{7}
$$
交换颜色也成立。下面的恒等式把这两份条件 Fisher 信息同时计入。
$$
 \boxed{\begin{aligned}
   \mathbb E[R^2+W_X^2+W_Y^2]
     &=\sum_{i,j} f_i f_j\,
        \mathbb E\big[(\partial_i v_j)(\partial_j v_i)
                  -v_i v_j\partial_{ij}(H_X+H_Y)\big].
 \end{aligned}}                                                         \tag{8}
$$
直接在振幅密度 $p$ 下对 (1) 作两次分部积分，得到
$$
   \mathbb E R^2=\sum_{i,j} f_i f_j\,
       \mathbb E\big[(\partial_i v_j)(\partial_j v_i)
                        -v_i v_j\partial_{ij}\log p\big].
$$
第一次的边界项由 $v_i=0$ 消去。第二次中在 $\alpha_j$ 端点有 $v_i\partial_i v_j=0$，因为 $i=j$ 时第一因子为零，$i\ne j$ 时第二因子是恒零边界值的切向导数。再用
$$
  \partial_{ij}\log p=
    \mathbb E[\partial_{ij}(H_X+H_Y)\mid\alpha]
            +\mathbb E[A_i^X A_j^X+A_i^Y A_j^Y\mid\alpha]
$$
即得 (8)。

令 $\mathcal E(f)=\sum_{\{i,j\}}(f_i-f_j)^2$，只求和于接触块的邻边。由 (4)、(7)、(8) 及 $\mathbb E Z^2\le\beta\mathcal E(f)$，
$$
 \mathscr C(Z)\le C_\beta\left(
    \mathcal E(f)+\sum_i f_i^2\mathbb E[(q_i^*)^2]
     +\left|\sum_{i,j} f_i f_j\mathbb E[(\partial_i v_j)(\partial_j v_i)]\right|
                           \right).                                   \tag{9}
$$
这里二阶导数 $\partial_{ij}(H_X+H_Y)$ 只在同点和邻点出现且一致有界，用 $2|f_i v_i f_j v_j|\le f_i^2 v_i^2+f_j^2 v_j^2$ 即可。这个代价没有整层全闭概率的倒数。它仍含两色冻结正均值的局部乘积和有符号的远距导数积，后者尚未由速度梯度控制。
