# 任意边界的定量比较与球面得分

在[多分量极限](many-component.md)的设定下，可以给出显式幂次。关键是在普通有限分量模型中就造出一个正定矩阵，它的逆在半正定序下受真实点积核控制。其余项只要满足**对角**方程，非对角的方程不必近似成立。这也避开了先估计所有样本点积的步骤。以下为研究推导，待独立复核。

## 结论

令 $G_0$ 与 $K_b$ 如[单位对角格林核 (1)](many-component.md)。固定有限窗 $A$，取 $N\ge2,\ b=\beta/N\in[0,G_0]$。在含 $A$ 的有限区 $D\subset\mathbb Z^3$ 内要求零场最近邻球面自旋的单点 Gibbs 核，允许任意外自旋及其混合，允许取全格任意 Gibbs 态。各点到 $D^c$ 的最大范数距离记为 $r_i$，$R=\min_{i\in A}r_i$。写
$$
    g_{ij}=\mathbb E[s_i\cdot s_j],\qquad
    q=N^{-1/3}+\sqrt{\frac{\log(2R)}{R}} .
$$
不要求 $g$ 逐项非负，也不要求平移不变、内部不变或可由某类边界逼近。对所有上述律 $\mu$ 同时有
$$
 \boxed{\begin{aligned}
  \max_{i,j\in A}|g_{ij}-K_b(i,j)| &\le C q,\\
  \max_{i\in A}|\mathbb E s_i|^2 &\le C q,\\
  W_2\big(\mu_A,\mathcal N(0,K_b|_A\otimes I_N/N)\big)
                        &\le C_A \sqrt q .
 \end{aligned}}                                                       \tag{1}
$$
$W_2$ 取全部自旋连在一起的欧氏距离。前两行的 $C$ 绝对，最后一行的 $C_A$ 可只依赖点数。高斯律也可换为[共同 Haar 标架律](many-component.md#结论)，此时取 $N\ge |A|$。同一 $D,N,\beta$ 上的任意两律，由三角不等式即可比较。

特别地，当 $\beta=\beta_{\rm ord}(N)$ 或 $\beta_*(N)$ 时，可在 (1) 中用 $K_{G_0}$，即三维无质量格林核除以其原点值。对全格任意两 Gibbs 态，固定内窗的 $W_2$ 直径至多 $C_A N^{-1/6}$。这里没有给出固定 $N$ 的直径为零。

## 一　一个全图矩阵

令 $J$ 是 $D$ 的内边邻接矩阵，置
$$
   B_i=\beta\sum_{j\sim i}s_j,\qquad P_i=I_N-s_i s_i^{\mathsf T},
   \qquad v_i=s_i-\frac{P_i B_i}{N-1}.
$$
$B_i$ 包含外邻。对光滑实函数 $f$ 用单点球面分部积分，得到
$$
     \mathbb E[v_i f]=\frac1{N-1}\mathbb E[P_i\nabla_i f].
 \tag{2}
$$
梯度可用任意光滑欧氏延拓。特别 $\mathbb E v_i=0$，$\mathbb E[v_i\cdot s_j]=\mathbf1_{\{i=j\}}$。令 $F_{ij}=\mathbb E[v_i\cdot v_j]$。再用一次 (2)，得
$$
 \begin{aligned}
 F_{ii}&=1+\frac{\beta}{N-1}\sum_{j\sim i}g_{ij},\\
 F_{ij}&=-\frac{\beta J_{ij}}{(N-1)^2}
             \left(N-2+\mathbb E[(s_i\cdot s_j)^2]\right)
                      \qquad (i\ne j).
 \end{aligned}                                                       \tag{3}
$$
第一式对 $v_i$ 微分，含左因子 $s_i$ 的项被 $P_i$ 消去。第二式用 $\operatorname{tr}(P_iP_j)=N-2+(s_i\cdot s_j)^2$。$F$ 正定，因为 $v_i$ 与 $s_j$ 的交叉 Gram 阵是单位阵。

取固定足够大的绝对常数 $C_0$，$\epsilon=C_0/N$。定义
$$
   M=\operatorname{diag}(\tau_i)-b J,\qquad
   \tau_i=1+b\sum_{j\sim i}g_{ij}+\epsilon,\qquad
   K=M^{-1},\qquad U=g|_D-K .
$$
由 (3)，去掉 $\epsilon$ 的 $M$ 与 $F$ 每行的差的绝对值和至多 $C/N$，利用每点度数至多六及 $b\le G_0$ 即可。因此 $M\succeq F\succ0$。$K$ 逐项非负。将 $s_i$ 视作 $L^2$ 中向量并减去 $V_i=\sum_j K_{ij}v_j$，有
$$
  0\preceq\operatorname{Gram}(s-V)
       =g|_D-2K+K F K\preceq U .
 \tag{4}
$$
故 $U\succeq0$，$u_i=U_{ii}$ 满足
$$
       |\mathbb E s_i|^2\le\mathbb E|s_i-V_i|^2\le u_i,
       \qquad 0<c_0\le t_i:=K_{ii}=1-u_i\le1 .
$$
下界用 $K_{ii}\ge1/\tau_i$ 和 $|\tau_i|\le C$。对全部邻点都在 $D$ 内的 $i$，单由定义便有
$$
 \boxed{\quad
       (MU)_{ii}=\epsilon,\qquad
       \tau_i u_i\le b\sum_{j\sim i}\sqrt{u_i u_j}+\epsilon .
       \quad}                                                        \tag{5}
$$
这里没有把 $V_i$ 当作条件期望。外边界附近的精度对角仍按含外邻的公式定义，不要求 (5)。

## 二　内点较大值必向外增长

用 $B_\ell(i)$ 记最大范数球。在任意子域 $B\subset D$，由 Schur 补，$K|_B$ 精度的非对角元至多为 $-bJ_{ij}$。因而只要 $t_j\ge t$ 于 $B$，由[固定对角的两个单调性](many-component.md#一一个固定对角的比较)，
$$
          K|_B\ \ge\ (b L_B+a)^{-1}\quad\text{逐项},
 \qquad
          \int\frac{dk}{b\lambda(k)+a}=t .                            \tag{6}
$$
$L_B$ 为正格点 Laplace 算子的主子阵，边界不改对角。事实上右侧的对角至多 $t$，由限制随机游走不得离开 $B$ 即得。取 $b=0$ 时 $a=1/t$。反过来在 $D$ 上将 $t_i$ 全部增至一并扩大区域，得 $K_{ij}\le K_b(i,j)$。

在 $c_0/2\le t\le1$ 上，
$$
             c(1-t)^2\le a\le 1/t .
$$
用 $b\le G_0$ 和 $\lambda(k)\asymp |k|^2$，
$$
  1-t\le\int\!\left(\frac1{G_0\lambda(k)}-
                     \frac1{G_0\lambda(k)+a}\right)dk\le C\sqrt a .
$$
在 $B=B_\ell(i)$，右侧格林核与其全格版本的差在第 $i$ 行上满足
$$
 0\le (bL+a)^{-1}_{ij}-(bL_B+a)^{-1}_{ij}
                       \le 6t\,e^{-c\ell\sqrt a}\qquad(j\in B).
 \tag{7}
$$
对 $b>0$，按首次出球处分开最近邻级数，只需估计每步存活率 $6b/(6b+a)$ 的随机游走出球前未死的概率。沿任一有向坐标 $x$ 取 $\exp(c\sqrt a\, x)$，死后取零。由 $2b(\cosh(c\sqrt a)-1)\le a$，这是非负上鞅，沿六向取并即可。$b=0$ 时差为零。

给定大整数 $R$，在到外部至少还有 $R/2$ 的区域内考虑一点 $i$，记 $u=u_i$，只在
$$
       u\ge u_0=C_1\left(N^{-1/3}+\sqrt{\log(2R)/R}\right)
$$
时继续。取 $\ell(u)=\lceil C_2\log(2R)/u\rceil$。固定 $C_2$ 充分大后，$C_1$ 可取得使 $\ell(u)<R/4$。有两种可能。

* 在 $B_{\ell(u)}(i)$ 内有 $j$ 使 $u_j\ge u+c_1u^2$，其中 $c_1>0$ 取为固定小常数。
* 否则以 $t=1-u-c_1u^2\ge c_0/2$ 应用 (6)。用精度乘逆的对角式，(6)、(7) 给
  $$
    \tau_i(1-u)
       =1+b\sum_{j\sim i}K_{ij}
       \ge(6b+a)\,(b L_B+a)^{-1}_{ii}
       \ge (6b+a)(1-u-c_1u^2-6R^{-4}).
  $$
  因 $a\ge c u^2$，先取 $c_1$ 足够小得 $\tau_i\ge6b+c_2u^2$。再取 $C_1$ 充分大使 $\epsilon\le c_2 u^3/2$。由 (5) 必有某个邻点 $j$ 满足 $u_j\ge u+c_3u^3$。事实上若全部邻点均不超过该量，则 $\sqrt{u u_j}\le u+c_3u^3/2$，取足够小的 $c_3$ 就矛盾。

若起点 $r_i\ge R,\ u_i\ge u_0$，持续作以上增长。在 $[v,2v)$ 一段，第一种跳步至多 $C/v$ 次，第二种步至多 $C/v^2$ 次，总距离至多 $C\log(2R)/v^2$。取 $v=2^k u_0$ 求和，至多 $C\log(2R)/u_0^2<R/2$，在此可最后一次增大 $C_1$。故不会在达到不可能的 $u\ge1$ 之前离开允许区域。于是
$$
       u_i\le C\left(N^{-1/3}+\sqrt{\log(2r_i)/r_i}\right) .
 \tag{8}
$$
有限小半径或 $u_0\ge1$ 时直接由 $u_i\le1$ 得到。

## 三　核的比较

对 $i\in A$，在 $B=B_{\lfloor R/2\rfloor}(i)$ 上有 $t_j\ge1-Cq$。$q$ 小时以 $t=1-C' q$ 应用 (6)，其中 $C'$ 略大于 $C$。全格 $K_b$ 与 $(bL+a)^{-1}$ 的差半正定、对角为 $1-t$，故每项之差至多 $C' q$。由 (7) 在 $B$ 中有 $0\le K_b(i,j)-K_{ij}\le Cq$。对 $j$ 在 $B$ 外，$0\le K_{ij}\le K_b(i,j)$，且 $K_b(i,j)\le C/(1+|i-j|)$。最后一条在 $b\ge G_0/2$ 时用无质量格林核，在 $b<G_0/2$ 时 $a_b$ 有固定正下界，用最近邻级数即可。三维无质量上界也可直接把 $\lambda^{-1}$ 作原点附近的光滑二进环带分割，半径 $s$ 的块由体积估计和两次分部积分给 $Cs\min(1,|i-j|^{-2}s^{-2})$，求和即得。$q$ 不小时用一致有界即可。再以 $|U_{ij}|\le\sqrt{u_i u_j}$ 和 (4)、(8) 得 (1) 前两行。

## 四　全自旋的平方输运

写 $X=(s_i)_{i\in A}$，$e=(s_i-V_i)_{i\in A}$。由 (2) 对仅依赖 $X$ 的光滑实测试有
$$
  \mathbb E[X f(X)]=\mathbb E[e f(X)+T\nabla f(X)],\qquad
  T_{ij}=\frac{K_{ij}}{N-1} P_j\quad(i,j\in A).
$$
令 $C=K|_A\otimes I_N/N$，$Y$ 为与自旋独立的 $\mathcal N(0,C)$。在通常欧氏距离下有
$$
    W_2(\mathcal L(X),\mathcal L(Y))
          \le\|e\|_{L^2}+
                 \left(\mathbb E\|(T-C)C^{-1/2}\|_{\rm HS}^2\right)^{1/2}.
 \tag{9}
$$
为见此，取 $X_s=\sqrt{s}X+\sqrt{1-s}Y$，将其速度投影到当前位置。由上述等式与高斯分部积分，
$$
  \mathbb E[\dot X_s\mid X_s]
     =\mathbb E\left[\left.
           \frac{e}{2\sqrt s}+
           \frac{(T-C)C^{-1}Y}{2\sqrt{1-s}}\right|X_s\right] .
$$
左侧为输运 $\mathcal L(X_s)$ 的速度场。在 $(0,1)$ 的紧子区间，给定 $X_s=x$ 的 $X$ 边缘由有界支撑律乘平移高斯密度归一化，故左侧作为 $x$ 的函数光滑、至多线性增长且导数有界。具体地，条件均值的导数是条件协方差乘固定矩阵。对光滑测试求导给连续性方程，沿此速度场的常微分方程流即得到该段两端的耦合，可将任一终点测试沿流反向移回验证。用条件期望的 $L^2$ 收缩、Minkowski 和两端的均方连续性，积分得 (9)。

$\|e\|_{L^2}^2\le C|A|q$，且 $K|_A\succeq c I$，因为 $M$ 算子范数有绝对上界。逐个块用
$\|P_j/(N-1)-I_N/N\|_{\rm HS}^2=1/[N(N-1)]$，得 (9) 右端第二项至多 $C|A|/\sqrt N$。将高斯协方差中的 $K|_A$ 改为 $K_b|_A$，用相同标准高斯及第三节的逐项估计，只多付 $C_A q$。这里两个空间核均有绝对正谱下界，平方根差的 Hilbert–Schmidt 范数至多是核差的常数倍，将两个平方根分别选作左、右本征基即可。这就证明 (1)。

若要共同转动的单位向量，令 $W$ 是 $N\times |A|$ 个独立 $\mathcal N(0,1/N)$ 所成的矩阵。在 $N\ge |A|$ 时取 $B=W(W^\mathsf T W)^{-1/2}$。$B$ 是 Haar 标架，且
$$
        \mathbb E\|W-B\|_{\rm HS}^2
            \le\mathbb E\|W^\mathsf T W-I\|_{\rm HS}^2
            =|A|(|A|+1)/N .
$$
将 $W,B$ 右乘同一 $(K_b|_A)^{1/2}$ 即可。

在两个端点，由[周期端点不可和](endpoint.md)、[固定单点的窗口 (1)](../phase-diagram/window.md)和[红外上界](../ising-ii/random.md)有 $G_0-C/\sqrt N\le b\le G_0$。对 $N$ 充分大，$K_b$ 与 $K_{G_0}$ 的逐项差至多 $C/\sqrt N$，因为 $(bL)^{-1}-K_b$ 半正定且对角为 $G_0/b-1$，而 $(bL)^{-1}$ 为 $K_{G_0}$ 的常数倍。有限个小 $N$ 可增大常数。

以上幂次来自 (5) 的 $O(1/N)$ 余项和最坏情况下的内点传播。未将该余项替换成随边界影响一起消失的量，也未证明幂次最优。
