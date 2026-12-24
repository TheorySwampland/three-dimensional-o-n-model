# 两块方向的荷分配矩阵

研究推导，待复核。沿用[两块角变换](polar.md)，但这次允许两个模型的参数不同，其中一块有任意相位。对任意长的荷表，同时比较全部拆分方式。应用见[三、四分量的外场方向限制](wedge.md)。

## 两份图

取 $N=3,4$。写单位自旋为 $(z,w)$，$z$ 是二维块的复坐标，$w$ 在三分量中为实，在四分量中为复。记 $v^{[+]}=v,v^{[-]}=\bar v$，对实坐标两者相同。取两份独立自旋 $s,t$，有限图上的作用各为若干项
$$
          \Re\big(J_{ij}v_i\overline{v_j}\big),
                  \qquad \Re(h_i v_i)
$$
之和，每项只用一个块。每条边任取一个方向，两模型一致。下文称 $z$ 的主副本为 $s$，$w$ 的主副本为 $t$。逐项要求主副本的系数是非负实数，至少为另一副本对应系数的模。允许零系数。实坐标只用实系数。

任取一列槽，各槽指定一个点和一个块，允许重复。给每个槽分配符号 $\sigma_k,\tau_k\in\{+,-\}$。在第 $k$ 槽取 $v_{i_k}^{[\sigma_k]}$，若 $\sigma_k=\tau_k$ 就用该块的主副本，否则用另一副本。记这些量的乘积为 $H(\sigma,\tau)$。

**结论。** 对全部符号表组成的矩阵，
$$
              \boxed{\qquad
                    K_{\sigma\tau}=\langle H(\sigma,\tau)\rangle_{s,t},
                          \qquad K\succeq0 .
                       \qquad}                                      \tag{1}
$$
将两份配分乘回，且每对相应作用同时乘一个变量，所得矩阵的每个 Taylor 系数都半正定。允许加上任意多对符合 (1) 的边或场作用。实系数相同并且各向同性时，这也适用于每条普通边的两个块先取和再定总次数。

## 角变量证明

用两套独立的长短角 $\theta=\phi+\psi,\ \theta'=\phi-\psi$ 参数化 $s,t$，在两角的乘积 Haar 律上按[两块长度的先验](polar.md#两个低维块)重权。置
$$
 a=\cos\phi\cos\psi,\qquad b=\sin\phi\sin\psi,\qquad
 c=\sin\phi\cos\psi,\qquad d=\cos\phi\sin\psi .
$$
每点 $a,b,c,d$ 的任意单项式积分非负。事实上权只依赖两角正弦和余弦的平方，任一幂为奇时对应积分消失。

对每个二维块另取独立均匀圆角 $\alpha,\delta$，以 $\alpha+\delta$ 给主副本的方向，$\alpha-\delta$ 给另一副本。二者独立均匀。于是一个槽实际插入的量为
$$
       (l+\sigma\tau r)\,e^{\mathrm i\sigma\alpha+\mathrm i\tau\delta},
          \qquad (l,r)=(c,d)\text{ 或 }(a,b) ,                       \tag{2}
$$
依次对应 $z,w$。确实 $\sin\theta=c+d,\sin\theta'=c-d$，而 $\cos\theta'=a+b,\cos\theta=a-b$。实 $w$ 时用长短角的余弦本身带符号，式中略去指数因子。该参数化仍给出三维均匀球面，因为 $\cos\theta$ 均匀于 $[-1,1]$，给定它时另一块方向独立均匀。

暂时取独立先验。对所有槽将 (2) 展开，选择第二项的槽集记作 $D$。每组选择给出非负长短角积分，乘以实向量
$$
   q_D(\sigma)=\prod_{k\in D}\sigma_k
       \prod_{i,v\text{ 二维}}\mathbf1_{\{\sum_{k:\ (i_k,v_k)=(i,v)}\sigma_k=0\}}
$$
的外积 $q_D(\sigma)q_D(\tau)$。故 (1) 对任意槽表成立。

为插入一对场作用，新增一个槽，按其行列符号 $(\rho,\omega)$ 收缩系数矩阵
$$
                     \tfrac12\begin{pmatrix}h&h'\\\bar h'&h\end{pmatrix},
$$
这里 $h$ 为主副本的实场，$h'$ 属另一份。两项对角给主副本，两项非对角给另一份。矩阵半正定。对边作用用两个新槽 $(i,v),(j,v)$，把这个矩阵放到行 $(\rho,-\rho)$、列 $(\omega,-\omega)$ 的位置，其余填零，场系数换成边系数即可。多对作用用张积。半正定矩阵在新增行列符号上与另一半正定矩阵逐项收缩后仍半正定，可将两者各拆成秩一外积验证。这给出每组固定次数的结论。绝对收敛求和并除以配分得到 (1)。

## 单块上界和两块比较

只用 $z$ 槽时取两行列 $\sigma,-\sigma$，对角相同，非对角来自 $t$，所以
$$
              \left|\left\langle\prod_k z_{i_k}^{[\sigma_k]}\right\rangle_t\right|
                  \le \left\langle\prod_k z_{i_k}^{[\sigma_k]}\right\rangle_s .
                                                                         \tag{3}
$$
对 $w$ 交换 $s,t$，同样成立。混用两块时，记 $F,H$ 各为一块的复单项式，依次属 $z,w$。有
$$
   |\langle FH\rangle_t|\le\langle F\rangle_s\langle H\rangle_t,
          \qquad
   |\langle FH\rangle_s|\le\langle F\rangle_s\langle H\rangle_t .
$$
只将一块的全部行符号反号再取二阶子式即得。这里的两份主块单项式各自期望非负。比如在 $s$ 的 $w$ 作用可能含任意相位时，给定两块长度后 $z$ 方向图仍有非负实系数的 Fourier 展开。这点也可由对角槽及另一块取空直接得到。

## 三个点积配对的同时限制

现在两图相同，取各向同性零场铁磁。对允许重复的四个点，三个配对依次记为 $1=ab|cd,2=ac|bd,3=ad|bc$。对配对 $j=il|mn$ 记
$$
 U_j=N^2\langle s_i^1s_l^1s_m^2s_n^2\rangle,\qquad
 G_j=\langle s_i\cdot s_l\rangle\langle s_m\cdot s_n\rangle .
$$
取四个 $z$ 槽，每个配对的第一对给正号，第二对给负号。由 (1) 得
$$
            \boxed{\quad
               \begin{pmatrix}
               U_2+U_3&G_3&G_2\\
               G_3&U_1+U_3&G_1\\
               G_2&G_1&U_1+U_2
               \end{pmatrix}\succeq0.
                 \quad}                                               \tag{4}
$$
事实上单副本四阶矩是三个配对张量之和，系数为 $U_j/N^2$。可先按坐标反号及置换检查只剩两两相同或四个全同，再在前两个坐标间作 $\pi/4$ 转角核对四个全同的项。复向量 $(1,\mathrm i)$ 自身的双线性内积为零，与共轭的内积为二，故对角取剩余两配对之和乘 $4/N^2$。非对角取相同号位和异号位各一个二点，正好给剩余的 $G_j$ 乘同一个因子。

例如令 $D=U_2+U_3>0$，用后两行之差和第一行比较，得
$$
  \operatorname{Cov}(C_{ab},C_{cd})=
        U_1+\frac{D}{N}-G_1
      \ \ge\ \frac{(G_2-G_3)^2}{2D}
                 -\big(\tfrac12-\tfrac1N\big)D .
$$
$D=0$ 时直接读 (4)，右端可取零。反差足够大时这个下界有非负号。仅用 (4) 不能保证任意两键正关联，代数上取 $U_1=0,U_2=U_3=G_1=G_2=G_3=1$ 就满足该矩阵条件，却会给出负的右侧点积协方差。这里只说矩阵约束，未声称这些数值能由自旋图实现。
