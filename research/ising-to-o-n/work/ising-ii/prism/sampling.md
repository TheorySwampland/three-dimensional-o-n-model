# 随柱长变化的采样判据

承接[局部消层](layer.md)。这里允许连单位长度上的斜率变动也不一致有界。设存在整数 $r_L\to\infty$、$1\le r_L\le L/2$ 和 $\delta>0$，使
$$
 \boxed{\qquad
 \Delta P_{2L+2r_L}-\Delta P_{2L-2r_L}
       \le (2-\delta)\log r_L
 \qquad}                                                               \tag{1}
$$
对一列充分大的柱成立。则沿这列，居中的每一个局部弱聚点在柱方向平移不变。

特别地，[自由柱端部对数配分](../center.md)若满足
$$
 q_L=o(L\log L),
$$
取 $r_L=\lfloor L/4\rfloor$ 就足够。因为 (1) 左侧由凸性至多 $q_L/(L-2r_L)$。本页并未证明这个端部上界。原有 $O(L\log^2 L)$ 仍多一个对数因子及一个小量条件。

## 在半步处采样

用[一步插入](layer.md#一步插入)中的 $D,M'$，但将复参数的原点移到两个相邻整数层的中点。置
$$
 f_L(z)=\frac{\langle T^{L+\bar z} b,M'T^{L-z} b\rangle}{Z_{2L}} .
$$
它在 $|\operatorname{Re} z|<L$ 解析。对 $z=j+1/2$，$j$ 为整数且两层都在柱内时，该数为第 $j,j+1$ 层的真实期望，故模至多 $\|D\|_\infty$。而由正算子谱演算、$P$ 的凸性和 (1)，在 $|x|\le r_L$ 有
$$
 |f_L(x+\mathrm i y)|\le\|M'\|
 \exp\left(\frac{P_{2L+2x}+P_{2L-2x}}2-P_{2L}\right)
 \le C_D\exp(B_L|x|),\qquad B_L=(2-\delta)\log r_L.                       \tag{2}
$$
特别是虚轴上的上界独立于 $L$。下文只用到这两项估计，且不要求 $f_L$ 自身构成正规族。

取任一居中局部弱收敛子列，记各固定半整数 $j+1/2$ 上的极限为 $a_{j+1/2}$。在该列上再取子列，使 $f_L(\mathrm i y)$ 在 $L^\infty(\mathbb R)$ 中弱星收敛到 $g(y)$。取任意 $\epsilon>0$，取 $h\in C_c^\infty((-\epsilon,\epsilon))$ 非负、积分一，置
$$
 H(z)=\int e^{zt}h(t)\,dt,\qquad
 w_L(t)=\frac1{2\pi}\int f_L(\mathrm i y)H(\mathrm i y)e^{-\mathrm i yt}\,dy .
$$
记将 $f_L(\mathrm i y)$ 换成 $g(y)$ 后所得函数为 $w(t)$。由虚轴界，$w_L,w_L'$ 在整条实轴一致有界，且逐点收敛到 $w,w'$。

## 数据给出的实轴极限

移线至实部 $\pm r_L$，由 (2) 及 $H$ 的两次分部积分，有
$$
 |w_L(t)|\le C_{D,h}(1+r_L)^2
       \exp\big(r_L(B_L+\epsilon-|t|)\big).                              \tag{3}
$$
所以对 $|\operatorname{Re}z|<r_L$，$\int e^{zt} w_L(t)dt=f_L(z)H(z)$，先用 Fourier 反演再用解析延拓。结合全局有界性，在正半整数 $p$ 满足 $r_L/3\le p\le 2r_L/3$ 时有
$$
 \int e^{p|t|}|w_L(t)|dt\le C_{D,h}(1+r_L)^2
              \exp\big(p(B_L+\epsilon)\big).
$$
在 $|t|=B_L+\epsilon$ 处分开，用有界性和 (3) 分别积分即可。

对 $x\in\mathbb R$，作两种正弦变换
$$
 S_L^\pm(x)=\int\sin(xe^{\pm t/2})w_L(t)\,dt .
$$
正弦的 Taylor 级数到奇数次 $m-2$ 截断，$m$ 为与 $r_L$ 相差至多一的奇数。因 $x$ 是实数，误差积分至多
$$
 \frac{|x|^m}{m!}\int e^{m|t|/2}|w_L(t)|dt
 \le C_{D,h}(1+r_L)^2
 \left(\frac{e|x|e^{(B_L+\epsilon)/2}}m\right)^m
 \longrightarrow0 .
$$
最后一步正是用了 $e^{B_L/2}/r_L\to0$。保留的项系数由半整数采样控制，各固定项已有极限，故
$$
 S_L^\pm(x)\longrightarrow S^\pm(x)
  =\sum_{k\ge0}\frac{(-1)^k x^{2k+1}}{(2k+1)!}
       a_{\pm(k+1/2)} H(\pm(k+1/2)).                                    \tag{4}
$$
这两个右端都延为整函数，满足 $|S^\pm(z)|\le C_D e^{R|z|}$，$R=e^{\epsilon/2}$。证明只对实自变量作了截断估计。

## 同一极限的谱解释

正弦变换还有一致的实轴界，并可直接用 $w$ 替代 $w_L$ 取极限。只证正号。$x\ne0$ 时置 $t_0=-2\log |x|$，对 $t\le t_0$ 用 $|x|e^{t/2}$ 控制正弦，积分至多 $2\|w_L\|_\infty$。对 $t\ge t_0$，用
$$
 \sin(xe^{t/2})=-\frac{2 e^{-t/2}}x\,\frac d{dt}\cos(xe^{t/2})
$$
分部积分，绝对值至多为常数乘 $\|w_L\|_\infty+\|w_L'\|_\infty$。同一论证给 $t_0\pm b$ 之外的两条尾积分 $O(e^{-b/2})$，一致于 $L$。任意区间截断也保留总积分的一致上界。故 $S^+$ 在实轴有界，并且
$$
 S^+(x)=\int_{\mathbb R}\sin(xe^{t/2}) w(t)\,dt
$$
按截断极限成立。$x=0$ 时两侧同为零。

定义奇温和分布 $v$，
$$
 v(\varphi)=\frac1{2\mathrm i}\int
      \left[\varphi(e^{t/2})-\varphi(-e^{t/2})\right] w(t)\,dt .
$$
括号在负无穷按 $e^{t/2}$ 衰减，正无穷用 Schwartz 条件。由截断时的一致实轴界和有界收敛，$v$ 的正号 Fourier 变换正是 $S^+$。由 (4) 的整函数界和实轴有界性，按[四象限估计及移线](layer.md#允许对数斜率的整数采样)，有
$$
 |S^+(z)|\le C_D' e^{R|\operatorname{Im}z|},
 \qquad \operatorname{supp}v\subset[-R,R].
$$
这里移线只用实轴的分布配对，同样适用于温和分布。于是 $w$ 在 $t>\epsilon$ 上为零。对 $S^-$ 同理，$w$ 还在 $t<-\epsilon$ 上为零。

令 $h$ 趋于单位冲激，得 $g$ 的逆 Fourier 变换只支在零。由 $g$ 有界，必为常数 $c$。因而对每个固定 $h$ 均有 $w=ch$。再将两种正弦变换与 (4) 逐项比较，因 $H$ 在实轴严格正，得
$$
 a_{j+1/2}=c\qquad(j\in\mathbb Z).
$$
这就排除了从虚轴谱移到无穷远而在半整数上留下的额外项。最后用[两层恢复](layer.md#从两层恢复任意厚度)，完成 (1) 的证明。

## 临界常数

在整个论证中，(1) 的固定 $\delta$ 仅用于 $e^{B_L/2}/r_L\to0$。故 (1) 可直接改成
$$
 \Delta P_{2L+2r_L}-\Delta P_{2L-2r_L}-2\log r_L\longrightarrow-\infty .
$$
甚至只需
$$
 B_L:=\frac{P_{2L+2r_L}+P_{2L-2r_L}-2P_{2L}}{2r_L},
 \qquad B_L-2\log r_L\longrightarrow-\infty ,
$$
因为偶凸函数在正半轴上的过原点割线斜率不减，故仍有 (2)。取 $r_L=\lfloor L/2\rfloor$ 并注意 $q$ 非负不增，充分条件还可写成 $q_L/L-2\log L\to-\infty$。[有限维例子](toy.md#固定加法常数也不能保证采样唯一)说明，若只保留谱范数界和样本界，末项的负无穷不能换成任意预先规定的负常数。
