# 齐次弱场的零动量与支撑斜率

取三维最近邻单位球面铁磁。记 $X=e\cdot s$，$Y$ 是垂直于 $e$ 的任一坐标。对 $b>0,h>0$，写 $\mu_{b,h}$ 为逆温度 $b$、外场 $hX$ 下的[唯一平移不变 Gibbs 态](../continuity/face.md)，并写
$$
 m=m(b,h)=\mu_{b,h}(X_0),\quad
 K(x)=\mu_{b,h}(Y_0Y_x),\quad
 C_P(x)=\operatorname{Cov}_{b,h}(P_0,P_x),\quad
 \chi_P(b,h)=\sum_x C_P(x).
$$
$P$ 可为单个 $X$，也可为下文满足支配的单点实多项式。这里 $P_x=P(s_x)$。

## 横向二点的二阶空间矩

对任意 $N\ge2$ 有
$$
 \boxed{\qquad h\sum_x K(x)=m,\qquad
 h^2\sum_x |x|^2 K(x)\le C b .\qquad}                           \tag{1}
$$
同样的界在偶周期立方体中成立，距离取最短代表。证明先在此有限图上进行。$K\ge0$ 逐项，见[横向符号表示](../os/vector/branch.md#一轴向有限图极限的纯性)。令 $D_i$ 为 $X_i'=-Y_i,Y_i'=X_i$ 的单点旋转。用角速度 $f_i$ 同时旋转并对 $Y_j$ 分部积分。对常角速度得到第一式。一般实角速度的对数密度导数的二阶矩由再次分部积分给出
$$
 b\sum_{i\sim j}(f_i-f_j)^2\mu(X_iX_j+Y_iY_j)+hm\sum_i f_i^2
 \le b\langle f,Lf\rangle+hm\sum_i f_i^2 .
$$
将此导数与 $\sum f_iY_i$ 配对，绝对值为 $m\sum_i f_i^2$。当 $m>0$ 时，对离散 Fourier 模取 Cauchy–Schwarz，使用实部和虚部或各自的实特征向量，得到
$$
 \widehat K(p)\ge\frac{m^2}{b\widehat L(p)+hm},\qquad
 h\sum_x K(x)(1-\cos(p\cdot x))\le \frac b h\widehat L(p).
$$
若 $m=0$，后一式由行和直接成立。取边长 $M$ 的三个基频 $p=2\pi e_j/M$，$1-\cos(2\pi x_j/M)\ge8x_j^2/M^2$，即得 (1)。由正场唯一性，周期律在固定 $b,h$ 时局部收敛。二阶空间矩给尾部一致可忽略，故行和等式也能传给无限格。

## 从零长波到零动量

设 $b_n\to\beta\in(0,\infty)$，$h_n\downarrow0$，正场态沿该列局部收敛到 $\eta$。该态是平移遍历、非负同轴场可逼近的零场 Gibbs 态。确实，为每个 $n$ 在固定参数下取充分大的偶周期格，使局部律逼近到精度趋零且体积乘 $h_n$ 趋于无穷。由[周期块方差与轴向纯性](../os/vector/trade.md#给定能量的纯态实现)的同一证明，极限的空间平均磁化向量是确定的，因而尾平凡。这里不要求 $b_n-\beta$ 与 $h_n$ 的比值有界。

若沿此列有统一逐点界
$$
 |C_{P,n}(x)|\le c_P K_n(x)
$$
且 $P$ 在 $\eta$ 中的[中心化长波振幅](polynomial.md#联合长波极限)为零，则
$$
 \boxed{\qquad h_n\sum_x |C_{P,n}(x)|\longrightarrow 0 .\qquad}     \tag{2}
$$
若 $\eta(X_0)=0$，不用振幅条件，(1) 已足够。

首先零振幅蕴含轴向 $r C_{P,\eta}(r e_1)\to0$。对正轴 $r$ 和横移 $z$，由[联合谱锥](../ward/flux/cone.md)，
$$
 |C_{P,\eta}(r e_1+z)-C_{P,\eta}(r e_1)|
 \le C|z|r^{-1} C_{P,\eta}(\lfloor r/2\rfloor e_1)\le C_P |z|r^{-2}.
$$
确实在转移谱积分中留出 $r/2$ 步，$|e^{\mathrm i p\cdot z}-1|\le C E |z|$，末项用[块最大相关](../continuity/maximal.md)。同样的留步估计控制正轴小幅平移。若轴向有 $r C_{P,\eta}(r e_1)\ge c>0$ 的子列，则在 $r e_1$ 的小固定比例邻域仍有 $c/(2r)$ 的下界，取两个相距 $r$ 的小比例正测试窗即与零振幅矛盾。

现在对每个 $n$ 的齐次正场态使用[远近反射范数比较](../continuity/prediction.md#逐点的尺度比较)。此处所需的空间反射、混合与谱锥对齐次单点先验同样成立，见[尾事件与层拼接](../continuity/glue.md)。具体地，对 $d=|x|_\infty\ge4r$，
$$
 |C_{P,n}(x)|\le C(r/d) C_{P,n}(2r e_1).
$$
这是在最远坐标方向按整面反射及 Cauchy–Schwarz 后，将两端的反射平方范数都压到距离 $r$。若取奇数间距，可让两侧距离差一。先在固定 $r$ 用局部收敛，再令 $r\to\infty$，可使远点上界中 $1/d$ 的系数任意小。于是对任意固定 $M>0$，
$$
 h_n\sum_{|x|\le M/\sqrt{h_n}}|C_{P,n}(x)|\longrightarrow0.
$$
外部由 (1) 及逐点支配给 $C c_P b_n/M^2$，再令 $M\to\infty$ 即证 (2)。

## 没有潜热

对 $N=3,4$，在每个 $0<\beta<\infty$ 都有
$$
 \boxed{\qquad
 \lim_{b\to\beta,\ h\downarrow0} h\sum_x
          |\operatorname{Cov}_{b,h}(X_0,X_x)|=0,\qquad e_-=e_+ .
 \qquad}                                                       \tag{3}
$$
$e_-,e_+$ 是零场平移不变 Gibbs 态的每点正号键能极值。第一式由 (2) 和[正磁化态的纵向零长波](association/longitudinal.md)立即得到。确实，纵向协方差由 $K$ 支配，任意子列均可再取局部极限，零磁化和正磁化两种极限分别适用 (1) 和 (2)。同样结论对[零长波偶多项式](association/harmonic.md)中有统一逐点支配的量成立，例如 $X^2$，其协方差界见[加仿射权](../os/vector/activate.md#正仿射因子)的式 (2)。

固定 $b$ 与 $0<u<v$。周期格上磁化对正场求导是纵向协方差行和。由 (1) 的二阶矩尾界与纵横比较，在每个正场上可取极限，并以 $1/u$ 作支配，得到
$$
 m(b,v)-m(b,u)=\int_u^v\chi_X(b,h)\,dh .
$$
对 $b=\beta+t\epsilon$、$u=\lambda_1\epsilon$、$v=\lambda_2\epsilon$，$t\in\mathbb R$ 固定，$0<\lambda_1<\lambda_2$ 固定，(3) 的第一式使右端为 $o(1)\log(\lambda_2/\lambda_1)$。由[压强方向导数](../os/vector/trade.md#压强的方向导数)及[支撑面的唯一性](../continuity/face.md)，极限 $m_t(\lambda)=\partial_\lambda\Phi(t,\lambda)$ 因而在 $\lambda>0$ 恒定。送 $\lambda\to\infty$ 得该常数是 $m_*$。再由最大磁化向量唯一，同一态同时实现所有支撑方向 $(t,1)$。取 $t\to\pm\infty$ 得 $e_-=e_+$。这也说明零场压强作为逆温度的函数处处可微。

(3) 只在有限对数长度的场区间强制磁化变化趋零。若 $\beta_*$ 仍有 $m_*>0$，令 $b_n\uparrow\beta_*$ 从高温侧趋近，在各 $b_n$ 选两个正场分别达到 $0<m_1<m_2<m_*$。这些场存在且趋零，因为各 $b_n$ 的零场最大磁化为零，而每个固定正场在 $\beta_*$ 的磁化至少为 $m_*$。于是这两场之比必趋于无穷。单靠 (3) 没有排除这种过渡。结合额外的[三分量退火与淬火比较](../continuity/anneal.md)和[高次球谐的支撑分离](../continuity/sphere.md#高次球谐排除这段区间)，则可排除该前提。
