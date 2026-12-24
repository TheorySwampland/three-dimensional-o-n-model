# 弱易轴响应和各向同性状态方程

**研究推导，待复核。** 取三维最近邻球面铁磁，任意有限 $N\ge2$，各向同性键强 $\beta$ 在给定正紧区间。写 $p(u,h)$ 为另加齐次项 $uX^2+hX$ 的体压强，
$$
 \begin{aligned}
 P(u)&=p(u,0)-p(0,0)-u/N,
 &m(u)&=\partial_h^+p(u,0),\\
 H(h)&=p(0,h)-p(0,0),
 &M(h)&=H'(h)\qquad (h>0),\\
 I(x)&=\sup_{h\ge0}\{hx-H(h)\},
 &A(h)&=\langle X_0^2-Y_0^2\rangle_{0,h}.
 \end{aligned}
$$
$Y$ 是任一横向坐标。正场各向同性读数使用[周期极限](../../../ising-to-o-n/work/continuity/face.md)。以下 $0<u\le1/2$，$0<h\le1$。

## 两个接触方向

有
$$
 \boxed{\begin{aligned}
   0\le P(u)+I(m(u)) &\le
                    \tfrac{N-1}{N}\,u\,[m(u)^2+C\sqrt u],\\
   \tfrac{N-1}{N}\,u A(h) &\le P(u)+hM(h)-H(h).
 \end{aligned}}                                                       \tag{1}
$$
第一行只在所给的一个 $u$ 上使用易轴磁化，**不需**它关于 $u$ 的单调性或易轴侧的可微假设。特别地，若有任意序列 $u_j\downarrow0$ 满足 $m(u_j)=0$，则
$$
       M(u_j^{11/8})\le C u_j^{1/8}.                                 \tag{2}
$$
若一整个区间 $0<u\le u_0$ 都满足 $m(u)=0$，则有
$$
                M(h)\le C h^{1/11}\qquad (0<h\le u_0^{11/8}).         \tag{3}
$$
反过来，如 $M(h)\le C h^a$，$0<a\le1/5$，则有
$$
     m(u)\le C' u^{a/(1-a)},\qquad P(u)\le C' u^{(1+a)/(1-a)} .       \tag{4}
$$
若只在 $h$ 的一个邻域有前提，放宽常数即可。例如在任一 $m(0)=0$ 的逆温处，可将[稀疏揭示的场指数](../center/thinning.md)代入 (4)。

### 沿外场选择接触点

先取 $h_\ell\downarrow0$，使 $p(u,\cdot)$ 在每个 $h_\ell$ 可微，记其导数 $m_\ell$。此时偶环面的纵向磁化趋于 $m_\ell$，且常数列二阶矩也趋于 $m_\ell^2$。后一项直接用两个场割线夹逼平均磁化的上、下尾，见[保留零频](even.md#保留零频的二点上界)。在每个 $h_\ell$ 取环面子列使单点平方均值有极限 $a_\ell$。由[高斯观测 (2)](noise.md#二次易轴的推论)和横向对称性，
$$
          a_\ell-1/N\le\tfrac{N-1}{N}
                         [m_\ell^2+C\sqrt u] .
$$
任取 $b\ge0$，在有限体积用凸性从 $(u,h_\ell)$ 到 $(0,b)$，送到上述极限，得
$$
          p(0,b)\ge p(u,h_\ell)-u a_\ell+(b-h_\ell)m_\ell.
$$
令 $\ell\to\infty$，$m_\ell\to m(u)$，移项并对 $b$ 取上确界得 (1) 第一行上界。下界来自 $I\ge0$ 及各向同性零场环面的 $X^2$ 平均值 $1/N$。同一凸性从 $(0,h)$ 到 $(u,0)$，用
$\langle X_0^2\rangle_{0,h}-1/N=(N-1)A(h)/N$，即得第二行。

### 取幂

由[条件圆周的整数荷下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，$A(h)\ge M(h)^4$。确实给定除 $X,Y$ 外的坐标，有限图上的角作用是非负耦合和同向场。令 $r_0$ 是投影半径，$c_k$ 为条件单位角的第 $k$ 个谐波，则 $r_0^2 c_2\ge(r_0 c_1)^4$，再用 Jensen 即可。于是 (1) 给
$$
           M(h)^4\le C\,[m(u)^2+\sqrt u+h M(h)/u].
$$
最后一项若至少占右边一半，则 $M(h)\le C(h/u)^{1/3}$。故总有
$$
 \boxed{\qquad M(h)\le C\left(m(u)^{1/2}
                           +u^{1/8}+(h/u)^{1/3}\right).\qquad}       \tag{5}
$$
取 $h=u^{11/8}$ 得 (2)、(3)。同一式还说明若 $M(u^{11/8})\ge K u^{1/8}$，$K$ 足够大，则这个特定 $u$ 上 $m(u)\ge c M(u^{11/8})^2$。

最后若 $M(h)\le C h^a$，则 $H(h)\le C h^{1+a}/(1+a)$。对 $0\le x\le1$ 在 $b=(x/(1+C))^{1/a}$ 上测试 $I(x)$ 得 $I(x)\ge c x^{1+1/a}$。由 (1)，若 $m(u)\ge u^{1/4}$，则
$$
                  c m(u)^{1+1/a}\le C u m(u)^2 .
$$
否则 $m(u)\le u^{a/(1-a)}$ 也成立，因为 $a\le1/5$。两种情形合并再代回 (1)，得 (4)。

(3) 仍需易轴无序这一附加条件，且同[发散点弱场下界](../disorder/average.md)相容。上述比较尚未在单独各向同性无序的假设下给出 (3)，也没有排除易轴无序而各向同性磁化率发散的区间。
