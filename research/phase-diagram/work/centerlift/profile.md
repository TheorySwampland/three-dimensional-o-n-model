# 块内允许保留一条依赖模长的方向

**研究推导，待复核。** [高频单层观测](noise.md)中，若对任意小熵倾斜都控制附加互信息，本身就能给出接近五分之一次的齐次磁化上界。这里先量化这一点，再给一个不同的充分条件。每个空间块内可由模长记录选一个实向量，只需限制两张平面各自的预测在该向量之外的平方和。允许两张平面的向量不同。

## 原来的互信息条件在齐次场上

仍取三维最近邻、$N\ge5$、$m_*(\beta)=0$，在[块高频的记号](noise.md#记录和块)中令 $X=\Re A$，$r_i=|A_i|^2$，整个第一层记录 $R$ 包含 $r$。另以 $\nu_h$ 表在普通律 $\mu$ 上沿 $X$ 加齐次场 $0<h<1$ 所得的律，不改给定自旋的辅助变量分布。记固定 $h$ 的体磁化为 $M(h)$。以下也可逐 $h$ 选周期体积子列，用其磁化的任一聚点作为 $M(h)$。

令 $d=h M(h)$，$t=d^\gamma,\ 0<\gamma<2/3$，$\ell=\lfloor c_0/\sqrt t\rfloor$。若 $Y_{4t}$ 是第一层两坐标的块高频输出，有
$$
   \boxed{\quad
     \liminf V^{-1} I_{\nu_h}(R;Y_{4t})
                \ge c t M(h)^2-C(t^{3/2}+d).
      \quad}                                                        \tag{1}
$$
因此若[原条件 (1)](noise.md#记录和块)成立，就有
$$
        M(h)\le C h^{\gamma\beta_0/(2-\gamma\beta_0)} .
$$
例如 $\gamma=0.665,\ \beta_0=0.495$ 时右边的幂大于 $0.196$。

证明中每点熵的上极限至多为 $d$，因零场加正场的增压非负。由[二次谐波增压](../centerlift/six.md#体增压)所用的二次读数界和熵变分，
$\limsup|\nu_h r_i-2/N|\le C d^a$，这里用平移不变性，$a=0.193$。令 $W=\Im A$。三次谐波 $\nu_h\Re(X_i+\mathrm iW_i)^3\ge0$，因为按实配对展开，三枚同向的复零向量插入腿中，彼此相连者给零，每枚连场腿才有贡献且为正。给定 $X_i$ 后其它坐标有共同旋转对称性，故
$$
     \nu_h X_i^3\ge3\nu_h(X_i W_i^2)
                   =\frac3{N-1}\nu_h(X_i-X_i^3),\qquad
     \nu_h(X_i r_i)\ge\frac4{N+2}\nu_h X_i.
$$
由于 $4/(N+2)>2/N$，固定足够小的 $h$ 时 $\liminf\operatorname{Cov}_{\nu_h}(X_i,r_i)\ge c M(h)$。

在边长 $\ell$ 到 $2\ell$ 的块 $Q$ 上，$\overline X_Q$ 的方差上极限至多 $C/\ell$。这是[非零频与零频的求和](../center/sensitive.md#低频)，对 $X$ 用[有实场的单层高斯界](../center/probe.md#球面单点幂)，零频用 $M(h)/h$ 后先送体积至无穷。因 $|r_i|\le1$，对 $HX=X-PX$ 和每个块内的 $r_i$ 用 Cauchy 得
$$
    \liminf V^{-1}\mathbb E_{\nu_h}
             \|\mathbb E_{\nu_h}[HX\mid R]\|^2
                  \ge c' M(h)^2-C'\ell^{-1} .
$$
对于 $\nu_h$ 的每个条件输出，关于标准高斯的相对熵至少为均值平方的一半。应用于给定 $R$ 的 $Y_{4t}$，再减去[无附加记录的熵 (3)](noise.md#无附加记录的估计和同一记录的两份样本)，就给出 (1)。

## 用真实的预测矩阵选方向

回到[高频单层观测](noise.md)的 $R,\nu,d,t,\ell$ 与原格复表 $A,B$。$X$ 在本节指任选一整张复表 $A$ 或 $B$。这次高斯观察不扣块均值，取
$$
       Y^X_u=\sqrt u\,X+Z,\qquad
       m^X(u)=\mathbb E_\nu[X\mid R,Y^X_u].
$$
给定 $R$，对每块 $Q$ 作实对称非负矩阵
$$
       C_Q^X=\Re\,\mathbb E_\nu[
                        m_Q^X(2t)\,m_Q^X(2t)^*\mid R] .
$$
下标 $Q$ 表示限制，不表示均值，星号为共轭转置。

令 $0<\beta_0\le1/2$。下列条件足以在[三十六阶矩版本](six.md#单层观测的余量)得到同样的结论。对所有待估的 $\nu$ 和每种分割，允许给每块选两个 $R$ 可测实向量 $v_Q^A,v_Q^B$，满足
$$
 \begin{gathered}
     \frac1{|Q|}\sum_{i\in Q}(v_{Qi}^X)^2=1,\qquad
     |v_{Qi}^X|\le C,\qquad
     \left|\frac1{|Q|}\sum_{i\in Q} v_{Qi}^A v_{Qi}^B\right|\ge c>0 ,\\
     \limsup V^{-1}\mathbb E_\nu\sum_Q
          \left(\operatorname{Tr} C_Q^X
                    - \frac1{|Q|}(v_Q^X)^{\mathsf T}C_Q^X v_Q^X\right)
                            \le C t^{\beta_0},\qquad X=A,B .
 \end{gathered}                                                      \tag{2}
$$
各常数统一，向量可依赖 $\nu$。例如取各自的最大特征向量并作上述归一，在满足第一行时，第二行只须用去掉一个最大特征值后的迹。还可例外一些 $R$ 可测块，只要求它们的点数期望除以体积的上极限为 $O(d^{c_1})$，某个 $c_1>1/3$，在第二行也不用计入。

## 恢复原格二次读数

对每张表分别定义 $R$ 可测投影和余项
$$
      (P_X f)_i=v_{Qi}^X\frac1{|Q|}\sum_{j\in Q}v_{Qj}^X f_j,
              \qquad H_X=I-P_X .
$$
例外块上可取常向量，以下平方和只计正常块。对 $1\le p\le\infty$，$P_X,H_X$ 在 $\ell^p$ 上的范数都由固定常数控制。由高斯降精度和给定 $R$ 后的 Jensen，对 $u\le2t$，
$$
     \mathbb E_\nu[\|(H_X m^X(u))_Q\|^2\mid R]
         \le \operatorname{Tr} C_Q^X
                    -|Q|^{-1}(v_Q^X)^{\mathsf T} C_Q^X v_Q^X .
$$
这是所需的全部单层高频输入。对另一层 $D$，令 $D^*$ 为 $D$ 或 $P_D D$，均允许再取共轭。则[单次信息微分 (7)](noise.md#只观察一个高频表)的结论仍成立，具体为
$$
    \limsup V^{-1}\mathbb E_\nu
         \sum_{(i,j)}
           |\mathbb E_\nu[(H_X X)_i D_j^*\mid R]|^2
       \le C\left(d/t+d^{1/36} t^{17\beta_0/18}\right),             \tag{3}
$$
这里点对只在同一正常块内取，有界重数，也允许给第一因子取共轭。

核对微分的区别。$I_\nu(D;X\mid R)\le D_{\rm KL}(\nu\Vert\mu)$，故可在 $[t,2t]$ 中选 $u$，使多给整份 $D$ 后 $X$ 的预测与 $m^X(u)$ 的差在平方范数期望下至多为 $2D_{\rm KL}(\nu\Vert\mu)/t$。在此差上作用 $H_X$ 仍有同阶上界，$\|D^*\|_\infty\le C$。余项用 $H_Xm^X$ 的平方界与有界性、另一份预测的[三十六阶矩](six.md#单层观测的余量)，Hölder 指数取 $18/17,18$。后者只用另一层没有被观察，不需要被观察层预先扣掉任何东西。$P_D$ 的 $\ell^{36}$ 范数有界。这就得到 (3)。

对同块内 $i,j$，有
$$
   A_i\overline B_j=(H_A A)_i\overline B_j
        +(P_A A)_i\overline{(H_B B)_j}
         +(P_A A)_i\overline{(P_B B)_j} .
$$
给定 $R$ 的均值中，前两项由 (3) 控制，最后一项为 $v_{Qi}^A v_{Qj}^B z_Q$，其中 $z_Q$ 是两个有权块均值的条件乘积矩。先取 $j=i$，在块内作普通平均，由 (2) 第一行知
$$
    c |z_Q|\le
       \left|\frac1{|Q|}\sum_{i\in Q}
                           \mathbb E_\nu[A_i\overline B_i\mid R]\right|
                  +\text{前两项条件均值的平均绝对值}.
$$
第一项仍用[确定低秩投影](noise.md#恢复同点和近邻)的 $C d^{3a\gamma}$ 平方上界。由 Jensen 与 (3)，$\sum_Q |Q||z_Q|^2$ 的每点均值上极限至多是两种上界的常数倍之和。因 $v^A,v^B$ 逐点有界，代回 $i=j$ 和同块近邻 $i,j$ 即可。例外块直接用原读数的有界性支付 $O(d^{c_1})$。对有限个分割合起来得到所称结论。

特别地，若 $\beta_0>33/68$ 且选 $\gamma$ 略小于 $2/3$，(2) 足够用于 $N=6,7$ 的普通自由盒固定中心。这里没有证明 (2)，也没有将原互信息条件与 (2) 视为等价。
