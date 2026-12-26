# 对同一真层作两次预测

**条件推导，待复核。** 三维零场自由 XY 在 $\beta_\chi$。用[几何窗的式 (1)](packet.md#三个有界量) $P(s),D(s),T(s)$。这里将第二个重合 $D(s)$ 也实现为**同一个真平面**对过去一枚磁线性读数的预测方差。两枚过去窗的系数都由原格二点确定，平方范数都是一。只要其预测方差之差在一个方向上近乎不变号，就可确定二点尺度律。现未证明这一方向的控制。

## 一个正交矩阵

写
$$
       S(e^{i\omega})=A(e^{i\omega})/A(e^{-i\omega}),\qquad
                  s_n=\widehat S(n)\in\mathbb R .
$$
在实 $\ell^2(\{0,1,\ldots\})$ 上取
$$
      H_{ij}=C_{i+j},\qquad
      K_{ij}=s_{-i-j-1},\qquad B_{ij}=-s_{i-j}.
$$
则
$$
          \mathcal U=\begin{pmatrix}H&B\\ B^*&-K\end{pmatrix}
                       \quad\text{为自伴正交矩阵}.                    \tag{1}
$$
确实在所有增量的实闭线性空间上，$\epsilon_j^+$ 与 $\epsilon_j^-$，$j\in\mathbb Z$，分别构成正交基。正交性见[白化式 (2)](current.md#平面的白化与两个正列)，完备性也由原增量用 $A$ 卷回得到。按[跨两个方向的公式 (4)](packet.md#按频率求和)，矩阵的行依次为 $\epsilon^-_{-i},\epsilon^-_{i+1}$，列依次为 $\epsilon_j^+,\epsilon_{-j-1}^+$，条目正是两基的内积。

$H,K$ 都是正压缩，没有特征值一。先看 $H$。它是 [正矩的 Hankel 矩阵](plane.md#从真层回到一维方程)，$v_i>0$ 使 $Hv=v$ 逐坐标成立。$v\notin\ell^2$，因为 $\sum_{j\le n}v_j\asymp\sqrt{X_n}\gtrsim n^{2/3}$。因此对任意实 $x\in\ell^2$，
$$
       \|x\|^2-\langle x,Hx\rangle
         =\tfrac12\sum_{i,j} C_{i+j}v_i v_j
                                  (x_i/v_i-x_j/v_j)^2
$$
只在 $x=0$ 取零。这里 $C_n>0$，因其正测度在 $(0,1)$ 有质量，否则递推不可能给出上述 $v$。右侧展开由正项及绝对可和的交叉项合法。

对 $K$，按[非正频率系数](packet.md#按频率求和)，$s_{-n}=\int t^n A(t)d\tau(t)$，$u_n=\int t^n d\tau(t)$，$n\ge0$。它递减且严格递减，因为 $U$ 不是常数而 $u_n\to0$。故 $K$ 半正定，并逐项严格小于矩阵 $K^0_{ij}=s_{-i-j}$。后者也是压缩，因其负值为 $\epsilon^-_{i+1},\epsilon^+_{-j}$ 的交叉内积。对非零 $x$ 即得 $\langle x,Kx\rangle\le\langle |x|,K|x|\rangle<\|x\|^2$。

由 (1)，
$$
      BB^*=1-H^2,\qquad B^*B=1-K^2,\qquad HB=BK .
$$
故 $B$ 的极分解 $B=V\sqrt{1-K^2}$ 中 $V$ 正交满射，而且
$$
                               HV=VK .                               \tag{2}
$$
无须假定两压缩的范数严格小于一。若只需有限二点表的逼近，可先用 $B(B^*B+\epsilon)^{-1/2}$ 强逼近 $V$，对固定 $\epsilon>0$ 用多项式一致逼近逆平方根，再逐个有限因子取坐标截断的强极限。

## 相同的观测面

对单位列 $x\in\ell^2$ 置
$$
          F(x)=\sum_{j\ge0}x_j\epsilon^-_{-j},\qquad
          p(x)=\|\mathbb E[F(x)\mid\mathcal F_0]\|_2^2 .
$$
只在有限横截面与有限和上作真实条件期望，沿[真层判据](plane.md#读数)的极限次序取值。整层 Markov 性及反射给 $p(x)=\langle x,Hx\rangle$。所以对 $r=\tanh(s/2)$，$x_{s,j}=\sqrt{1-r^2}\,r^j$，
$$
              \boxed{\quad P(s)=p(x_s),\qquad D(s)=p(Vx_s).\quad}    \tag{3}
$$
第二式由 (2) 和 $D(s)=\langle x_s,Kx_s\rangle$。特别地，第二个窗预先取定，不使用预测过的样本调整系数。

### 从一个方向的符号到全列

记 $d(s)=p(Vx_s)-p(x_s)$。固定 $\epsilon\in\{1,-1\}$，考虑以下两种单侧上界。

1. 若 $\int_0^\infty [\epsilon d(s)]_+ds<\infty$，则有[全格距二点正规变化及无接触纯幂](plane.md#读数)。特别只要 $d(s)$ 在某时刻后不变号就够。
2. 若仅有 $\liminf_{L\to\infty} L^{-1}\int_0^L[\epsilon d(s)]_+ds=0$，则有一份非高斯双向复返样本具有纯幂二点。

证明只需 $T'(s)=d(s)/2$，$|T|\le1$，以及[Poisson 公式 (5)](packet.md#按频率求和)的换元
$$
   T(s)=\int_\mathbb R\frac{\cos\Theta(s-t)}{\pi\cosh t}dt,\qquad
        \Theta(u)=\vartheta(2\arctan e^{-u})\in[0,\pi].
$$
在第一种情形，$T$ 有有限总变差，故有极限。取 $s_j\to\infty$ 使 $\Theta(s_j+\cdot)$ 在紧段一致收敛，则其极限余弦被上述核卷成常数。核的 Fourier 变换为 $1/\cosh(\pi\xi/2)$，处处严格正。在每个紧频段除去它，得极限余弦即该常数本身。余弦在 $[0,\pi]$ 单射，所以所有平移极限都是同一常数。按[平坦相位恢复](trace.md#识别相位的平坦极限)得结论。

第二种情形沿给定前缀 $|T'|$ 的均值也趋零，因 $T$ 有界。在[对数前缀平移表](trace.md#识别相位的平坦极限)加入 $\Theta$ 的平移，每个固定紧段上的 $T$ 振幅由该段导数绝对积分控制，故几乎每份极限在所有有限段上的 $T$ 都恒定。上述 Fourier 论证逐份给出纯幂，指数可依样本而变。按[每个前缀的正频率](../../non-gaussianity/recurrence/window.md)取非高斯严格指数样本即可。

事实上，$T(s)$ 本身有极限就已足够得到首项结论。反向由全列纯幂、[相位极限](packet.md#从单尺度到极限)及有界收敛，$T(s)\to\cos(\pi(1-p/2))$。单侧可积是为逼近这一条件而列出的充分条件。
