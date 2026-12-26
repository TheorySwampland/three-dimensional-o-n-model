# 四份精确自由边缘的周期态

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。取偶数 $n\ge4$，将 $n\times n$ 周期面按过键中点的两组坐标切口分成四个边长 $n/2$ 的正方形。用[整数层热转移](../../ising-ii/thermal.md) $K_n$，记
$$
 \lambda_n=\|K_n\|,\qquad A_n=K_n/\lambda_n,\qquad
 \delta_n=\log\lambda_n-n^2\mathsf p,\qquad
 \Pi_n=\log\operatorname{Tr}K_n^n-n^3\mathsf p ,
$$
其中 $\mathsf p$ 为无限体积压强。$0\le\delta_n\le\Pi_n/n$，见[周期热迹 (2)](../action/sector.md#整个三维块的比较)。设 $\rho$ 为[真实自由平面](../../ising-ii/plane.md)在一只同样格方形上的量子边缘。

存在周期面上的正规态 $\eta$，满足
$$
 \boxed{\qquad
        \eta|_{Q_j}=\rho\quad(j=1,2,3,4),\qquad
        \operatorname{Tr}\eta A_n\ge e^{-\delta_n}.
 \qquad}                                                            \tag{1}
$$
各格方形按自然平移识别，亦可用坐标反射。可令态在两次过切口的空间反射下不变，并在实角坐标上取实。这里不要求压强余项有界。它适用于整只格方形内的任意联合量子测量。没有给出跨相邻两格方形的自由真空边缘，也不要求 $\eta$ 是周期平移不变态。

特别地，在原格能量 $H_n=-\log A_n$ 上，
$$
 \operatorname{Tr}\eta\mathbf1_{\{H_n>u\}}
            \le \frac{\Pi_n}{n(1-e^{-u})}\qquad(u>0).
$$
对 $\{H_n\le1\}$ 的未归一压缩，期望能量乘 $n$ 至多为 $C\Pi_n$。这一步本身不控制未截断的 $H_n$ 期望。

## 有限个真实转移之间的局域插入

令 $N$ 是 $n$ 的大整数倍，$d=2N/n$。在一只 $n/2$ 方格胞上取任意有界自伴算子 $W$。把它在 $n\times n$ 周期面上的四个反射共轭像之和记为 $W^\square$，每经过一面反射同时对算子取实角坐标中的复共轭。对 $m\ge1$，取 $m$ 个非负实数 $s_j$。记
$$
 \begin{aligned}
    L_N&=\operatorname{Tr}\prod_{j=1}^m(A_N e^{s_j W}),\\
    L_n^\square&=\operatorname{Tr}\prod_{j=1}^m(A_n e^{s_j W^\square}).
 \end{aligned}
$$
则
$$
 \boxed{\quad
 |L_N|\le(\operatorname{Tr} A_N^m)^{1-1/d^2}
     \exp\!\left\{\tfrac m4
           \left(\log\lambda_n-\tfrac{n^2}{N^2}\log\lambda_N\right)\right\}
          (L_n^\square)^{1/4},\qquad L_n^\square\ge0 .
 \quad}                                                             \tag{2}
$$

这是[空间有号棋盘 (7)、(8)](../../ising-iii/tile.md#高次幂迹与横向棋盘)在整个时间柱上的应用。说明这里的量子插入可以占满一格。先在有限单点近似中，把每个 $K_N$ 的输入、输出变量分别保留。两面的层内能量各有半权，面间是通常竖键。算子核只在相邻两步之间的该格上，格外用恒等的指标配对。过空间切口的因子始终只是层内半权的正定 Gram 核。沿一个空间方向读宽 $n/2$ 的板，带插入的一板为任意矩阵，空板为自伴。用 Schatten Hölder，将带插入的一板与其伴随交替铺满，空白部分留下无插入配分的相应幂。第二个空间方向同样做，得无插入配分的 $1-1/d^2$ 次幂乘铺满配分的 $1/d^2$ 次幂。两方向各自的铺满图都由板与其伴随交替组成，故按 Schatten 范数单调性分别降到两个胞，后一因子至多是小周期铺满配分的 $1/4$ 次幂。小周期的同一步上四格算子相互对易，乘积为 $e^{s_j W^\square}$。最后除以 $\lambda_N^m$ 即得 (2)。

连续单点可取实的细分胞投影。按有限代表点作核求积，单点权的平方根分给两端；格胞算子取压缩后再指数化。嵌回原空间时，指数在各压缩空间上一致有界且强收敛。真实正转移由连续核近似得 Hilbert–Schmidt 收敛，其迹由对角积分也收敛，故正转移在迹范数中收敛。具体地先截取极限的有限谱段，迹控制正的尾块，非对角块的迹范数用两对角迹的几何平均上界。于是每个固定有限词通过极限。此处没有要求 $W$ 有非负或连续的积分核。

## 随机化整步数

固定 $a>0$、$T>0$。取强度 $a$ 的 Poisson 过程在 $[0,T]$ 内的事件数 $k$，相邻事件与两端给出 $k+1$ 个间隔 $s_1,\ldots,s_{k+1}$。写
$$
             B_N=W+a(A_N-1).
$$
按有界算子的指数展开，等价于逐次插入 $a A_N$，其余区间用 $W-a$，得到
$$
           \operatorname{Tr}(A_N e^{T B_N})=\mathbb E L_N
                           \quad(m=k+1).
$$
开头的一步保证任意 $k$ 包括零时均为迹类。固定 $N,T$ 时，被积函数绝对值至多为 $\operatorname{Tr} A_N\exp(T\|W\|)$。在 (2) 中用 $\operatorname{Tr} A_N^m\le\operatorname{Tr} A_N$，以及 $\log\lambda_N\ge N^2\mathsf p$。对四次根使用 Jensen，给出
$$
 \operatorname{Tr}(A_N e^{T B_N})
   \le C_N\left(
        e^{\delta_n}\operatorname{Tr}
             \left[A_n e^{T(W^\square+a(e^{\delta_n}A_n-1))}\right]
                                   \right)^{1/4}.                    \tag{3}
$$
的确权 $e^{k\delta_n}$ 只把每一次插入 $a A_n$ 改成 $a e^{\delta_n}A_n$，Poisson 空档因子 $e^{-aT}$ 不变。$C_N$ 不依赖 $T$。因而不需要为分数次的层转移证明空间反射正性。

令 $\Omega_N$ 为 $A_N$ 的顶单位向量。左端至少为
$\langle\Omega_N,e^{T B_N}\Omega_N\rangle
 \ge\exp(T\langle\Omega_N,W\Omega_N\rangle)$。右端用有界自伴生成元的谱上端。先令 $T\to\infty$，再令 $N\to\infty$ 沿所取倍数。周期柱的局部量子边缘趋于真自由平面，由[固定柱的穷竭](../../ising-iii/tile.md#从有限柱到反射空间)和[三层公式](../../ising-ii/plane.md)即可。于是
$$
      4\operatorname{Tr}\rho W
          \le\sup\operatorname{spec}
               [W^\square+a(e^{\delta_n}A_n-1)].                    \tag{4}
$$
$a=0$ 由连续性。证明只用固定 $W$，没有把无限柱上的误差乘正在增长的 $T$。

## 从全部线性试验取得一份态

先把周期面上任一正规态按两次反射共轭平均。第一胞边缘记为 $\zeta$，整态记为 $\xi$。因 $A_n$ 实且反射不变，$\operatorname{Tr}\xi A_n$ 不变，且
$\operatorname{Tr}\xi W^\square=4\operatorname{Tr}\zeta W$。在自伴迹类的实 Banach 空间乘 $\mathbb R$ 中考虑凸集
$$
 \{\,(\zeta,z):\ z\le\operatorname{Tr}\xi A_n,
                              \xi\text{ 为这样的平均态}\,\}.
$$
若 $(\rho,e^{-\delta_n})$ 不在它的闭包，严格分离泛函的第二系数必非负，因为 $z$ 向下无界。第一系数为某个有界自伴算子。调整常数后分离恰与 (4) 矛盾。

取逼近这点的态列，四个格胞的边缘都在迹范数中趋于 $\rho$ 的相应镜像，后者均为自然识别的 $\rho$。每个格胞可用同一固定有限秩投影保留任意接近一的质量，四投影之积的遗漏质量至多为各自遗漏之和。由正性和两对角块的估计，整态列在迹范数中相对紧。因此可取极限，得 (1)。最后用实共轭再平均，得到声称的反射性质。

此处只构造一个周期面的扩张。要把[方环的闭口信息](ring.md#方环只剩闭口)转给周期上的分离读数，还须在同一个扩张中处理跨胞相接的几何。

## 还能取为纯态

(1) 中的 $\eta$ 可取为**纯态**，而且可以要求它是某一坐标半面的规范纯化。对另一坐标也能作此选择，以下不要求同时为两个方向的规范纯化。

按第一坐标切成两根绕周的带。以空间反射、复共轭识别两半空间，跨切口的两个端层分别作实 Gram 分解，即有
$$
                       A_n=\sum_i M_i\otimes\overline{M_i}.
$$
具体地，输入面和输出面的过口键分别有半强度，逐条用[实正定展开](../../ising-ii/thermal.md#周期条带分解)，余下的单侧半层作用和竖键给 $M_i$ 的核。两端均在键中点处分开。可用指数级数逐项展开，在固定 $n$ 时对应的核和绝对收敛，$\sum_i\|M_i\|_{\rm HS}^2<\infty$。这也可由配对后在两个半面的实角变量上取相同输入、相同输出并积分直接得到。

对半面上的态 $D$，设
$$
              f(D)=\sum_i\operatorname{Tr}(\sqrt D\, M_i\sqrt D\,M_i^*) .
$$
这是规范纯化向量 $\sqrt D$ 上 $A_n$ 的期望。对任一双面单位向量，对应 Hilbert–Schmidt 矩阵 $C$，两边缘取同一空间上的代表 $D_1=CC^*,D_2=C^*C$。则
$$
       \langle C,A_n C\rangle\le\tfrac12[f(D_1)+f(D_2)] .
$$
把 $C$ 写成奇异值分解。每个 $M_i$ 的两组矩阵元分别在左、右奇异向量中读取，以两个奇异值之积作权，用 $2\Re(x\bar y)\le|x|^2+|y|^2$ 即得。

$f$ 为凹函数。给出直接理由，在 Hilbert–Schmidt 空间上以 $L_D,R_D$ 表左右乘 $D$。两者为交换的有界正算子，故 $\sqrt{L_D R_D}$ 是满足
$$
                  \begin{pmatrix}L_D&Z\\ Z&R_D\end{pmatrix}\ge0
$$
的自伴 $Z$ 中最大的一个。确实在两对角块各加 $\varepsilon>0$ 后，由 Schur 补，令 $P=L_D+\varepsilon$、$Q=R_D+\varepsilon$，有
$(P^{-1/2} Z P^{-1/2})^2\le P^{-1/2} Q P^{-1/2}$。用正平方根单调性并令 $\varepsilon\downarrow0$ 得上界，取所述最大元时矩阵直接为正。对两个这样的分块矩阵作凸组合，得最大元关于 $D$ 凹。以 $M_i$ 取二次型再相加即得结论。迹范数收敛时平方根在 Hilbert–Schmidt 范数中收敛，故凹性也可用于可数概率分解。

对前面构造的反射不变态作谱分解，合并上两步得
$$
               \operatorname{Tr}\eta A_n\le f(\eta_{\rm left}) .
$$
将 $\eta$ 换为 $\eta_{\rm left}$ 的规范纯化。它的两半面边缘不变，因而四只格方形内的边缘仍精确。实性和另一个坐标的反射不变性由平方根保留。这就证明纯态版本。
