# Q1　整层整数荷与净通量的变温代价

取[零场圆柱](mode.md)，$A=L^2$，相邻层对称转移为 $T$，$X,Y$ 为两个正交分量，$z=X+\mathrm iY$。$\rho_q$ 是 $T$ 在平面全局转动荷 $q$ 上的最大特征值，即对层函数要求 $f(R_\phi s)=e^{\mathrm iq\phi}f(s)$。记
$$
     d_q=\log(\rho_0/\rho_q),\qquad
      Z(s)=A^{-1}\sum_x z_x .
$$
取荷 $q\ge1$。也考虑只读 $Z$ 的压缩算子。以相邻两层的联合律定义
$$
      e^{-\widehat d_q}=
        \sup_f\frac{\mathbb E[\overline{f(Z_0)}f(Z_1)]}
                         {\mathbb E|f(Z_0)|^2},
       \qquad f(e^{\mathrm i\phi}w)=e^{\mathrm iq\phi}f(w).
$$
函数允许复值，分母有限且非零，分子由半正定性为非负实数。显然 $\widehat d_q\ge d_q$。

## 一　统一结论

若 $m=m_*(\beta)>0$，则对 $1\le q\le A$
$$
       c_\beta q^2/A\le d_q\le\widehat d_q\le C_{\beta,N}q^2/A .                    \tag{1}
$$
对 $q\to\infty,\ q/A\to0$ 还有
$$
       \frac1{2\beta}\le\liminf\frac{A d_q}{q^2}
          \le\limsup\frac{A d_q}{q^2}\le\frac1{2\beta m^2}.          \tag{2}
$$
若零场体点积磁化率 $\chi<\infty$，则 $1\le q\le A$ 一致有
$$
           c_\beta q\le d_q\le\widehat d_q\le C_{\beta,N}q .          \tag{3}
$$
若 $\beta_1<\beta_2$ 且 $m_*(\beta_1)>0,\ \chi(\beta_2)<\infty$，则所有这些荷都必须满足
$$
   \boxed{\quad
     \int_{\beta_1}^{\beta_2}\frac{K_0-K_q}{d_q}
                          \frac{d\beta}{\beta}
                 =\log(A/q)+O_{\beta_1,\beta_2,N}(1) .\quad}           \tag{4}
$$
$K_q$ 为每个纵向截面都要求平面定向副本净流量为 $q$ 时，全部格边副本数平均每层的纵长极限。式 (4) 包含任意增长但次面积的整数荷。在[整层均值的判据](planecharge.md)中另处理无磁化但 $\chi=\infty$ 的情形。

## 二　顶部、凸性与下界

在层上保留 $XY$ 外的坐标，每点平面角作 Fourier 变换。总荷相同的任意两列整数指标，对应转移核元几乎处处严格正。事实上两层图连通，任意平衡的整数差都能用有向边流实现。边指数的相位 Fourier 级数在两端半径正时每个系数严格正，其余坐标只给正因子。半径为零的集合是零测集。因此各荷扇区顶部简单，顶部函数在这一表示中所有系数严格正。证明同[全层奇扇区](mode.md#二读整层时的奇扇区)，可数指标下也可直接取绝对值比较 Rayleigh 商。零荷顶部为全算子主特征函数 $\psi$。乘以 $z_x^q$ 使它与荷 $q$ 顶部有正重叠，故
$$
        d_q=-\lim_{n\to\infty} n^{-1}
             \log\mathbb E[z_{(0,0)}^q\bar z_{(0,n)}^q].
$$
特别 $d_1$ 等于[全层奇质量](mode.md)式 (3)。由[单侧荷源](charge.md)式 (2) 对两端各取单点，相关除以 $q!$ 关于 $q$ 对数凹。先在有限周期柱使用，再送纵长至无穷取得上述相关，最后取衰减率，$d_q$ 关于整数荷凸，因而 $d_q\ge qd_1$。若 $\chi<\infty$，由[切面收缩的应用](mode.md)得 $d_1\ge c_\beta$。

在周期柱的一个接缝插入角转动，对角度取 Fourier 系数，所得为 $\operatorname{Tr}(T_q^M)$，其中 $M$ 为纵长。平面边指数按两个方向的 $\beta z_i\bar z_j/2$ 及其共轭展开，其余坐标按实分量展开。逐点守恒使接缝净流量等于每个截面净流量。对数求导再令 $M\to\infty$，如[奇偶条件](mode.md)第三节得到
$\beta d'_q=K_0-K_q$。注意这里零荷条件与奇偶条件的偶扇区不同，主特征值相同。

沿纵向逐层作虚角平移，同上引第三节，代入荷 $q$ 得
$$
           d_q\ge\sup_{a\ge0}\{q a-\beta A(\cosh a-1)\}.
$$
这给 (1) 左界及 (2) 下极限。

## 三　直接纵边的试探

取不同横点 $x_1,\ldots,x_q$，试探函数为 $\prod z_{x_i}$，在平稳层律下平方范数至多一。计算两层相关时先拆下这 $q$ 条直接纵边。分母至多损失 $e^{\beta q}$。在分子里仅留下每条拆下边的一个相应定向线性项，得到 $(\beta/2)^q$ 乘两层上 $2q$ 个平面半径平方的乘积。其余项均非负是由角积分的正系数展开给出的。删边后的单点条件密度有统一正下界，逐点条件化使乘积期望至少为 $c_\beta^{2q}$。于是 $d_q\le C_{\beta,N} q$。

若 $\chi<\infty$，柱上切面收缩给 $\mathbb E|Z|^2\le C_\beta/A$。试探改为 $Z^q$，由[单侧荷源式 (2)](charge.md)，范数平方至多为 $q!(C_\beta/A)^q$。相关分子展开时取两层横点集合相同且互异的项，仍由直接纵边得下界
$$
            A^{-2q}(q!)^2\binom Aq c_{\beta,N}^q .
$$
由 $q!\binom Aq/A^q\ge e^{-q}$（对 $\log(1-x)$ 积分比较），得 (3) 的压缩上界。

## 四　有序时平面平均的两组整数幂

由[层均值](layer.md#一层均值给上界)的局部窗逼近，整层向量均值依分布趋于半径 $m$ 的均匀球面随机向量。因此任取 $0<r_*<r_0<m$，可取实非负 Lipschitz 函数 $g=g(|Z|)$，只支撑在 $|Z|\ge r_0$，满足 $\mathbb E g^2=1$，上界及 Lipschitz 常数一致有界（固定一个在 $(r_0,m)$ 上为正的函数再归一化）。下文只考虑充分大 $L$。记 $b=\beta A$，拆开
$$
     T(s,t)=R(s,t)\exp\{b\,\Re(Z_s\bar Z_t)\}.
$$
核 $R$ 半正定。确实从层间内积减掉平面内两根常向量方向的正交投影后仍是内积，逐项取指数是半正定核，层内因子在两边相同。

以 $d\sigma$ 表示层参考概率，取 $\|\psi\|_2=1$。记
$$
 w_{kl}=\frac{(b/2)^{k+l}}{\rho_0 k!l!}
 \iint (\psi g)(s)R(s,t)(\psi g)(t)
             Z_s^k\bar Z_s^l\bar Z_t^k Z_t^l\,d\sigma(s)d\sigma(t).
$$
这些数非负且 $w_{kl}=w_{lk}$。由层差红外界 $\mathbb E |Z_0-Z_1|^2\le2/b$，
$$
         \sum w_{kl}=\mathbb E g_0g_1=1-O_g(1/A).
$$
对 $0<\eta<1$，还有
$$
 \sum w_{kl}(1-\eta)^{k+l}
   =\mathbb E[g_0g_1 e^{-b\eta\Re(Z_0\bar Z_1)}]
   \le\|g\|_\infty^2 e^{-b\eta r_0^2}/(1-\eta).
$$
这里使用[周期高斯支配](../continuity/endpoint.md)给出的
$\mathbb E e^{v\cdot(Z_0-Z_1)}\le e^{|v|^2/(2b)}$，把复平面视为实二维。层差线性泛函的逆 Laplace 二次型至多 $|v|^2/A$，因为可直接沿 $A$ 根纵边各送 $v/A$，再送偶纵长至无穷。对协方差为 $b\eta I_2$ 的高斯 $v$ 积分即得上述因子。选 $\eta$ 充分小使 $-\log(1-\eta)r_*^2<\eta r_0^2$，得到
$$
           \sum_{k+l<br_*^2} w_{kl}\le C e^{-c A}.                  \tag{5}
$$

## 五　移项

先取 $q=2u$。用 $g(|Z|)e^{\mathrm iq\arg Z}$ 试探压缩算子。核展开的每项仍非负，因为两端试探因子互为共轭。对 $l\ge u$，取指标 $k+u,l-u$ 的项，正好消去试探相位。故
$$
 e^{-\widehat d_q}\ge
    \sum_{k,l} w_{kl}\prod_{j=1}^u
                      \frac{(l-j+1)_+}{k+j}.
$$
固定 $D=k+l$，乘积作为 $l\in[0,D]$ 的函数凸。每个因子非负、不减且凸，乘积保留三者。用 $w_{kl}=w_{lk}$ 配对，乘积可从下方换成 $l=k=D/2$ 的值。若 $q\le br_*^2/2$，在 $D\ge br_*^2$ 上这一值的负对数至多
$$
      \sum_{j=1}^u\frac{2j-1}{D/2-j+1}
         \le\frac{q^2}{2br_*^2}\frac1{1-q/(br_*^2)} .
$$
因此由 (5)
$$
    d_q\le\widehat d_q\le
        O_g(A^{-1})+\frac{q^2}{2\beta A r_*^2}
                    \frac1{1-q/(\beta A r_*^2)} .                    \tag{6}
$$
对全层奇数荷用 $d_q\le d_{q+1}$。若 $q+1>br_*^2/2$ 则第三节的线性上界已够给出 (1) 中 $d_q$ 的上界。对趋于无穷的次面积荷，在 (6) 中先送 $L\to\infty$ 再送 $r_*\uparrow m$，得 (2)。由全层界、(3) 及第二节导数恒等式得 (4)。

因此，若能在任一列 $q=o(A)$ 上证明 (4) 左侧一致有上界，便排除可和区的重入。尚不能由荷凸性判定两种通量约束下总副本数之差的符号。

## 六　补齐压缩算子的奇数荷及大荷

在 $q^2/A$ 很小时，直接用 $g e^{\mathrm iq\arg Z}$ 的 Lipschitz 常数 $C_g q$ 和层差二阶矩，得 $1-e^{-\widehat d_q}\le C_g q^2/A$，故当 $q^2/A\le c_g$ 时已有 (1)。

对 $q=2u+1$，改用 $g e^{\mathrm iq\arg Z}/|Z|$，范数平方至多 $r_0^{-2}$。展开式改取 $k+u+1,l-u$ 项。多出的两端半径恰好消去，乘积只须再乘 $(b/2)/(k+u+1)$。由于 $\sum 2^{k+l} w_{kl}\le\|g\|_\infty^2 e^b$，可限在 $br_*^2\le D\le C_\beta A$，损失至多指数小。这里额外因子有正的常数下界，其余照前配对。因此在 $c_g<q^2/A$ 且 $q\le br_*^2/2$ 时得 $\widehat d_q\le C_g+C_g q^2/A$。偶数荷已由 (6) 覆盖。

最后 $q>br_*^2/2,\ q\le A$ 时，第三节对 $Z^q$ 的相关分子下界不要求 $\chi<\infty$。用 $q!\ge(q/e)^q$ 和范数平方至多一，得 $\widehat d_q\le C_{\beta,N,g}q$，也足以给出 (1)。

注意 $m$ 的依赖。对任意 $q=o(A)$ 可取 $r_*=m/3,\ r_0=m/2$，让 $g$ 为 $|Z|/m$ 的固定 Lipschitz 截断，支撑于 $[1/2,2]$，在 $[3/4,1]$ 为一，再作归一化。由球面极限，归一化常数最终只需依赖 $N$，层差损失为 $O_N(1/(b m^2))$。上尾可改用 $\sum 2^{k+l}w_{kl}\le C_N e^{4b m^2}$，限在 $D\le 10 b m^2$，奇数荷的额外因子下界于是为 $c/m^2$，与试探范数上界相消。直接 Lipschitz 估计适用到 $q^2\le c_N b m^2$。故
$$
       \limsup_{L\to\infty} A\widehat d_q/q^2
                  \le C_N/(\beta m^2) .                              \tag{7}
$$
这里先固定有序温度，允许达到所需估计的横宽依赖该温度。
