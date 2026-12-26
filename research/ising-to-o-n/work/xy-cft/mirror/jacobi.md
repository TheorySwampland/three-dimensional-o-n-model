# 圆自旋转移的两次平方差

**格点推导，待复核。** 在有限横层上不截断角动量。考察 [Huang，第十七章](https://hexagonmath.org/2612.02399v1) 对数转移证明中的分式，给出适用于圆自旋的 Hilbert–Schmidt 平方恒等式。可将角动量代价与空间相位差的代价进行比较。这里尚无算子范数的局域结论。

## 过一层的中间向量

取有限横图 $\Lambda$，单层空间为 $L^2((S^1)^\Lambda)$，用归一 Haar 测度。令
$$
  T=U V U,\qquad U=e^A,\qquad
  A=\tfrac12\sum_{i\sim j}J_{ij}\cos(\theta_i-\theta_j),\qquad
  V=\bigotimes_i v(N_i),\qquad v(n)=I_{|n|}(\beta)/I_0(\beta).
$$
每条边一次，$N_i=-i\partial_{\theta_i}$，$I_n$ 为修正 Bessel 函数。$\beta>0$，$J_{ij}$ 任意实数。取 Hilbert–Schmidt 空间，以下范数均在此空间计算。$\mathcal T,\mathcal V$ 表示由 $T,V$ 共轭的正自伴算子，在相应矩阵元上乘左右本征值之比。记 $C=\operatorname{ad}A$，$p>0$，$r(x)=(x-1)/(x+1)$。对任意 Hilbert–Schmidt 输入 $B$ 令
$$
  F=r(p\mathcal T)B,\qquad
  L=\cosh(C)B-\sinh(C)F,\qquad
  M=\cosh(C)F-\sinh(C)B.
$$
则
$$
           M=r(p\mathcal V)L,\qquad
           \eta=\sqrt{1-r(p\mathcal V)^2}\,L.                     \tag{1}
$$
第一式由 $(B+F)T=pT(B-F)$ 得到。左、右各乘 $U^{-1}$ 即 $(L+M)V=pV(L-M)$，因而逐角动量矩阵元成立。不必把任意向量放进 $T^{-1}$ 或 $V^{-1}$ 的域。

## 两个局部等式

记 $Z_i=e^{i\theta_i}$，$d_i=\operatorname{ad} N_i$，
$D_i=\operatorname{ad}[N_i,A]$。若 $d_iB$ 有限，则
$$
          \boxed{\ \|d_i F-D_i B\|^2+\|d_i\eta\|^2
                               =\|d_i B-D_i F\|^2.\ }               \tag{2}
$$
另一式按本点的左右角动量差 $k\in\mathbb Z$ 分组。记 $\eta_n^{(k)}$ 为本点矩阵元 $(n,n-k)$，其余点仍作 Hilbert–Schmidt 向量。令
$$
  b_n=\log\frac{v(n)}{v(n+1)},\qquad
  c_n^{(k)}=\cosh\!\left(\frac{b_n-b_{n-k}}2\right).
$$
则
$$
 \boxed{\ \|[Z_i,F]\|^2-\|[Z_i,B]\|^2
  =\sum_{k,n}\left(2c_n^{(k)}
     \Re\langle\eta_n^{(k)},\eta_{n+1}^{(k)}\rangle
                            -2\|\eta_n^{(k)}\|^2\right).\ }         \tag{3}
$$

证明 (2) 时先说明可微性。把 $B,A$ 同时按 $N_i$ 共轭，$\mathcal V$ 不变。由 (1) 得
$$
   (I+r(p\mathcal V)\tanh C)\cosh(C)F
            =(r(p\mathcal V)\cosh C+\sinh C)B.
$$
有限图上 $\|\tanh C\|<1$，可取逆，故 $F,L,M,\eta$ 在该移动下均范数可微。$[d_i,C]=D_i$ 与 $C$ 交换。于是
$$
 \binom{d_iL}{d_iM}
   =\begin{pmatrix}\cosh C&-\sinh C\\-\sinh C&\cosh C\end{pmatrix}
                     \binom{d_iB-D_iF}{d_iF-D_iB}.
$$
矩阵保持两分量的范数平方之差。左边平方差由 (1) 等于 $\|d_i\eta\|^2$。

对 (3) 以 $Z_i^*(\cdot)Z_i-I_{\rm map}$ 作差，与 $C$ 交换。由同一平方差得到所求左边等于 $M$ 的位移差平方减 $L$ 的位移差平方。每个本点矩阵元及其它点的固定左右荷上，写 $r(p\mathcal V)=\tanh u$，则 $(M,L)=(\sinh u,\cosh u)\eta$。相邻两个 $n$ 的 $u$ 差为 $-(b_n-b_{n-k})/2$。展开平方差得到 (3)。绝对收敛也由 $M,L$ 的平方可和得到。

## 三对角型的常数

设 $a=b_0$，$d=\cosh a\ge2$。例如 $0<\beta\le 13/25$ 均适用，因为 $I_1(\beta)/I_0(\beta)\le\beta/2$。则
$$
         \|[Z_i,F]\|^2\le \|[Z_i,B]\|^2+
                    \left(d+\frac{9}{8d}-2\right)\|d_i\eta\|^2 .   \tag{4}
$$
常数没有横层体积或 $p$。以下直接证之。

由 $v$ 偶性，$b_{-n-1}=-b_n$。对 $n\ge0$ 有
$$
        0\le b_{n+1}-b_n\le\log\frac{n+2}{n+1}.
$$
左界用 $I_n$ 的对数凹性。具体地，$I_{|n|}(\beta)$ 是序列 $(\beta/2)^j/j!$（$j\ge0$，负处为零）与其反向序列的卷积。各自 Toeplitz 阵的二阶子式非负，由乘法公式卷积后仍非负。右界用 $n!(2/\beta)^n I_n(\beta)$ 的对数凸性。其幂级数每项对 $n$ 对数凸，和亦然。

只需看 $k\ge1$，负 $k$ 由交换两侧指标等价，$k=0$ 给非正型。以 $J_k$ 记非对角权为 $c_n^{(k)}$ 且对角为零的双向三对角阵。只需上界 $(\|J_k\|-2)/k^2$。使用正权 $u$ 下 $\sup_n(J_k u)_n/u_n$ 的 Schur 界。

* $k=1$ 时仅边 $0$ 用 $d$，其余权至多 $e=3/(2\sqrt2)$。取 $u_n=(e/d)^{\operatorname{dist}(n,\{0,1\})}$ 得 $d+e^2/d$。
* $k=2$ 时连续两边至多 $h=\sqrt2 d$，其余权至多 $g=2/\sqrt3$。取 $t=g/\sqrt{2h^2-g^2}$，两边的公共点取权 $g/(ht)$，两旁取一，再向外以比 $t$ 减小。于是
  $$
      \|J_2\|\le 2h^2/\sqrt{2h^2-g^2}=2d/\sqrt{1-1/(3d^2)} .
  $$
  此量不超过 $4d+9/(2d)-6$，在 $d=2$ 成立且左边导数至多二，右边导数大于二。
* $k=3$ 时中边至多 $2d$，紧邻两边至多 $\sqrt3 d$，其余至多 $5/4$。从中边两端以比 $3/4$ 向外减小，得 $\|J_3\|\le10d/3$。
* $k\ge4$ 时每边至多 $(k+1)d/2$。跨过零的情形用 $b_n\le a+\log(n+1)$ 及算术几何平均，其余用同侧的差界。因此 $(\|J_k\|-2)/k^2\le(5d-2)/16$。

最后两项的商在 $d=2$ 已小于 $d+9/(8d)-2$，且斜率更小。这就证明 (4)。

(2) 的 $D_i F$ 是核上乘法。令 $\phi_i=(\theta_i+\theta'_i)/2$，$\tau_i=(\theta_i-\theta'_i)/2$，则除去常相位后乘子为
$$
           \sum_{j\sim i} J_{ij}\cos(\phi_i-\phi_j)
                                      \sin(\tau_i-\tau_j).
$$
而 $d_i F$ 只取 $\phi_i$ 导数，$[Z_i,F]$ 的乘子模长为 $2|\sin\tau_i|$。这给出在角向势上寻找收缩的形式。真圆自旋的一点恒等算子已不是 Hilbert–Schmidt 算子，不能把未测点为恒等的局部输入直接代入 (2) 后删掉所有源项。即便平方范数收缩成立，仍须解决该输入与低能读数之间的转换。
