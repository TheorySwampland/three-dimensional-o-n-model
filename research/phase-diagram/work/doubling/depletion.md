# 开迹前缀的热响应与闭迹基准

研究推导，待复核。$N\ge3$，$\alpha=N/2$，$b=\alpha+1$。以下先取任意有限无场铁磁图，边强 $\beta J_{ij}$，点积二点为 $G_{uv}$。把每点自旋的平方半径改成 $r_i>0$ 时，写
$$
 Z(r)=\int\exp\left[\beta\sum_{\{i,j\}}J_{ij}\sqrt{r_i r_j}
                                      S_i\cdot S_j\right]\,dS,
 \qquad H_j(r)=\partial_{r_j}\log Z(r),\quad H(r)=\sum_j H_j(r).
$$
此处 $S_i$ 仍是单位球面均匀先验，$Z$ 用归一化概率。上述函数及其导数光滑到 $r_i=0$，因幂级数按点保留偶次。原图在 $r=\mathbf1$。写
$$
                    C_i(r)=\partial_{r_i} H(r).
$$
在平移不变周期上，所有 $C_i(\mathbf1)$ 相等，等于真实每点比热 $\beta^2|V|^{-1}\partial_\beta^2\log Z(\mathbf1)$。这是对 $Z(t\mathbf1)$ 求两次导数直接得到的。部分半径已经改变时仍按上式取偏导，此时不作均匀比热的替代。

## 一根实际开迹

按[擦圈前的时间密度](../inequality/erase.md#完整路与擦圈)取 $u\to v$ 的完整配对路 $\eta$，$G_{uv}>0$，允许 $u=v$。全部访问都计停留时间，$s_i$ 为在 $i$ 的总停留，$\ell=\sum_i s_i$，$D$ 是至少停留过一次的点集。沿路径按时间读位置 $\eta_t$ 和剩余平方半径
$$
                   \rho_i(t)=1-\int_0^t\mathbf1_{\eta_w=i}\,dw .
$$
期望记为 $\mathbb E_{uv}$。有精确的真实变温式
$$
    \boxed{\quad
       1+\beta\partial_\beta\log G_{uv}
         =\mathbb E_{uv}\left[|D|-\int_0^\ell C_{\eta_t}(\rho(t))\,dt\right]
         =\mathbb E_{uv}\int_0^\ell
                          [b-C_{\eta_t}(\rho(t))]\,dt .
         \quad}                                                     \tag{1}
$$
这里所有真键同时改变。沿路被积函数读的是**已走过的前缀**，没有预先削弱尚未抵达的格点。

证明置 $U(r)=Z(r)\prod_i r_i^{\alpha-1}/\Gamma(\alpha)$，并用 $G_{uv}(r)$ 表示改变边强后单位方向的点积二点。在 $r=\mathbf1$，
$$
 \begin{aligned}
    \partial_{r_j}\log[\sqrt{r_u r_v}\,G_{uv}(r)]
        &=\mathbb E_{uv}\partial_{r_j}\log U(\mathbf1-s)
                                    -\partial_{r_j}\log U(\mathbf1)\\
        &=\Pr_{uv}(j\in D)+
                   \mathbb E_{uv}H_j(\mathbf1-s)-H_j(\mathbf1).
 \end{aligned}                                                       \tag{2}
$$
第一行用[时间密度的主子式变换 (3)](../inequality/erase.md#主子式的变换)，即左侧对数内的量乘 $U(r)/\alpha$ 是与 $r$ 无关的游走时间测度和 $U(r-s)$ 的卷积。因 $\alpha>1$ 没有截断边界项，导数在边界可积。也可逐步列先作单纯形积分再微分，非负级数给出相同卷积。第二行用该页的命中后 $\mathrm{Beta}(1,\alpha)$ 单点时间分布，
$$
   (\alpha-1)\mathbb E[(1-s_j)^{-1}-1\mid j\in D]=1,\qquad
   \mathbb E[s_j\mid j\in D]=1/b .
$$
同时增大各 $r_j$ 对应 $\beta$ 的对数导数再加端点伸缩的一。对 (2) 求和，将 $H(\mathbf1-s)-H(\mathbf1)$ 沿实际路径分部即得 (1)。

特别地，闭迹 $u\to u$ 在每个位置有
$$
  \mathbb E_{uu}\int_0^\ell
       \partial_{r_j} H_{\eta_t}(\rho(t))\,dt
       = \frac{N\langle(S_u\cdot S_j)^2\rangle-1}{N-1}
                                    -\mathbf1_{u=j}.                \tag{3}
$$
确实 (2) 左侧等于 $\mathbf1_{u=j}$。闭迹命中 $j$ 的概率正是第一项，在[定向钉住一处后的命中公式 (5)](share.md#以开迹的不同访问点为权)取两腿同在 $u$ 即得。也可先固定 $S_j$ 沿 $X$，命中读数是 $\mathbb E[X_u^2-Y_u^2\mid S_j=e_X]$。

## 两种按时间取根的律

回到三维最近邻偶周期立方盒，体积 $V$。令
$$
    \chi=\sum_v G_{0v},\qquad
    \chi_2=\sum_v\frac{N\langle(S_0\cdot S_v)^2\rangle-1}{N-1}.
$$
取两种未取根路律。第一种用 $G_{uv}/(V\chi)$ 选有序端点对，再用上节的开迹。第二种选均匀 $u$，取 $u\to u$ 闭迹。分别用下标 $1,2$。置
$$
  n_a=\mathbb E_a |D|,\qquad
  \widehat{\mathbb E}_a F=\frac{b}{n_a}
         \mathbb E_a\int_0^\ell F(\eta_t,\rho(t))\,dt,\qquad
  c_a=\widehat{\mathbb E}_a C_{\eta_t}(\rho(t)).
$$
后一行是在归一以前先沿全部时间积分。由 (1) 和 (3) 得
$$
  \boxed{\begin{aligned}
     n_2&=\chi_2,\qquad c_2=b(1-1/\chi_2),\\
     1+\beta\partial_\beta\log\chi
         &=n_1(1-c_1/b)
          =\frac{n_1}{\chi_2}\left[1-\frac{\chi_2}b(c_1-c_2)\right].
  \end{aligned}}                                                      \tag{4}
$$
故只须 $c_1-c_2\le b/\chi_2$ 就得到 $\beta\chi$ 不减。这是两种平均的比较，没有要求逐路径的上界。

为看出精度，令 $\bar S=V^{-1}\sum_i S_i$。由同一个命中公式
$$
        n_1/V
           =\frac{N\langle(S_0\cdot\bar S)^2\rangle
                                      -\langle|\bar S|^2\rangle}
                        {(N-1)\langle|\bar S|^2\rangle}.
$$
在固定有序逆温 $\beta$，以 $\nu$ 记沿第一轴选向的平移不变纯态，$A=\nu(X_0^2-Y_0^2)>0$。由[整盒磁化和经验态](../../../ising-to-o-n/work/phase-diagram/loop.md#局部与整盒的磁化方向)，有
$$
                    n_1/V\longrightarrow A,\qquad
                     \chi_2/V\longrightarrow A^2 .                \tag{5}
$$
事实上极限方向 $e$ 在单位球面均匀，给定方向后的单点二阶矩阵是 $(1-A)I/N+Aee^{\mathsf T}$，而 $\bar S$ 趋于 $m_*(\beta)e$。计算 $\chi_2/V$ 时可将两端都作空间平均再用同一矩阵。于是对 $c_1-c_2$ 的上述要求是体积倒数尺度。

## 根处的半径及附近的时间

两种取根律在任一给定根 $i$ 下，$\rho_i$ 的密度都是
$$
                           b z^{\alpha}\,dz,\qquad 0<z<1 .         \tag{6}
$$
实际上允许任何端点律，只要根在 $i$ 的概率非零。将所有在 $i$ 的时间段顺次接起来，$\rho_i$ 从一降到 $1-s_i$。故在 $z$ 处的未归一密度是 $\Pr(s_i>1-z)=z^\alpha\Pr(i\in D)$，给出 (6)。因此 (4) 中相减时，可以从 $C_i(\rho)$ 中先减去任意只读当前点半径的可积函数。

还有固定窗中其余点的混合矩。取 $q\le N-2$ 个任意格点 $j_1,\ldots,j_q$，允许重复或等于根 $i$。在同一固定有序逆温下，
$$
 \boxed{\quad
   \widehat{\mathbb E}_1\left[\prod_{a=1}^q(1-\rho_{j_a})\mid i\right]
   -\widehat{\mathbb E}_2\left[\prod_{a=1}^q(1-\rho_{j_a})\mid i\right]
             \ \longrightarrow\ 0 .
       \quad}                                                        \tag{7}
$$
这里 $i$ 表示根就在 $i$，所有相对位置固定。事实上对已耗的这些时刻再指定任何先后次序也成立。

为证之，取 $q+2$ 根两两正交的坐标轴，依次记作 $X^0,\ldots,X^{q+1}$。置 $j_{q+1}=i$，写
$$
        L=\prod_{a=1}^{q+1} X^{a-1}_{j_a}X^a_{j_a}.
$$
对指定的次序，时间插入有
$$
   G_{uv}\mathbb E_{uv}
       \int_{0<t_1<\dots<t_{q+1}<\ell}
                \prod_{a=1}^{q+1}\mathbf1_{\eta_{t_a}=j_a}\,
                       dt_1\cdots dt_{q+1}
       = 2^{q+2}\alpha
                 \langle X^0_u L X^{q+1}_v\rangle .                 \tag{8}
$$
确实，在[同一 Laplace 变换](../inequality/erase.md#主子式的变换)中设 $R=(\operatorname{diag} z-\beta J/2)^{-1}$，$F=\det(R)^\alpha$。左侧先按一般平方半径乘 $U(r)\sqrt{r_u r_v}/\alpha$，变换后是在每个插入时间处切开，得到
$F R_{u j_1} R_{j_1 j_2}\cdots R_{i v}$。右侧的各自旋分量用真实长度 $\sqrt{r}$，乘 $U(r)$ 后作高斯积分。各轴恰有两根腿，各给相应的 $R$ 元除以二。匹配因子得 (8)，也涵盖相邻两次在同一点的情形。

按第一种端点律平均 (8) 并除以根在 $i$ 的总时间后，除公共因子 $2^q$ 外只需比较
$$
     \frac{\langle\bar X^0 L\bar X^{q+1}\rangle}
                 {\langle\bar X^0 X^0_i X^{q+1}_i\bar X^{q+1}\rangle},
       \qquad
     \frac{\langle V^{-1}\sum_u X^0_u X^{q+1}_u L\rangle}
                 {\langle V^{-1}\sum_u X^0_u X^{q+1}_u
                                     X_i^0 X_i^{q+1}\rangle}.
$$
第二个比值对应闭迹。分母都用 $q=0$ 的 (8)，选同样的两端轴。第一个比值的分子和分母中，两处整盒均值的乘积在极限给 $m_*^2 e_0 e_{q+1}$，第二个比值中单点乘积的空间平均给 $A e_0 e_{q+1}$。其余因子是固定窗读数，故两个极限比值相同。分母的极限均严格正，因为 $\langle X_i^0 X_i^{q+1}\rangle$ 在方向 $e$ 的纯态下为 $A e_0e_{q+1}$。最后对前 $q$ 个时刻的全部次序求和，得 (7)。

(7) 未给体积倒数精度，也未比较依赖全图的 $C_i$。它和 (6) 只消去了两份取根平均中部分局部读数的差，尚不能判定 (4) 的符号。
