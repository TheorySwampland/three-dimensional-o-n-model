# 条件信息的两态比较只付最后一个测量端的标号增量

**有限矩阵定理，研究推导待复核。** 在[两态的偏置检验](../cofinal/inertia.md)中，给定两份同形的矩阵态 $\rho,\sigma$，三槽记为 $X,Y,D$，$D$ 可为空。$J$ 为等概率选取 $\rho,\sigma$ 的经典标号。在这份带标号的态上写
$$
      \lambda_X=I(J:X\mid YD),\qquad \lambda_Y=I(J:Y\mid XD),\qquad
                   \lambda=\min(\lambda_X,\lambda_Y).
$$
令 $c_\rho=I_\rho(X:Y\mid D)$，$c_\sigma$ 同理，$t=\max(c_\rho,c_\sigma)$，相对序差为
$$
        \gamma=\sup_{E\ge0}
                \frac{|\operatorname{Tr}(\sigma-\rho)E|}
                     {\operatorname{Tr}(\sigma+\rho)E}\in[0,1],
$$
省去零分母。则有绝对常数 $C$ 使
$$
             \boxed{\quad |c_\sigma-c_\rho|
                        \le C(\sqrt{t\lambda}+t\gamma). \quad}     \tag{1}
$$
[两端合在一起的版本](../cofinal/inertia.md#正的增量)使用 $I(J:XY\mid D)$。式 (1) 可以只读在其中一端全部给出后，另一端额外带来的标号信息。后者可以逐次相加，不重复计算原有输出。

## 用条件熵的两份弯曲量

按对称性只证 $\lambda=\lambda_X$。可设 $t>0$，$0<\gamma<1/8$，$\lambda<t/16$，其余情形由 $|c_\sigma-c_\rho|\le t$ 或两态相同直接成立。置
$$
          m=(\rho+\sigma)/2,\quad
          v=(\sigma-\rho)/(2\gamma),\quad m_s=m+s v,\quad |s|\le1 .
$$
则 $-m\le v\le m$。以 $R_U(s)=D((m_s)_U\Vert m_U)$ 表相对熵。令
$$
          A(s)=R_{XYD}(s)-R_{YD}(s),\quad
          B(s)=R_{XD}(s)-R_D(s),
$$
均为非负量。以 $\bar A(s)=[A(s)+A(-s)]/2$ 及同样的 $\bar B(s)$ 表示偶部，则 $\bar A(\gamma)=\lambda$。各边缘的熵在共同支撑内展开，得到
$$
           c_{m_s}=c_m+s g+A(s)-B(s)
                                                                    \tag{2}
$$
对某个固定实数 $g$ 成立。用 $c_{m_s}\ge0$ 及 $c_{m_{\pm\gamma}}\le t$ 得
$$
       \bar B(s)\le c_m+\bar A(s),\qquad c_m\le t+\bar B(\gamma),
           \qquad s |g|\le c_m+2\bar A(s)\quad(0<s<1).             \tag{3}
$$
最后一式仅用减去的 $B$ 非负。

以 $\bar A,\bar B$ 各自作为[惯性指数积分 (4)](../cofinal/inertia.md#正的增量)中的 $F$。也就是分别将 $XYD$ 限制到 $YD$，将 $XD$ 限制到 $D$。对
$$
        s=\tfrac12\min(1,\gamma\sqrt{t/\lambda})\in[2\gamma,1/2]
$$
有
$$
      \bar A(s)\le \frac{s^2}{1-s^2}\frac{\lambda}{\gamma^2}
                   \le t/3,\qquad
      \bar B(\gamma)
          \le \frac{\gamma^2}{1-\gamma^2}\frac{\bar B(s)}{s^2}
          \le \frac{2\gamma^2}{s^2}\big(c_m+t/3\big).
$$
$\lambda=0$ 时取 $s=1/2$，同样成立。将末式代入 (3)，因 $2\gamma^2/s^2\le1/2$ 可吸收，得到
$$
              c_m\le C t,\qquad \bar B(\gamma)\le C(\gamma/s)^2t,
                         \qquad |g|\le C t/s .
$$
对 (2) 在 $s=\pm\gamma$ 相减，绝对值至多 $2\gamma|g|+2\lambda+2\bar B(\gamma)$，即得 (1)。这一论证不需要相对序差在任一固定区域之外有额外小量。

## 每层新输出的标号只计一次

取一份[相容的三槽试验](../cofinal/tower.md#四个小量)。记第 $n$ 级三个公开输出为 $X_n,Y_n,Z_n$，在旧输出 $X,Y,Z$ 之后各追加 $X',Y',Z'$。由两份实现的最高级联合矩阵和同一个公平标号得到所有较低级的带标号态。记 $\gamma_n$ 为第 $n$ 级联合态的相对序差。取
$$
 \begin{aligned}
    \lambda_n={}& I(J:X'Y'\mid X Y Z Z')\\
          &+\mathbf1_{\{n\ge2\}}\big[
                    I(J:Z'\mid X Y Z)+I(J:Z'\mid X Z)\big].
 \end{aligned}                                                       \tag{4}
$$
若第 $n$ 级的[四个小条件信息](../cofinal/tower.md#四个小量)在两份态中都至多 $4t_n$，记本级与上一级的条件信息之差为 $T_n$，则
$$
        \boxed{\quad
         |T_n(\sigma)-T_n(\rho)|
                    \le C\big[\sqrt{t_n\lambda_n}+ t_n\gamma_n\big].
         \quad}                                                      \tag{5}
$$
确实对 $I(X':YY'\mid XZZ')$ 取最后给出的 $X'$，对 $I(X:Y'\mid YZZ')$ 取最后给出的 $Y'$。两项对应的标号增量相加恰为 (4) 第一行。对 $I(X:Z'\mid YZ)$ 和 $I(X:Z'\mid Z)$ 均取最后给出的 $Z'$。首级这两项为零。各小表的相对序差不超过 $\gamma_n$，故相加即得 (5)。

写 $U_n=X_nY_n Z_n,\ V_n=X_n Z_n$，则 $n\ge2$ 时
$$
             \lambda_n=I(J:U_n)-I(J:U_{n-1})
                           +I(J:V_n)-I(J:V_{n-1})
                           -I(J:X'\mid XZ Z').
$$
因此任意 $1\le l\le N$ 有
$$
     \sum_{n=l+1}^N\lambda_n
        \le I(J:U_N)-I(J:U_l)+I(J:V_N)-I(J:V_l) .
                                                                    \tag{6}
$$
还可加首级，$\lambda_1=I(J:U_1)-I(J:Z_1)$，故 $\sum_{n\le N}\lambda_n\le2\log2$。这些界均与输出阶数、各次追加的大小无关。允许在任一层对所有旧输出和新输出分别作共同的局部选择，只须两份最后读数的偏迹仍分别为所用旧读数。

## 用于变动分辨率的磁条件信息

在[磁表 (2)](simplify.md#配准的表与角档)所给的两场中，使用该页[固定级配准 (3)](simplify.md#有限输出的版本)，采用其全部条件。以 $\rho,\sigma$ 依次代表 $P_i^*,Q_i$ 的三槽有限输出。取 $h=h_C$，$N_C=1+\log(1/h_C)$，
$$
                 t_{C,n}=B\,2^{-n}h_C^2 N_C .
$$
$B$ 为充分大常数，指标只遍历[实际保留的有限表](faithful.md#表和精度)。对每个 $C$ 计算 (4) 及 $\gamma_n$，带上 $i,C$ 下标。

若存在 $q>2,\ 0\le\alpha<1,\ 0\le\mu,\nu<1$ 使
$$
 \boxed{\quad
     \sum_{C,n}N_C^q 2^{-\alpha n}\lambda_{i,C,n}=O(b_i^2),
        \qquad
     \gamma_{i,C,n}\le C' b_i\, h_C^{-\nu}2^{\mu n},
      \quad}                                                        \tag{7}
$$
则 $m(Q_i)-m(P_i)=o(b_i)$。这是对校正过的有限矩阵输出的一份充分条件，不是已证的增长率。与[两个合并端的判据](../cofinal/growth.md#只需两份不等式)相比，第二个指数 $\mu$ 可独立接近一。首项也可取 $\alpha=0$，这时每张表的标号费用按 (6) 可用最后一级和第一级比较，不需要乘层数。

证明。每份固定 $C,n$ 的两矩阵有同一严格正极限，并相差 $o(b_i)$。所以 $\gamma_{i,C,n}=o(b_i)$。各自相对中点的相对熵也为 $o(b_i^2)$，由[共同支撑的预解式](../cofinal/binary.md#一个偶函数)在严格正矩阵邻域取二阶上界即可，故 $\lambda_{i,C,n}=o(b_i^2)$。对 (5) 的首项乘以 $|c_C|\le C''/h_C$ 并求和，以 (7) 作 Cauchy，另一侧平方的可和上盖为
$$
                         C'''\sum_{C,n}N_C^{1-q}2^{-(1-\alpha)n}.
$$
因每个角档只含固定数目的项，剩余任意尾可取小。第二项除以 $b_i$ 后则由
$C h_C^{1-\nu} N_C\,2^{-(1-\mu)n}$ 支配。固定项趋零，得结论。
