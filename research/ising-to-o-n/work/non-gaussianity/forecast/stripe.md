# 交替薄层上的共轭三次单位根

**研究推导，待复核。** 采用[两区共轭公式](../fock/bicolor.md#混合的逐阶公式)的三维最近邻零场球面、三分量、偶周期磁化率端点同温周期热力学极限、W、$3/2<\rho<2$ 的宽二荷纪录、向外幂、有效尺度及旧路后的合格图 $q$。保留其中的未中心化和等高模板。以下**另假设**在 $q$ 上用 $T=\operatorname{diag}(1,\omega,\bar\omega)$、$\bar T$ 的任意纯张量词，在第一坐标互异处有[分离 Wick 值](../frame/rigid.md#分离词)，$\omega=e^{2\pi\mathrm i/3}$。只在 $q$ 上要此条件，不在给定弱桥后的末图上要求它。

## 输入

按[一个区域](../fock/unity.md#记号及前提)在 $q$ 上从任意非负弱窗 $W$ 向 $f$ 开一条普通桥，归一 $V_q(W,f)=1$，读完后再在末图上抽无色真空圈。先取热力学极限和格距极限，固定一个[联合聚点](../fock/height.md#联合聚点)。$B$ 为终点，$L,L_\gamma$ 为弱桥及各圈的时间，单位为 $m_s=s^3 b_s$。记 $\mathbb E_\chi$ 为对该律乘以非负有界终点权 $\chi(B)$ 后积分，不再归一。取 $v_b(x)=v(x-b)$ 为移动的非负有界连续势，$b\in\operatorname{supp}\chi$ 时均支在同一测量紧区 $K\Subset\{f>0\}$。本页的 $v$ 可随外加参数 $n$ 变化。置
$$
 \begin{gathered}
     U=\alpha G,\quad \alpha=1/\sqrt2,\quad
        A=\sqrt v\, U\sqrt v,\qquad
         \ell=L(v_B),\quad x_\gamma=L_\gamma(v_B),\\
      M=\ell+\sum_\gamma\min(x_\gamma^3,x_\gamma).
 \end{gathered}
$$
设 $h$ 为弱响应，用[真实终点壳势](../frame/propagate.md#以真实终点为中心的锥势)的记号
$$
  H(y)=\int \chi(b) f(b)h(b+y)\,db,\qquad
  R(z)=H(0)+\sum_{k\ge1}z^k
       \int H(y_1)\prod_{i=1}^k
                     v(y_i)U(y_i-y_{i+1})\,d\mathbf y,
                        \qquad y_{k+1}=0 .
$$
这里位移取时间位置减终点，故 $H$ 中用加号。假设有 $c_*,C_*>0$ 使
$$
             \|A\|_{\rm op}\le C_*,\qquad
             \operatorname{tr}A^3\le C_* n,\qquad
                   R(c_*)\le C_* e^{C_* n},\qquad n\ge1 .           \tag{1}
$$
后文只依赖这两个常数。$G^2$ 在原点不必可积。

## 结论

可将一份实随机数 $\Delta$ 与上述量一起记录，原联合律不变。对某个 $c>0,C<\infty$ 有
$$
             \boxed{\qquad
                 \mathbb E_\chi e^{c(M+|\Delta|)}
                                   \le C e^{C n}.
                  \qquad}                                          \tag{2}
$$
取任意有界的无迹复对角三阶阵 $D=\operatorname{diag}(d_1,d_2,d_3)$，记
$$
       q_D=\operatorname{tr}(D^2)/6,\qquad
      w_D(z)=\tfrac13\operatorname{tr} e^{zD},\qquad
      P_D(z)=e^{z d_1\ell}
               \prod_{x_\gamma>1} w_D(z x_\gamma)
               \prod_{x_\gamma\le1}
                    [e^{-q_D z^2 x_\gamma^2} w_D(z x_\gamma)] .
$$
则在原点一个固定小复盘内有
$$
 \boxed{\quad
     \mathbb E_\chi\big[e^{q_D z^2\Delta}P_D(z)\big]
        =R(d_1 z)
                 \exp\left[\sum_{k\ge3}\frac{z^k}{2k}
                          \operatorname{tr}(D^k)\operatorname{tr}(A^k)
                         \right].
      \quad}                                                        \tag{3}
$$
半径可另依赖 $D$ 的上界，不依赖 $n$。右侧指数中从三次起步。左侧这个同一中心化余项 $\Delta$ 来自分开两种颜色以后扣掉跨区二次项，允许大圈不作二次修正。它不要求已知格点平方和中心化后的方差。

## 先给小圈三次和及大圈一次和付费

有 $\mathbb E_\chi e^{c M}\lesssim e^{C n}$。确实用[单区的开盘公式](../fock/unity.md#wick-真空下的开盘)，在足够小的**正**参数 $z_0$ 处得到
$$
     \mathbb E_\chi\left[e^{z_0\ell}
                \prod_\gamma w_T(z_0 x_\gamma)\right]
          =R(z_0)\det(I-z_0^3 A^3)^{-1/2}
          \lesssim e^{C n}.
$$
$w_T(x)=\sum_{j\ge0}x^{3j}/(3j)!$，故在 $x\ge0$ 上
$\log w_T(z_0 x)\gtrsim_{z_0}\min(x^3,x)$，小参数取前三次，大参数取指数主项，紧环用严格正性。以上只在极限律中对非负系数求和。没有在格点给定半径后使用指数矩。

## 选取有间隙的薄层

在第一坐标用宽度趋零的薄层二染，每层向内略缩，使两组在每一步保留正空间间隙。记两组的指示为 $a_j,b_j$。可取确定的一列满足
$$
 \begin{aligned}
       a_j,\ b_j &\ \longrightarrow\ 1/2
                    \quad\text{相对测量区体积的弱星意义},\\
       L(a_j v_B),\ L(b_j v_B)&\ \longrightarrow\ \ell/2,\\
       X_{\gamma,j}=L_\gamma(a_j v_B),\quad
       Y_{\gamma,j}=L_\gamma(b_j v_B)&\ \longrightarrow\ x_\gamma/2
                                         \quad\text{逐个编号}.
 \end{aligned}                                                      \tag{4}
$$
后两行分别指两份量都趋于所写值，在联合律下依概率即可。

具体给分层网格取一份均匀偏移，再独立公平二染。每枚第一坐标投影无原子的有限正测度，在缩边前，给定网格时染色误差的方差至多是总质量乘最大层质量，随层厚趋零。缩边的损失对偏移平均至多是总质量乘相对损失比例，令该比例趋零。对 $v_B$ 乘上述随机时间测度时先固定所有桥和圈，再平均辅助选择。无原子性由[等高控制 (1)](../fock/height.md#同时控制每枚圈)给出。连同可数个稠密体积测试，逐次选取确定分层即得 (4)。弱星收敛也适用于不同空间变量上的任意固定个乘积，先用有限张量积逼近联合的一次可积密度。

对每一步的这两个固定区域，按[跨区二访 (1)](../fock/bicolor.md#要一同记录的二访)增记一份非负余量
$$
            C_j=D_{UV}(a_j v_B\otimes b_j v_B) .
$$
可先给薄层留出进一步的正间隙，以略厚的层作为 $U,V$。该余量包括每个编号均趋小时可能留下的二访。这里沿选定的格距子列进一步取极限，原联合律不动。所需变量可逐 $j$ 增记，不要求跨 $j$ 的联合估计。

定义
$$
 \begin{aligned}
      Q_j(b)&=\tfrac32 \iint a_j(x)v_b(x)b_j(y)v_b(y)
                                                  U(x-y)^2 dx\,dy,\\
      \Delta_j&=4\left\{
              C_j+\sum_{x_\gamma\le1}X_{\gamma,j}Y_{\gamma,j}
                       - Q_j(B)\right\}.
 \end{aligned}                                                      \tag{5}
$$
这里 $U(x-y)$ 指势核。$Q_j$ 是参考侧的跨区二次系数，因间隙为正逐步有限。$\Delta_j$ 有任意固定矩，由跨区二访的界，但还未给出一致性。划分大小圈时用未分区的 $x_\gamma$，故遇到 $x_\gamma=1$ 不会随 $j$ 改组。

## 每一步先扣除整份跨区二次项

写 $D=(\lambda T+\mu\bar T)/2$，允许 $\lambda,\mu$ 为复数，$q_D=\lambda\mu/4$。用
$$
      W(u,v)=\tfrac13\operatorname{tr}\exp(u T+v\bar T)
              =1+uv+O((|u|+|v|)^3).
$$
定义
$$
 \begin{aligned}
       P_{D,j}(z)
          ={}&\exp\{z L((\lambda a_j+\mu b_j)v_B)\}\\
            &\cdot\prod_{x_\gamma>1}
               W(z\lambda X_{\gamma,j},z\mu Y_{\gamma,j})\\
            &\cdot\prod_{x_\gamma\le1}
        \left[e^{-z^2\lambda\mu X_{\gamma,j}Y_{\gamma,j}}\,
               W(z\lambda X_{\gamma,j},z\mu Y_{\gamma,j})\right].
 \end{aligned}
$$
对充分小固定盘，在 $D$ 有界集上一致有
$$
          |P_{D,j}(z)|\le e^{C |z| M},\qquad
                    P_{D,j}\longrightarrow P_D                    \tag{6}
$$
后式逐系数依概率且在各固定阶均值下成立。确实每个小项展开中从三次起步，尾部可由 $\sum x_\gamma^3$ 在小圈上的尾控制。由 (4) 处理有限个编号，注意大于一的圈也只有有限个。每个固定次系数的绝对值由 $1+M$ 的固定幂控制，故可取各固定矩。$P_D$ 的尾部截断同样成立。

在[全系数式 (3)](../fock/bicolor.md#混合的逐阶公式)及[参考行列式 (4)](../fock/bicolor.md#有混合-wick-值时)中取两份参数 $z\lambda,z\mu$，**两侧各乘同一个** $e^{-z^2\lambda\mu Q_j(B)}$。这对保留终点的测度逐阶合法。左侧成为
$$
           \mathbb E_\chi[e^{q_D z^2\Delta_j}P_{D,j}(z)] .         \tag{7}
$$
先仅按期望系数读。右侧保留开链，真空只剩从三次起的圈迹指数，使用矩阵窗
$(\lambda a_j T+\mu b_j\bar T)v_b$。具体在终点 $b$ 上沿一圈积各处矩阵乘积的迹，边取 $U$，长度 $k$ 系数为 $1/(2k)$。开链读第一轴。右侧的绝对级数在某个一致小半径 $z_*>0$ 上至多为 $C e^{Cn}$。事实上用两系数模的最大值 $d_*$，开链按 $R(d_* z_*)$ 支付，圈上用
$$
         3d_*^k\operatorname{tr}(A^k)
           \le 3 d_*^k \|A\|_{\rm op}^{k-3}\operatorname{tr}(A^3).
$$
上述估计在每一 $b$ 上对圈统一成立，随后才在终点积分。由 (1) 即知。对每个固定系数，开链及剩余圈的联合积分有可积密度，故 (4) 给出 (3) 的右端系数。具体先在固定 $b$ 将各个圈和开链取限，开链的绝对上界在 $\chi f$ 下可积，因 $R$ 在小正点有限。两种颜色各取一半，$D$ 为常数阵，故所有圈的积分平移后与 $b$ 无关。

## 中心化余量的两侧

先取 $\lambda=\mu=2$，此时 $q_D=1$。用 (7) 的 $4k$ 次项，$k\ge1$，有
$$
    \frac{\mathbb E_\chi\Delta_j^{2k}}{(2k)!}\le
      C e^{Cn} z_*^{-4k}
          + C_{n,k}\sum_{l<2k}
                            (\mathbb E_\chi\Delta_j^{2k})^{l/(2k)} .
$$
低次项只用 (6) 及 Hölder。故对固定 $n$，$\Delta_j$ 的任意固定矩有一致界。沿子列和 $(\ell,x_\gamma)$ 及 (6) 的所有固定阶系数同时取极限，得到 $\Delta$。可先只取 $\lambda,\mu$ 多项式的各系数，极限因此对所有 $D$ 相同。用高一阶矩去尾，得到 (3) 的全部形式系数。

再在 $\lambda=\mu=2$ 取充分小的固定正 $t$。这时 (7) 可按实际期望使用。确实原[两区公式](../fock/bicolor.md#有混合-wick-值时)有非负系数，$t$ 选到半径内。每个 $j$ 的 $Q_j(B)$ 有界，可以乘入终点权以后逐终点扣除，右侧以刚才的小盘界支付。此处未要求未扣前对 $j$ 一致。对每个样本，
$$
                P_{D,j}(t)\ge e^{-C t^3 M}.
$$
未修正的大圈用 $W(u,v)\ge1$ 于 $u,v\ge0$，小圈取对数，扣去二次项只剩 $C t^3 x_\gamma^3$ 的费用。开链贡献至少为一。因此
$$
          \mathbb E_\chi e^{t^2\Delta_j-C t^3 M}\le C e^{C n}.
$$
结合 $M$ 的小指数矩，以 Cauchy 并取极限即得
$\mathbb E_\chi e^{c(\Delta)_+}\le C e^{Cn}$。

最后取
$$
       \lambda=2+4/\sqrt3,\quad \mu=2-4/\sqrt3,\qquad
       D=\operatorname{diag}(2,-1+2\mathrm i,-1-2\mathrm i).
$$
此时 $q_D=-1/3$，$w_D(x)=(e^{2x}+2e^{-x}\cos(2x))/3$。注意 $\mu<0$，格点上并没有将每枚圈视为正权。在[相反的两个鞍点](saddle.md#命题)中用 $Y=-\Delta/3,\ L=\ell$。其一侧指数矩由上一段及 $M$ 的界给出，偶次系数由 (3) 已得的形式系数及右侧小盘给出，常数 $A$ 在该处可取 $C e^{Cn}$。于是该处 (2) 给 $\mathbb E_\chi e^{c|\Delta|}\le C e^{Cn}$。这证明本页 (2)。由 (6) 的相同界，(3) 左侧在更小固定盘内绝对可积且解析，故形式系数的等式给出 (3)。

整个过程只对 $k\ge3$ 的参考圈迹作细分极限，二次项是先在每一份已分开的布局中扣掉的。既未定义格点二次项的无条件极限，也不须排除某批时间趋零的圈有跨区余量。
