# 稀疏真号整表在真半空间前的阶乘余量

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。用[正下密度纪录](../winding/prefix.md) $R\in\mathcal R$，或在有[非零磁场全格距极限](../normalization.md)时取全部充分大 $R$。以下用盒单位 $a=a_R=(X_R/R^3)^{1/2}$，两种情形都有某个 $p<3/2,\ \omega>0$ 使
$$
    G(x)\le C a^2 (R/(1+|x|))^p\quad (|x|\le C_1 R),\qquad
    \log E\exp(t X_D/a)\le C t^{2-\omega}\quad(t\ge1).              \tag{1}
$$
$X_D$ 是边长 $R$ 立方体上第一色 $X_x$ 的平均。第二种情形用二点正规变化和[体窗增压](../arm/spread.md)。这些界也适用于固定倍数的方窗。常数可依赖下文固定的几何常数。

## 结论

记 $V$ 为含零面的真过去，$\vartheta$ 为该坐标面的反射。未来侧距中面至少 $cR$，在半径 $C R$ 内取任意一批格点 $x_i$，两两距离至少 $c l$，其中
$$
                       l=X_R^{1/3},\qquad (R/l)^3=a^{-2}.
$$
每点任选一根有向轴 $v_i$，读取 $\eta_i=\operatorname{sgn}(s_{x_i}\cdot v_i)$。给定 $V$ 后记整表对独立公平号 $\nu$ 的密度为
$$
   F(V,y)=\sum_S A_S(V)y_S,\qquad
   A_S(V)=E[\prod_{i\in S}\eta_i\mid V],\qquad y_S=\prod_{i\in S}y_i .
$$
允许轴分别转过 $\theta_i$，用 $\widehat A_S(\mathbf k)$ 表关于这些转角的 Fourier 系数，$\mathbf k\in\mathbb Z^S$。存在 $\kappa>0$，任意 $b\ge0$ 有
$$
 \boxed{\qquad
   \sum_{|S|=n}\left(\sum_{\mathbf k}
          e^{b|\mathbf k|_1}\|\widehat A_S(\mathbf k)\|_{L^2(V)}
                         \right)^2
             \le \frac{C_b^n}{(n!)^\kappa} .\qquad}                \tag{2}
$$
特别对每个 $q\ge2,\ s>0$ 有
$$
 \boxed{\qquad
       E_V\|F(V,\cdot)\|_{L^q(\nu)}^2\le C_q,\qquad
       E_V\int F(V,y)^{-s}d\nu(y)\le C_s .
       \qquad}                                                     \tag{3}
$$
这里没有在各点另加噪声。(2) 对任意有界奇读数 $|f_i|\le1$ 也成立。(3) 的负矩只用于真实的二值报告，后文只须用到真号。允许对 $V$ 作任意独立后处理。

## 去对角的 Ward 行

令 $U$ 为上述点及其镜像之并。在任意有限自由图上，任意 $d_x\in[0,1]$ 乘到点振幅上，所有边、读数和场都用乘过振幅的自旋。加非负纵场
$$
                    H=T a\,\mathbf 1_U,\qquad T\ge1 .
$$
记 $m_d$ 为纵磁化，$K_d$ 为单色横向核，均在 $H$ 下。对任意 $i\in U$，有某个 $\xi>0$ 使
$$
 \boxed{\qquad
      m_d(i)\le C T a,\quad
      \sum_{j\in U\setminus\{i\}} K_d(i,j)\le C T^{-\xi},\quad
      \sum_{j\in U\setminus\{i\}} a^2(K_d(i,j)/a^2)^2\le C T^{-\xi}.
       \qquad}                                                     \tag{4}
$$
可在任意自由有限子图或进一步减边后使用。

由打包和 (1)，对 $1\le r\le C_2 R$，
$$
      \sum_{0<|j-i|\le r,\ j\in U}
                a^2\big(G(j-i)/a^2\big)^u
           \le C(r/R)^{3-pu}\qquad(1\le u<3/p).
$$
确实每个宽 $s\gtrsim l$ 的二幂壳有至多 $C(s/l)^3$ 点，更小的壳为空。加上自配时 $G(0)=1$。故 $G$ 在 $U$ 上行和有界，Ward 与 $K_d\le G/2$ 给磁化上界。

写 $H^-=H\mathbf1_{U\setminus\{i\}}$。由[正场横核单调、Ward 和磁化次可加](../../lee/response.md#正场与分离源)，
$$
        T a\sum_{j\in U\setminus\{i\}}K_d(i,j)
                  \le m_{d,H^-}(i)\le m_{1,H^-}^{\infty}(i).
$$
末项可在无限格自由态估计，由 Ginibre 增边即得。以下省略 $1,\infty$。因对角已删，半径 $r$ 内的近场独自造成的磁化至多 $C T a(r/R)^{3-p}$。由[单侧磁场的镜向移动 (6)](../arm/spread.md#单侧磁场的镜向移动)，对 $C_3\le r\le R$，
$$
          m_{H^-}(i)\le C T a(r/R)^{3-p}
                      + C(R/r)^3 m_{H^-}(Q_R(i)).
$$
这里 $Q_R(i)$ 记半径 $R$ 的立方体，最后读方窗均值。

$H^-$ 倾斜的相对熵至多 $H^-\cdot m_{H^-}\le C T^2$，由已证的单点上界及 $|U|\le C a^{-2}$。故 (1) 的体窗增压给
$$
          m_{H^-}(Q_R(i))/a\le
               C(t^{2-\omega}+T^2)/t\le C T^{1-\epsilon},
                \quad t=T^{2/(2-\omega)},\quad
                        \epsilon=\omega/(2-\omega).
$$
取 $r=\lfloor R T^{-\epsilon/6}\rfloor$。若 $r<C_3$，直接用 $m\le1$ 及 $a\gtrsim R^{-p/2}$，后者由 (1) 在原点得到。可先缩小 $\omega$。于是中间一式有某个正幂。最后由打包式中取 $u>2$ 与中间一式插值，缩小 $\xi$ 即证 (4)。此处没有对不同振幅下的有场横核作单调比较。

## 一处一对端头的圈链

先证
$$
     B_n:=\sum_{|S|=n} E\prod_{i\in S}X_{x_i} X_{\vartheta x_i}
                        \le C^n/(n!)^\kappa .                       \tag{5}
$$
按 Ginibre 可先加上 $H$。把 $S$ 写成有序互异指标再除以 $n!$。每个指标 $i$ 用测度 $a^2$ 求和，每个端头的磁读数除以 $a$。于是没有其余归一因子，且单指标总质量有界。

将 $2n$ 个端头按[实色路的实际配偶](../arm/vacuum.md#记号与抽路)分成配对及各自接场的单端。指定真实配对后，可以按任意预定次序抽取这些路。先给一条路作标号，把同色的两个端头改为横色，保留其它真实配偶的条件。抽出的边及接合留下振幅削弱图，其余实际配偶的计数规则不变，见[逐条取样](../arm/distinct.md#有限图)。所以当前一对的权总量是某张削弱图上的 $K_d(i,j)/a^2$。若一个端头接场，另一头从 $H$ 中取，抽出的权总量是 $m_d(i)/a\le CT$。当前图只依赖已经抽出的路。特别在此时尚未查看的其余位置上，(4) 对这张图仍一致成立。这里的 $H$ 从始至终加在**全部** $U$ 上。

把同一指标的两枚端头并为一个顶点。图的每一分量为一条链或一个圈，可有重边。每条链恰有两枚接场端，允许单独一个顶点。一条自圈从一点到镜像，权至多 $C$。其它边均连接两个不同指标。按分量顺次抽路，若上界需要放开指标不得复用的限制，仍在每一条边上保留两端指标不同。下面的费用已经包括该分量全部指标的求和。

* 有 $k$ 条边的链，先选一端的指标，再从该端逐边前进。按 (4) 每次新指标及当前路合计至多 $C T^{-\xi}$。最后抽两枚接场端，故总费用至多 $C^{k+1} T^2 T^{-k\xi}$。
* 有 $k\ge2$ 条边的圈，先选一个指标，沿圈走 $k-2$ 步，再让最后一个新指标接到当前端及初端。后两条边先抽前一条，末条在所有余图上一律放大到零场 $G/(2a^2)$。对这个新指标用 Cauchy，(4) 的末式和零场平方行和给 $C T^{-\xi/2}$。故总费用至多 $C^k T^{-k\xi/4}$。$k=2$ 时用同一估计。

所用积分次序可由末分量、末步往回归纳。末步上界对先前给定的每张余图都成立，因而不要求不同边的路独立。

若有 $b$ 个自圈、$2s$ 枚接场端、$r$ 条其它边，则 $b+s+r=n$，有 $s$ 条链。此类分拆的个数除以 $n!$ 至多
$$
       \frac1{n!}\binom nb\frac{(2(n-b))!}{(2s)!\,r!\,2^r}
                        \le\frac{C^n}{b!\,s!}.
$$
这里先指定自圈，再任意配其余端头，计数只增大。合并各项，得到
$$
       B_n\le C^n\sum_{b+s+r=n}
                      \frac{T^{2s}T^{-\xi r/4}}{b!\,s!}.
$$
先在有限自由图估计再取耗尽。取 $T=(1+C_4 z)^{4/\xi}$，$C_4$ 充分大，则
$$
                  \sum_n z^n B_n
                     \le 2\exp\big[C z(1+C_4 z)^{8/\xi}\big]
                                     \qquad(z\ge0).
$$
代入 $z=n^{1/(1+8/\xi)}$ 即给 (5)。自圈应当单独计数，否则去对角后仍会损失这一阶乘。

## 角权和负矩

令 $z_x=e^{\mathrm i\varphi_x}$。由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，
$$
     \left\| E\left[\prod_{i\in S} z_{x_i}^{k_i}\ \middle|\ V\right]
                       \right\|_2^2
          = E\prod_{i\in S} z_{x_i}^{k_i}\bar z_{\vartheta x_i}^{k_i}.
$$
各 $k_i$ 都为奇数。对充分大 $R$，全部位置构成独立集。用[独立集阶乘 (3)](../entropy/sign.md#在一个独立集保留阶乘)并删去第一色的偶次平方，右端至多
$$
     \left(\prod_{i\in S}\frac{C^{|k_i|}}{|k_i|!}\right)^2
                            E\prod_{i\in S}X_{x_i}X_{\vartheta x_i}.
$$
因此可以对各标任取有界奇读数，按 Fourier 系数模不超过一估计，乘 $e^{b|\mathbf k|_1}$ 求和仍只付 $C_b^n$。可先用 Fejér 平滑，(2) 来自 (5)。对有限的例外半径用染色后的平方根阶乘也够。

令 $N_\rho$ 为每个号独立以概率 $(1-\rho)/2$ 翻转的核。对每个固定 $q\ge2$，取充分小的 $\rho_q>0$，有 $\|N_{\rho_q} f\|_q\le\|f\|_2$。只须在一位上对 $1\pm b$ 用
$$
            \tfrac12(|1+\rho_q b|^q+|1-\rho_q b|^q)
                                \le(1+b^2)^{q/2}
$$
并由 Minkowski 逐位迭代。此不等式由 $b=0$ 的二阶展开、小 $\rho_q$ 和对 $|b|\ge1$ 用三角不等式得出。对实部虚部分别用此式，按 (2) 有 (3) 的第一项，转角在任意固定复带内仍有同一类上界。

为证负矩，任取 $0<r<1$。对固定 $s>0$ 及充分小的 $\rho>0$，正函数满足
$$
                  \|N_\rho f\|_{-s}\ge \|f\|_r .
$$
这里 $\|g\|_t=(\int g^t)^{1/t}$。一位时只须对 $1\pm b$、$0\le b\le1$ 验证，左端至少 $1-C_s\rho^2 b^2$，右端至多 $1-c_r b^2$，由严格凹和零点展开即得。多位时用负次幂均值对正函数的凹性逐位迭代，凹性也可直接对一条线求二阶导数并用 Cauchy。

在每个 $x_i$ 周围放半径 $c' l$ 的盒，互不相接并与过去分离。给定盒外，所有中心独立，记真号均值为 $d_i$。由[任意外角的奇读数比较](../entropy/sign.md)和[正边界幂上界](../intersect/stiff.md#两个方向的转换)，有 $|d_i|\le C W_{\lfloor c'l\rfloor}\to0$ 一致。因此固定 $\rho$ 后，大 $R$ 时
$$
           F=N_\rho F_*,\qquad
           F_*(V,y)=E\left[\prod_i(1+y_i d_i/\rho)\mid V\right]
$$
是一个正概率密度的独立翻号。由 (2)，$E_V\int F_*^2\,d\nu\le C_\rho$，因为第 $n$ 阶系数恰乘 $\rho^{-n}$。对每个 $V$，插值给
$$
      \int F^{-s}\,d\nu\le
          \left(\int F_*^2\,d\nu\right)^{s(1-r)/r}.
$$
取 $r>s/(1+s)$ 再选 $\rho$ 即可。有限例外半径的密度有正下界，由有界度和有限能量。条件资料再作独立后处理时用 Jensen。由此得 (3)。
