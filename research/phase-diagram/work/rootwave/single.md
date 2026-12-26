# 单开迹两个端点的实际时间差

研究推导，待复核。三维最近邻单位球面，任意有限 $N\ge2$，严格零场。取偶边长 $L$ 的立方环面，$V=L^3$，$G_L(x)=\langle s_0\cdot s_x\rangle$，$\chi_L=\sum_xG_L(x)$。以下只比较**一条开迹**，不取增长荷数，不改真空相互作用。

## 端点分布

在零场配分的积分中插入 $|\sum_x s_x|^2=\sum_{x,y}s_x\cdot s_y$，按[无色闭圈与开迹](../../../ising-to-o-n/work/phase-diagram/loop.md)展开并归一。记 $\mathbb E_*$ 为所得概率，$X,Y$ 是两个有序端点，$T$ 为全图普通边副本总数。每个正权配置恰有一条接合两端的标记开迹，允许零步。定义
$$
 \begin{aligned}
        J&=Y_1-X_1\pmod L,\qquad
        p_j=L\,\Pr_*(J=j)=\frac L{\chi_L}\sum_{x:x_1=j}G_L(x),\\
        d_n&=\mathbb E_*\cos(2\pi n J/L)
                    =\frac{\widehat G_L(2\pi n e_1/L)}{\chi_L},\\
        D&=\partial_\beta,\qquad
        c_\rho=\frac{N-1}{\rho}.
 \end{aligned}
$$
$d_0=1$，$d_n$ 按频率周期解释。对任意 $\beta>0$，
$$
  \boxed{\begin{aligned}
   \beta D\log d_1
       &=\operatorname{Cov}_*(T,\cos(2\pi J/L))/d_1,\\
   \beta D\log(p_i/p_j)
       &=\mathbb E_*[T\mid J=i]-\mathbb E_*[T\mid J=j].
 \end{aligned}}                                                     \tag{1}
$$
第二行仅指两个条件期望之差。两式都是正系数配分级数的有限图求导，因每项的温度幂正是 $T$。分母严格正，$p_j$ 可固定一条有限路径，$d_1>0$ 则见下节。

## 同层端点与对面端点

记 $K=\mathbb E W^2$ 为一根时间绕数的真空方差，$R_L=p_{L/2}/p_0$。在任意偶周期盒，
$$
   \boxed{\qquad
          0<R_L<1,\qquad
          1-R_L\ge c_N d_1\ge \frac{c_N'}{1+K}.
       \qquad}                                                      \tag{2}
$$
事实上由时间转移 $1=d_0\ge d_1\ge\cdots\ge d_{L/2}\ge0$，而 $d_1$ 有[最低频下界 (2)](spread.md#反集中与最低格频)。由 Fourier 反演，$p_0-p_{L/2}=2\sum_{n\ {\rm 奇}}d_n$，$p_0=1+\sum_{n\ne0}d_n$。正频率中每个非零偶指标都可配给前一个奇指标，负频率同理，端点频率只计一次。因而奇指标的和控制全部非零指标的和，得 (2)。

在有序集内紧区间，沿全部偶边长，对所有 $j$ 一致地有某个 $\eta>0$ 使
$$
  \boxed{\begin{aligned}
            L(p_j-1)
              &=\frac{c_\rho}{2}
                 \left((j/L)^2-j/L+1/6\right)+O(L^{-\eta}),
                          &&0\le j<L,\\
            L d_1&=\frac{c_\rho}{4\pi^2}+O(L^{-\eta}),&
            L(1-R_L)&=\frac{c_\rho}8+O(L^{-\eta}).
 \end{aligned}}                                                     \tag{3}
$$
特别若 $\alpha$ 有序而 $\gamma>\alpha$ 零磁化，用 (1)–(3) 只要两份正的单迹测度就有
$$
 \boxed{\quad
    L\int_\alpha^\gamma
          \big(\mathbb E_*[T\mid J=L/2]-\mathbb E_*[T\mid J=0]\big)
                                      \frac{d\beta}\beta
          \le C_\alpha-\frac{c_N L}{1+K(\gamma)}
                   \longrightarrow-\infty .
       \quad}                                                       \tag{4}
$$
这里直接用 $\log R_L(\gamma)\le R_L(\gamma)-1$，且 $K(\gamma)=o(L)$，不需要在端点估算 $p_0$ 本身。类似地对 (1) 首行积分，$\int_\alpha^\gamma D\log d_1\ge\log[L/(1+K(\gamma))]-C_\alpha$。两者均未假定中间的发散集或有序集连通。

## 端点密度的温度导数

沿二次幂边长，(3) 的 $L d_1$ 式可以取任意固定阶实际温度导数。首行在 $\epsilon L\le j\le(1-\epsilon)L$ 内也可取任意固定阶实际温度导数，$\epsilon>0$ 固定，允许按阶数缩小 $\eta$。特别在所有有序温度，若 $i/L\to s,\ j/L\to t$，$s,t\in(0,1)$，置 $B_2(x)=x^2-x+1/6$，则
$$
  \boxed{\begin{aligned}
       \frac{\operatorname{Cov}_*(T,\cos(2\pi J/L))}{d_1}
                              &\to-\beta D\log\rho,\\
      L\big(\mathbb E_*[T\mid J=i]-\mathbb E_*[T\mid J=j]\big)
                         &\to \frac{\beta(N-1)}{2\rho^2}
                                    [B_2(t)-B_2(s)]D\rho.
 \end{aligned}}                                                     \tag{5}
$$
例如 $s=1/2,\ t=1/4$ 时第二行的系数为 $\beta(N-1)/(32\rho^2)$，两个端点条件都强制开迹跨越宏观距离。上述证明不把逐温度收敛扩展到同层 $J=0$，该处只在 (4) 取积分。

## 低频与高频的分别处理

先在所有偶宽上写 $g_n=L d_n$，$n$ 取 $-L/2<n\le L/2$。在上述有序紧区间，
$$
         0\le g_n\le C/n^2\quad(n\ne0),\qquad
         g_n=\frac{c_\rho}{4\pi^2 n^2}+O(L^{-\eta_0})
                                         \quad(0<|n|\le L/2).        \tag{6}
$$
前式由周期红外界及 $\chi_L/V=m^2+O(L^{-1})$。为见统一误差，在 $h_-=L^{-2-\theta}$ 用[全偶宽度的场估计](../doubling/even.md#逐项传递场估计)，[固定长宽比的 (3)](../doubling/shape.md#固定长宽比的场估计)给每个横轴的谱除以 $L^2$ 后是
$$
         \frac{m^2/\rho}{4\pi^2 n^2+m L^{-\theta}/\rho}
                                +O(L^{-2/3+C\theta+\epsilon'}),
$$
纵轴项至多 $C L^{-1+2\theta}$。先对全部分量求和得到旋转不变量，再撤场。相应的格频平方除以 $L^2$ 在两律均有统一二阶矩，因[非零频高斯支配 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)。旋转不变量总变差为 $O(L^{-\theta})$，用[降回零场的模长改权](../thermal/flat.md#从小场降回零场)及[全偶宽度矩输入](pair.md#全偶宽度的矩输入)即可。故选 $\theta>0$ 固定充分小，得某个 $\eta_0>0$。把 (6) 的误差与 $C/n^2$ 取小求和，按
$$
       \sum_{n\ne0}\frac{e^{2\pi\mathrm i n x}}{4\pi^2 n^2}
                             =\tfrac12 B_2(x),\qquad 0\le x\le1
$$
即得 (3)。

取二次幂宽度及固定阶 $k$。存在 $a>0$ 使 $0<|n|\le L^a$ 上，(6) 次式经 $k$ 次 $D$ 后仍有统一幂次误差。所需的变温粗界是[固定模式插入 (3)](packet.md#每个保留模式的整盒复振幅)证明中 $t=0$ 的情形。具体地，按目标高阶导数先选[格频积分](quadrature.md#加上任意固定数目的高频标记)允许的 $\delta>0$，再取 $a<\delta$。每个 $|n|\le L^a$ 的实谐波均在该文低频表内。插入源 $vY_n$ 后只用到该表的总系数绝对和界、$\sigma_n\le C$ 和非零频正交，均与 $n$ 无关。若在该文两枚低频腿的估计中遇到高频乘子，仍要求腿所在频率的指标模至少 $c L^\delta$，新增的 $|n|\le L^a$ 腿不会造成这项。因此该文的真实温度导数任意小幂界对所需频率一致。用 (6) 的零阶误差与足够高阶粗界作实插值即可。需要时进一步缩小 $a$，令这些低频误差的和仍为负幂。

最后在 $j/L$ 离开零和一的区间上消去剩余频率。说明差分费用。将单层自旋平均的二点按正转移本征值 $\lambda_i,\lambda_l$ 展开，$n\ne0$ 时每个非等值对给
$$
             \frac{c_{il}}{(\lambda_i-\lambda_l)^2
                                +4\lambda_i\lambda_l\sin^2(\pi n/L)}
                    ,\qquad c_{il}\ge0
$$
的形式，$c_{il}$ 不依赖 $n$。等值对仅贡献零频。对任意固定 $m$，记 $\Delta$ 为指标差分，令 $|n|_L$ 为距 $L\mathbb Z$ 的距离。由每个分式的逐阶导界及 (6)，
$$
              |\Delta^m g_n|\le C_m |n|_L^{-2-m}
                                    \quad (|n|_L>2m).
$$
事实上在区间 $[n,n+m]$，分母与起点处可比，每次微分至多多付 $C_m/|n|_L$，适用于过半周期处。先对有限个非负分式求和再取极限即可。对 $\Delta^m g_n$ 作 $k$ 阶温度导数，仍有
$$
          |D^k\Delta^m g_n|\le C_{k,m} L^{C_k}
                                   |n|_L^{-(2+m)/2},               \tag{7}
$$
其中 $C_k$ 不依赖 $m$。确实 $D^{2k}g_n$ 的粗界是固定体积幂，因 $|U|\le 3V$，原始格频读数模至多 $V$，$\chi_L\gtrsim V$。差分时只多 $2^m$。在稍大有序紧区间作 $2k$ 阶实插值便得 (7)，$k=0$ 用原界即可。为用于乘积差分，下述等价做法更便捷。

以光滑周期截断去掉 $|n|_L\le L^a/3$，在 $|n|_L\ge 2 L^a/3$ 等于一。先对截断后的 $g_n$ 作 $m$ 阶差分，零阶温度下的上界为 $C_m |n|_L^{-2-m}$，由乘积差分和截断处 $m'$ 次差分至多 $C_{m'} L^{-am'}$ 可见。再以同一插值取温度导数，得 (7)。对 Fourier 和按 $n$ 分部 $m$ 次只付 $|1-e^{2\pi\mathrm i j/L}|^{-m}$，因 $j/L$ 在指定区间内，取 $m$ 足够大可把尾部压至任意负幂。主项序列的尾部直接按 $n^{-2}$ 求和。这样得到所称逐温度估计和 (5)。
