# 带权尺度压强下的周期磁点板

**原格定理，研究推导待复核。** 取三维零场自由 XY 的 $\beta_\chi$。沿用[全格磁单位](../normalization.md)及[带权尺度压强](../modular/mean.md#共同的尺度代价)。以下把[周期磁点界](../stress/smallball.md)所需的各尺度统一压强换成仅在当前尺度有界。用较小尺度的压强时，以高阶格点消矩压低其权。

## 结论

记 $m=2^j$，令
$$
   c_m^2=m^{-3}\sum_{|x|_\infty\le m}\mathbb E[s_0^1s_x^1],
        \qquad B_j=1+\max_{2\le i\le j}2^{-\sigma(j-i)}\Pi_{2^i}.
$$
$\Pi_d=\log Z(d,d,d)-d^3\mathsf p$，$\mathsf p$ 为每点压强。对 $j<2$ 令 $B_j=1$。任意固定 $\sigma>0$ 均可，常数可依赖 $\sigma$。取[两个标架](../stress/smallball.md#周期磁点的上界与小球概率)
$$
         (e_x,e_t,e_y),\qquad(e_x+e_t,e_x-e_t,e_y)
$$
及其立方像。$D_m$ 在每根标架轴各取周期 $2m$，这里 $m$ 可用纯二幂。设 $G_m(z)=\mathbb E^{D_m}[s_0\cdot s_z]$，$L_j$ 为上述各图上 $z$ 的标架坐标在 $m\{0,1\}^3\setminus\{0\}$ 时 $G_m(z)$ 的最大值。则
$$
   \boxed{\quad
      L_j+m^{-3}\sum_{z\in D_m}G_m(z)
                \le \exp(C B_j)c_m^2.
        \quad}                                                       \tag{1}
$$
求和一项可取任一标架。取 $m\ge4$，在任意边长为 $2m$ 正整数倍的正方横截面上，以真实整数层转移的顶特征值归一为 $A$，则
$$
   \boxed{\qquad
       \|A^{m/2} s_x^i A^{m/2}\|\le \exp(C B_j)c_m .
          \qquad}                                                    \tag{2}
$$
同式适用于真自由全格。常数与横向倍数无关。以上两式在 $m=d_0\,2^j$、$d_0$ 为固定正奇数时同样成立，$B_j$ 的定义不变，$C$ 可依赖 $d_0$。

特别地，若 $H_{\lfloor\log_2 R\rfloor}$ 一致有界，$0<\sigma<1$ 取该权中的指数，则在任意二幂横截面 $n\ge R$ 及全格上，对 $1\le h\le R$，
$$
     \frac{\|A^h s_x^i A^h\|}{b(1/R)}
               \le C \exp\!\left(C(R/h)^\sigma\right).              \tag{3}
$$
事实上取可用的最大 $m\asymp h$，必要时补空步。由[磁化率比较](../../infrared/scale.md#结论与临界点)，$c_m/b(1/R)\lesssim (R/m)^{3/2}$，而 $B_j\lesssim (R/m)^\sigma$。有界的小 $h$ 用单点上界。本结论允许正热隙缩短时有增长，[八格磁点的独立位移](source.md#另一个八格结论)只需其对数可积。若以[两点动量差](momentum.md)作单点逼近，过去的权指数还可任意增大。

## 固定比例的热迹和小球

对 $m$ 的固定比例正交或错缝图，若周期格包含在 $(m/2^a)\mathbb Z^3$ 中，且对该格的指数为固定的二幂，则
$$
   e^{\mathsf p V}\le Z\le \exp(\mathsf p V+C_a B_j).
$$
这里和下文常数也可依赖用到的固定比例和指数。确实用[双盖比较及正迹 (5)–(7)](../action/rank.md#统一的归一化)，每次只须读某个 $i\in[j-O(1),j]$ 上的 $\Pi_{2^i}\le C B_j$。若要支付 $m$ 的固定小比例的正迹，先下调到固定二进比例，再用幂迹单调性。所有应用都在 $j$ 足够大时作，剩下有限个尺寸可直接增大常数。这说明相关比较中的每个归一化因子均至多 $\exp(C B_j)$。标架间坐标变换只涉及分母为二的幂，行列式为一或二，所以并不需要预先在 $m$ 内放入奇因子。

按[把小球下界传到周期图](../stress/smallball.md#把小球下界从全格传到周期图)，取胞心的格盒 $Q$，半径 $\lfloor m/10\rfloor$。令 $M=\sum_{x\in Q}s_x$，有
$$
        \mathbb E^{D_m}\exp(-|M|^2/(m^6c_m^2))
                          \ge \exp(-C B_j).
$$
确实所引棋盘和 Jensen 的下界只损失 $O(1)$ 和本图空配分的对数余项。另一方面按[磁窗长度的负矩 (1)](../../non-gaussianity/cascade/radius.md)，在这张有限图取任一 $0<a<1/2$，左侧至多为
$$
             C_a \left(\frac{m^3 c_m}
                      {(\mathbb E^{D_m}|M|^2)^{1/2}}\right)^a .
$$
用有限个格盒覆盖全图，按相关非负性和 Cauchy 得 $\mathbb E^{D_m}|\sum_{D_m}s_z|^2\le e^{C B_j}m^6 c_m^2$。由平移不变性得 (1) 的和式。

## 单向的高阶控制

写
$$
      W_j=1+L_j/c_m^2,\qquad F(z)=G_m(z)/c_m^2 .
$$
有 $1\le W_j\le C m^3$，因为 $c_m^2\ge1/(2m^3)$。对任意固定 $\kappa>0$，取一根格轴或面对角 $u$。若 $u\cdot z$ 在投影圆上离零至少 $\kappa m$，则 $F(z+l u)$ 在格点 $|l|\le r_\kappa m$ 上有一个**精确**的解析延拓 $f(l/m)$，满足
$$
   \boxed{\qquad
       \sup_{|w|\le r_\kappa}|f(w)|
                      \le e^{C_\kappa B_j} W_{j-a_\kappa} .
        \qquad}                                                     \tag{4}
$$
$r_\kappa>0$、$a_\kappa\ge1$ 只依赖几何，可取 $a_\kappa$ 为整数。这里是单变量位移，其余坐标固定。

具体沿 $u$ 截层。在两个点各取半宽 $m'/2$ 的板，$m'=2^{-a_\kappa}m$。按[横截面和错缝的计算 (5)](../stress/smallball.md#横截面可以有错缝)，可固定 $a_\kappa$ 使 $2m'$ 整除截面的两个横周期，并留足正比例空隙。在每个板上，时间反射重复、两轴横向棋盘和八点配对给出板范数至多 $e^{C_\kappa B_j}\sqrt{L_{j-a_\kappa}}$。该处正交长柱的单位时间对数余项至多为 $C_\kappa B_j/m$，正是上节取正比例正迹的推论。横截面有错缝时同样以该上界计费，错缝平移酉不增加范数。现在令一段空隙长度加 $m w$、另一段减 $m w$，实际位移 $l$ 以标架整步计。两个端点若在斜格的不同奇偶层，就各留固定的一步半层作连接。剩下复时间幂只在正整步上取，实部留有固定比例余量。一段留白付迹，其余付范数，$c_{m'}^2/c_m^2\le C_\kappa$。这给 (4)。没有在一个变动的小尺度上要求所有更小尺度的余项有界。

## 三个独立方向

若 $z$ 同时有三根线性独立的上述方向，且各投影距离均至少为 $\kappa m$，则对任意固定 $\theta>0$，
$$
                 0\le F(z)\le e^{C_{\kappa,\theta} B_j}
                                      W_{j-a}^{\theta},
           \qquad a=a_{\kappa/2}.                                   \tag{5}
$$
重点是 $a$ **不依赖** $\theta$。取充分大的固定整数 $r$，$3/(r+3)\le\theta$。先允许三根方向各移动 $\le c_\kappa m$ 步，$c_\kappa$ 充分小。投影距离仍至少 $\kappa m/2$，故在这些格点可以分别使用 (4)。

在 $|l|\le D$ 取实权 $w_l$，满足 $\sum w_l=1$、$\sum w_l l^p=0$ 于 $1\le p<r$，$|w_l|\le C_r/D$。$D$ 充分大时，可在 $l/D$ 上取次数小于 $r$ 的多项式除以 $D$，因其矩阵趋于正定的连续 Gram 矩阵。依次以这份平均替换每个方向的零位移，用 (4) 的 Taylor 余项。前面已移动的坐标始终只在实格上，权的绝对和至多 $C_r$，故
$$
 F(z)\le C_r D^{-3}\sum_{z'\in D_m} F(z')
        +C_{r,\kappa} (D/m)^r e^{C_\kappa B_j} W_{j-a}.
$$
小格盒内三方向给出互异位移，首项用了 $F\ge0$。取 $D=\lfloor c_\kappa m W_{j-a}^{-1/(r+3)}\rfloor$。因 $W_{j-a}\lesssim m^3$，$D$ 一致趋无穷。由 (1) 的和式，右边至多 $e^{C_{r,\kappa} B_j}W_{j-a}^{3/(r+3)}$，即得 (5)。

## 两个坐标都在半周期的斜图

按[八个中心的方向分类](../stress/smallball.md#从两个方向的板界返回点值)，除一个情形外，定义 $L_j$ 所需的点都可在同一 $\kappa_0>0$ 下用 (5)。余下的是斜标架坐标 $(m,m,0)$，即原坐标 $z=(2m,0,0)$。此时 $u=e_x+e_t$ 的投影圆长 $4m$，投影距离 $2m$。在 (4) 中先固定所需 $r_0>0,a_0\ge1$，与下文的 $\epsilon$ 无关。

对任意充分小的固定 $\epsilon>0$，沿 $u$ 移动 $l$ 步，$\epsilon m\le l\le2\epsilon m$。在 $e_x,e_t,e_x+e_y$ 的投影圆上距离均为 $l$。故整段实格点上
$$
                    |f(l/m)|\le e^{C_{\epsilon,\theta} B_j}
                                      W_{j-a_\epsilon}^{\theta}
$$
由 (5) 得到，$a_\epsilon$ 仍不依赖 $\theta$。用该段上 $d$ 个近等距格点在零处作 Lagrange 插值，$1\le d\le c\epsilon m$。各系数绝对值之和至多 $C_0^d$，$C_0$ 为绝对常数，因为点间距至少 $c\epsilon/d$ 且到零距离至多 $2\epsilon$，分母有左右阶乘。由半径 $r_0$ 的圆周余项，
$$
       F(z)\le C_0^d e^{C_{\epsilon,\theta} B_j}
                                      W_{j-a_\epsilon}^{\theta}
                + e^{C B_j}(C_1\epsilon)^d W_{j-a_0}.
$$
$C_1$ 与 $\epsilon$ 无关。取 $d=1+\lfloor\log W_{j-a_0}/\log(1/(C_1\epsilon))\rfloor$，因 $d=O_\epsilon(\log m)$ 允许这样取。于是
$$
                F(z)\le e^{C_{\epsilon,\theta} B_j}
                         W_{j-a_\epsilon}^\theta W_{j-a_0}^{\eta},
       \qquad \eta=\frac{\log C_0}{\log(1/(C_1\epsilon))}.
$$
先定 $\epsilon$ 使 $\eta 2^{\sigma a_0}<1/8$，再取 $\theta$ 使 $\theta 2^{\sigma a_\epsilon}<1/8$。其它中心在 (5) 的 $\theta$ 也取到满足同样界。

因 $B_{j-a}\le2^{\sigma a}B_j$，以上给
$$
    \frac{\log W_j}{B_j}\le C+\tfrac14\max_{0\le i<j}
                                      \frac{\log W_i}{B_i}
$$
于充分大 $j$ 成立。起始有限段有界，归纳得 (1)。

## 任意大的正交横截面

对横向两个周期均为 $2m$ 正整数倍且无错缝的情形，上文 (4) 所用的[八胞棋盘](../stress/smallball.md#横截面可以有错缝)给
$$
   \|A^{m/2} s_0^i A^{m/2}\|
        \le \left(e^{-\mathsf p |D_m|} Z(D_m)
             \left|\mathbb E^{D_m}\prod_{\text{八胞}} s_{\rm 心}^i
                      \right|\right)^{1/8}.
$$
此处沿原格轴取普通标架。说明大周期没有额外费用。取纵向 $2p$ 个长 $m$ 的胞，按[无错缝的空图抵消 (4)](../stress/tile.md#棋盘的第一步保留错缝)，先固定横截面，让 $p\to\infty$，空图除以顶特征值相应幂后趋于一。被铺满部分取根后，顶特征值只须用体积压强下界，三个方向分别降到两个胞即可。右端按八点配对至多为 $e^{C B_j}\sqrt{L_j}$。这证明 (2)。取相同周期的横向穷竭和固定柱试验，按[全格板核的极限](../energy/plane.md#横向板只付原算子范数)得到全格版本。

同一证明对任意实或复经典柱函数 $Y$ 成立，只要它支在中心距各胞端至少 $m/4$ 的盒内。若 $T(Y)$ 是从 $-m/2$ 到 $m/2$ 之间按空转移顶特征值归一的真实板，则有
$$
       \|T(Y)\|
          \le e^{C B_j}
             \left|\mathbb E^{D_m}\prod_{\text{八胞}}Y_{\rm 胞}
                                                \right|^{1/8}.       \tag{6}
$$
镜像逐次取反射共轭。固定格距上先取连续柱函数即可，以下只用这类。没有用 $Y$ 的上确界代替右端。
