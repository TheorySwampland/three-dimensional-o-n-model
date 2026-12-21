# 任意分量的正场相关体积与临界非高斯性

固定三维最近邻单位球面铁磁，有限整数 $N\ge2$，$\beta=\beta_{\rm ord}$ 或 $\beta_*$。分别用[体磁化起点](boundary.md)或[周期端点](endpoint.md)的唯一平移不变态。下文也适用于同样有唯一平移不变零场态、零自发磁化和所引二点与重构输入的温度。横轴 $Y$ 与场轴 $X$ 正交，作用加 $h\sum_x X_x$，$\nu_h$ 取平移不变态。用单分量归一化
$$
 \begin{gathered}
       K_h(x)=\nu_h(Y_0Y_x),\qquad M(h)=\nu_h X_0,\qquad
       \chi(h)=\sum_x K_h(x)=M(h)/h,\\
       \xi(h)^2=\frac{\sum_x |x|^2 K_h(x)}{6\chi(h)},\qquad
       r(h)=(h M(h))^{-1/3},\qquad Q(h)=\frac{\xi(h)^3}{r(h)^3}.
 \end{gathered}
$$
$\xi$ 使用欧氏模长，$h>0$。写 $S_R=\sum_{x\in[-R,R]^3}K_0(x)$，即点积归一化下的 $X_R/N$。置 $b_R=(R^3 S_R)^{-1/2}$。本页是研究证明，待复核。

## 定理

只假设一个正场上界
$$
             \boxed{\qquad\limsup_{h\downarrow0} Q(h)<\infty.\qquad}    \tag{H}
$$
则有
$$
      \liminf_{h\downarrow0}\frac{h M'(h)}{M(h)}>0,\qquad
      \chi(h)\asymp S_{r(h)},\qquad
      \chi(b_R)\asymp S_R.                                           \tag{1}
$$
令 $R\to\infty$，取零场
$$
           \Phi_R(f)=b_R\sum_i f(i/R)Y_i
$$
的任一标度极限 $\Phi$，写单分量二点位移测度为 $\Lambda$，接触原子为 $c_0=\Lambda(\{0\})$。对每个非负实 Schwartz 测试，
$$
 \boxed{\quad
    \lim_{t\to\infty}\frac{2}{t^2}\log\mathbb E e^{t\Phi(f)}
        =\inf_{t>0}\frac{2}{t^2}\log\mathbb E e^{t\Phi(f)}
        =c_0\int_{\mathbb R^3} f^2 .
       \quad}                                                        \tag{2}
$$
因而只要二点有非接触部分，**每个非零非负窗都有严格负的四阶累积量**。有非零非高斯的重构子列。结论对任意确定性正标量归一化的非零弱子列极限仍成立，(2) 的 $c_0$ 用相应场的接触系数。

这是 [XY 相关体积判据](../lee/volume.md) 的任意分量版本，还识别大参数 Laplace 增长的精确系数。证明允许二点同时含接触与非接触部分。没有采用 $K_h(x)\le K_0(x)$ 的逐点比较，没有证明临界模型满足 (H)。特别地若所有临界子列都满足四点 Wick 等式，就必有 $\limsup_{h\downarrow0}Q(h)=\infty$。

## 一　同一探针和两种背景

正场下 $\chi(h)$ 有限、$K_h\ge0$ 逐项，见[加权旋转](../ising-ii/positive.md#加权旋转)。$\chi(h)$ 不增，$M(h)$ 不减，$M(0+)=0$。确实 $M'(h)$ 等于纵向中心化二点 $L_h$ 的和，且
$$
     0\le\widehat L_h(k)\le M'(h)\le\chi(h),
$$
见[一维条件谱的应用](next-square.md#三齐次场的下界)，这里固定 $h>0$ 的证明只用对称性、反射正性及 $|L_h|\le K_h$。也可用[任意实场的协方差比较](real-wick.md#被标记的一条路)。由零场唯一性、二点不可和及 Fatou，$\chi(h)\to\infty$。正场压强增量 $p(h)$ 满足
$$
            hM(h)/2\le p(h)=\int_0^h M(u)\,du\le hM(h).
$$

对正的同向背景表 $a,b$，用下标表明相应自旋均值和横向核，记
$P_b(v)=\log\mathbb E_b e^{\sum_i v_iY_i}$。对任意有限支撑 $v\ge0$ 有
$$
 \begin{aligned}
 |M_{a,i}-M_{b,i}|
      &\le\sum_j |b_j-a_j|\sqrt{K_a(i,j)K_b(i,j)},\\
 |P_a(v)-P_b(v)|
      &\le\sum_j |b_j-a_j|\sqrt{(K_a v)_j(K_b v)_j}.
 \end{aligned}                                                       \tag{3}
$$
第一式对所有 $N\ge2$ 见[两背景比较](probe-field.md#一只留一个方向的两端比较)，$N=2$ 直接在平面作[半圆插值 (4)](../ising-ii/semicircle.md)。第二式对 $N\ge3$ 来自[同时加探针 (4)](probe-field.md#二同时加探针)后沿探针参数积分。下文实际只对 $N\ge3$ 用第二式。表有固定正下界时可由[正场穷竭](probe-field.md#三穷竭)取极限。以下非齐次表都只在有限集不同于某个正常数。

还用同向背景下任意有限实扰动的[次高斯上界 (6)](../ising-ii/semicircle.md#逐点停止给出任意向量扰动)
$$
        \log\mathbb E_a e^{\sum v_i(V_i-\mathbb E_a V_i)}
                  \le\tfrac12 |v|^{\mathsf T}K_a |v|
                                                                    \tag{4}
$$
其中 $V_i$ 是任一单位自旋坐标，$|v|$ 逐项取模。零场也成立。齐次正场的右边至多为 $\chi(h)\sum v_i^2/2$。

## 二　有界相关体积迫使纵向响应不退化

先处理 $N\ge3$。若 (1) 首式失败，取 $h\downarrow0$ 使 $d_h=M'(h)/\chi(h)\to0$。简写 $r=r(h),\ \chi=\chi(h)$。由 (H) 及 $r(2h)\le r$，两份横向位移概率 $K_h/\chi$ 和 $K_{2h}/\chi(2h)$ 的二阶矩都至多为 $C r^2$。取固定 $B\ge2$，令背景 $a$ 在 $Q_{Br}=[-Br,Br]^3$ 中等于 $2h$，外面等于 $h$。记
$$
             U=h\sum_{i\in Q_{Br}}(X_i-M(h)).
$$
则 $\operatorname{Var}_{h} U\le C B^3 d_h\to0$，因为 $r^3h^2\chi=1$。由 (4)，$e^U\to1$ 在任意固定有限次均值成立。因此对任一支于固定倍数的 $r$ 盒、一致有界的实表 $v$，
$$
     h\sum_i v_i (M_{a,i}-M(h))=o(1),\qquad
              P_a(h|v|)-P_h(h|v|)=o(1) .                            \tag{5}
$$
只须在 $h$ 下用倾斜 $e^U/\mathbb E_h e^U$，再用 (4) 控制其它窗的矩。这里和下文先固定各盒的倍数，再送场趋零。

取固定 $D\ge1$，$B\ge2D+1$，令 $I=Q_{Dr}$。由 (5) 及非齐次 Ward 行和 $\sum_j a_j K_a(i,j)=M_{a,i}$，
$$
       h^2\sum_{i\in I,j}K_a(i,j)
                 \le h\sum_{i\in I}M_{a,i}\le C D^3+o(1).
$$
另一方面，
$$
       h^2\sum_{i\in I,\ j\notin Q_{Br}}K_{2h}(i,j)
                                  \le C D^3 B^{-2}.
$$
以 Cauchy 用 (3) 比较 $a,2h$，仅需在外部求和。由此
$$
 \begin{aligned}
    h\left|\sum_{i\in I}(M_{a,i}-M(2h))\right|
       &\le C D^3/B+o(1),\\
   |P_a(t h\mathbf1_I)-P_{2h}(t h\mathbf1_I)|
       &\le C |t|D^3/B+o(1).
 \end{aligned}
$$
用 (5) 后送 $B\to\infty$。第一式给 $M(2h)/M(h)\to1$，即 $\chi(2h)/\chi\to1/2$。第二式说明两齐次场下 $h\sum_I Y_i$ 的对数矩母函数在每个固定实 $t$ 处相差趋零，负参数用对称性。由 (4) 的统一指数矩，两份方差之差趋零。可是
$$
    \frac{\operatorname{Var}_h(h\sum_I Y_i)}{h^2 |I|\chi}
                   \ge 1-C/D,\qquad
    \frac{\operatorname{Var}_{2h}(h\sum_I Y_i)}{h^2 |I|\chi}
                   \le \chi(2h)/\chi .
$$
左边用盒与其平移的交集比例至少为 $1-C|x|/(Dr)$ 和二阶矩。固定大 $D$ 矛盾。$N=2$ 用[两次独立配对的下界 (1)](../lee/goldstone.md#结论)即得 (1) 首式。

## 三　压强半径与零场方和

取 $\alpha\in(0,1)$ 使充分小正场上 $M'(h)\ge\alpha M(h)/h$。于是
$$
    M(sh)\le s^\alpha M(h)\quad(0<s\le1),\qquad
      \int_0^h\chi(u)\,du\le M(h)/\alpha .
$$
对 $N\ge3$，(3) 在两齐次正场 $a,b$ 的第二式给上界
$|b-a|\sqrt{\chi(a)\chi(b)}\sum_i v_i$。分割正场区间求和，再让场的下端下降至零。固定图窗上有正场选态的弱收敛，于是
$$
           |P_h(v)-P_0(v)|\le\alpha^{-1} M(h)\sum_i v_i
                       \qquad(v\ge0).                              \tag{6}
$$

下面证明 $\chi(h)\le C S_{r(h)}$。在正场下 $K_h$ 满足[对角子格比较 (6)](longitudinal-spectrum.md#一对角子格的频率比较)。由 (H)，$\widehat K_h(k)\ge\chi/2$ 在 $|k|\le c/r$ 成立，直接用 $1-\cos u\le u^2/2$。沿一根轴 $\omega^2\widehat K_h(\omega e_1)$ 在 $[0,\pi]$ 不减，再用子格比较，得
$$
            \widehat K_h(k)\ \ge\ c'\chi/(1+r^2|k|^2)
                     \qquad (|k|_\infty\le\pi/2).
$$
取小的固定 $\delta>0$，$I=Q_{\delta r}$，$V=|I|$。对 $F=\sum_I Y_i$，在 $|k|\le c''/(\delta r)$ 有 $|\widehat{\mathbf1_I}(k)|\ge V/2$，故
$$
            \operatorname{Var}_h F\ge c_1\delta^2 V\chi .
$$
取 $v=\mathbf1_I/(\delta\sqrt{V\chi})$，以 $\cosh x\ge1+x^2/2$ 得 $P_h(v)\ge c_2>0$。而 (6) 的误差至多为
$$
          C M(h)\sqrt{V/\chi}/\delta\le C'\sqrt\delta .
$$
固定足够小的 $\delta$，再用 (4) 的零场上界即有
$c_2/2\le P_0(v)\le S_{2\delta r}/(2\delta^2\chi)$。这给所需方向。$N=2$ 可直接用[同向场中的横向比较](../lee/response.md#正场与分离源) $K_h\le K_0$，对同一个窗 $F$ 比较方差即可。

零场 [端点二点输入 (1)](endpoint.md#定理)给 $S_R\gtrsim R$、$S_R\le C R^2$，以及 $S_L/S_R\le C(L/R)^2$ 对 $L\ge R\ge1$。还有
$$
                \operatorname{Var}_0\sum_{Q_R} Y_i\asymp R^3 S_R,
$$
下界用每个盒内位移都有 $c R^3$ 个实现。取 $h=b_R$，由对称性和二阶项得 $P_0(h\mathbf1_{Q_R})\ge c$。由[反射铺满 (9)](massless-square.md#四每点压强与大盒)，它至多为 $|Q_R|p(h)\lesssim R^3 h^2\chi(h)$。此处 (9) 的有限体积证明只用齐次参考态的反射正性和正场穷竭。因此 $\chi(b_R)\gtrsim S_R$，即 $r(b_R)\lesssim R$，再用刚证的上界和固定倍数放大，得 $\chi(b_R)\asymp S_R$。反之沿任意 $h\downarrow0$，可按 $b_R\asymp h$ 选整数 $R$，由 $b_R$ 单调及相邻比有界即得。因为 $M$ 不减、$\chi$ 不增，场相差固定倍时 $r,\chi$ 也只差固定倍。故 $S_{r(h)}\asymp\chi(h)$，完成 (1)。

## 四　把大参数下的横向质量压入接触原子

固定任一极限列，$\Lambda_R=S_R^{-1}\sum_x K_0(x)\delta_{x/R}\to\Lambda$ 局部弱收敛，可先抽子列。用 $\chi(b_R)\asymp S_R$ 以及第二节的 $\alpha$，有
$$
    C_R(t)=\chi(t b_R)/S_R\le
       \begin{cases}
            C t^{\alpha-1},& 0<t\le1,\\
            C,&t\ge1.
       \end{cases}
$$
在 $(0,\infty)$ 的紧子区间上，$C_R(t)$ 不增而 $t C_R(t)$ 不减，故可抽到局部一致收敛子列。记极限为 $C(t)$，$c_\infty=\lim_{t\to\infty}C(t)$。将证
$$
                             c_\infty\le c_0 .                      \tag{7}
$$
关键在于另放一个小参数 $s$，先固定它，把 $t$ 送到无穷大，最后才令 $s$ 趋零。

记 $\Lambda_R^t=S_R^{-1}\sum_x K_{t b_R}(x)\delta_{x/R}$。由 (H)，
$$
       \int |x|^2\,d\Lambda_R^t(x)
       \le C R^{-2} C_R(t) r(t b_R)^2
       = C t^{-4/3} C_R(t)^{1/3} .                                  \tag{8}
$$
对每个固定 $t$ 只在 $R$ 充分大时使用。若 $c_\infty>0$，在 $t>s>0$ 应用 (3) 第一式，按位移是否在 $Q_\epsilon$ 内分开，以 Cauchy 及 (8) 得
$$
 \frac{t C_R(t)-s C_R(s)}{t-s}
  \le \sqrt{C_R(t)\,\Lambda_R^s(Q_\epsilon)}
            +C\epsilon^{-1}t^{-2/3} C_R(t)^{1/6} C_R(s)^{1/2}.
$$
这里 $Q_\epsilon=[-\epsilon,\epsilon]^3$ 是物理盒。先送 $R\to\infty$，再令 $t\to\infty$，推出
$$
            c_\infty\le\liminf_R \Lambda_R^s(Q_\epsilon)
                        \qquad(\epsilon>0,\ s>0).                    \tag{9}
$$
若 $c_\infty=0$ 则 (9) 自动成立。$N=2$ 可用逐项 $K_{s b_R}\le K_0$，送 $\epsilon\downarrow0$ 即得 (7)。

对 $N\ge3$，若 $s=s_R\to0$，则 $\Lambda_R^s\to\Lambda$ 局部弱收敛。事实上在 (6) 取 $v_i=|u| b_R f(i/R)$，$u$ 固定且 $f$ 非负紧支光滑，右端至多
$$
      C_f |u|\,s^\alpha b_R R^3 M(b_R)\le C'_f |u|\,s^\alpha .
$$
所以相应的横向方差与零场的差趋零，由对数矩母函数在每一固定实参数的差趋零及统一指数矩即可。零场界用 (4) 和 $S_{D R}\lesssim_D S_R$。取足够大的非负窗，卷积在预定紧集有正下界，所以给出这些位移测度在紧集的一致质量界。格点卷积的 Riemann 和一致趋于连续卷积，故由极化及一端取近似单位识别极限。对固定闭盒 $Q_\epsilon$，(9) 中令 $s\downarrow0$，可对每个 $s$ 选充分大的 $R$ 保留下界至任意小误差，再用上述同时收敛与闭集上界，得 $c_\infty\le\Lambda(Q_\epsilon)$。令 $\epsilon\downarrow0$ 即得 (7)。

## 五　压强上界与分块下界

按第四节的子列有
$$
       R^3p(t b_R)=\int_0^t u C_R(u)\,du
          \longrightarrow p_*(t)=\int_0^t u C(u)\,du ,
       \qquad 2p_*(t)/t^2\longrightarrow c_\infty
                          \quad(t\to\infty).
$$
第一处收敛对有界闭区间一致。对 $f\ge0$ 紧支光滑，在零场用反射铺满，
$$
          \log\mathbb E e^{t\Phi(f)}
                 \le\int p_*(t f(x))\,dx .                          \tag{10}
$$
左端的极限有 (4) 支配，右端由 Riemann 和。对非负 Schwartz 函数也一样，因 $p_*(u)\le C(u^{1+\alpha}+u^2)$，而零场离散二次型由 $S_{D R}/S_R\lesssim D^2$ 及分壳给出一致连续半范数界。具体地对支于 $Q_{D R}$ 的表，乘 $b_R$ 后的二次型至多为 $C D^5$ 乘表的上确界平方，$D\ge1$，然后对各壳用三角不等式。除以 $t^2/2$，对 $t\to\infty$ 用支配收敛及 (7)，即得 (2) 的上界。

反方向有一个只用零场的论证。将 $f$ 在一个大物理盒内按小立方体切为 $f_j$。每个 $f_j$ 可取半开盒上的限制。各同轴自旋单项式的期望非负，由偶周期上的正系数展开后取极限。故
$$
  \begin{aligned}
    \log\mathbb E e^{t\Phi_R(f)}
       &\ge \log\mathbb E\prod_j\cosh(t\Phi_R(f_j))
        \ge \sum_j\mathbb E\log\cosh(t\Phi_R(f_j))\\
       &\ge \tfrac12 t^2\sum_j v_{R,j} - C t^4\sum_j v_{R,j}^2,
           \qquad v_{R,j}=\mathbb E\Phi_R(f_j)^2 .
  \end{aligned}                                                       \tag{11}
$$
第一步仅舍去非负项，最后用 $\log\cosh u\ge u^2/2-Cu^4$ 及 (4)。$R\to\infty$ 后每个方差成为
$\int\!\int f_j(x)f_j(x+y)\,dx\,\Lambda(dy)$，因小盒卷积的 Riemann 和在有界位移上一致收敛。再细分时，总和趋于大盒内 $c_0\int f^2$，因为非零位移项由小盒直径内去掉原子的测度乘 $\|f\|_2^2$ 控制，且最大单项趋零。最后放大盒，得到
$$
               \log\mathbb E e^{t\Phi(f)}
                          \ge \tfrac12 c_0 t^2\|f\|_2^2 .            \tag{12}
$$
这一步无需 (H)。与 (10) 一起还给出每个上述聚点的 $c_\infty=c_0$。同样，沿所选场极限列先令 $R\to\infty$ 再送 $t\to\infty$，$C_R(t)$ 的上、下极限都趋于 $c_0$。对上极限可固定一列 $t_j\to\infty$ 取对角子列，再以不增性用任一固定 $t$ 压住。下极限由每个固定参数极限均不小于 $c_0$ 即得。

## 六　严格四点与重构

若二点含非接触部分，其离零实解析非负密度不恒为零，见[端点重构](endpoint.md)及[旋转](../os/contact.md)。任何非负非零 Schwartz 窗的自卷积在零附近严格正，故
$$
                    \mathbb E\Phi(f)^2> c_0\|f\|_2^2.
$$
由 (2) 该窗不是高斯变量。其四阶累积量必严格负，下面给出零点论证。非负同轴窗沿正场轴的矩母函数有[半平面无零点](cone-source.md)，先在周期上给未测点加小正值，再用 Hurwitz，偶性给左半平面。由 (4) 及局部一致收敛传到极限并得到至多二阶的整函数。它在零点取一，全部零点只能在虚轴。若无零点，Hadamard 分解及偶性使它为高斯矩母函数。否则把正负虚根成对，设正根虚部为 $a_j$，按重数计。对数在零点的四次系数为 $-\sum_j a_j^{-4}/2<0$，因为属二的典范因子中指数补偿只改二次及以下的项。

最后按[端点的纪录尺度](endpoint.md)取无接触的非零重构子列。由[任意分量四点刚性](../dimer-hit/rigidity.md#一对标签相碰时的完整矩)，欧氏四点的非零连通部分不能仅由碰撞面承担，故对应实时间四点不满足 Wick 分解。换用其它确定性正标量归一化时，非零子列极限与同列再抽取的本归一化极限只差一个正倍数，二点接触质量乘该倍数的平方，(2) 的量词保持。

这个论证把正场相关体积的使用限于第二、三、四节。首个用途是使有限磁窗中的纵向微扰逼近齐次微扰，第二个用途是防止同一压强半径中的横向响应全部来自远处，最后用它把大参数下的响应压回接触项。这些步骤都没有排除对任意大 $C$ 仍有 $Q(h)>C$ 的临界场序列。
