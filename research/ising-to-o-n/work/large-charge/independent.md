# 不用纪录性的交界估计

取任意有限自由方截面，$N$ 为截面点数，时间无限，$\beta>0$，实齐次纵场 $h>0$，偏移 $0<v\le1$。用[混合偏移](crossing.md)的时间边中点算子 $B_v$、正 Fourier 单位首向量 $b_v$、首值 $\lambda_v$、净荷 $q_i$ 和夹层期望 $\mathbb E_{a,b}$。$Q_{\rm rot}$ 是整层旋转荷，$M_N(h)$ 为无偏移的截面平均磁化。置
$$
 D(t)=N^{-1}\log(\lambda_t/\lambda_0),\qquad
 A=ND(v)/v,\qquad H=1+\log_+\!\frac{D(v)}{h M_N(h)} .
$$

## 固定截面

存在绝对常数 $c,C>0$，对 $H\ge C$，令 $u_k=B_v^k b_0/\|B_v^k b_0\|$，有
$$
 \boxed{\quad
 \langle u_k,b_v\rangle\le e^{-c A H},\qquad
 0\le \langle u_k,Q_{\rm rot}u_k\rangle
       \le A e^{-c H}\le e^{-c H}\langle b_v,Q_{\rm rot}b_v\rangle
 \quad (0\le k\le cH/v).\quad}                                         \tag{1}
$$
还存在 $0\le a<b\le v$，使
$$
 \boxed{\quad
 \sum_{r,s>m}\operatorname{Cov}_{a,b}(q_{-r},q_s)
       \ge c\, A H/v^2,\qquad
 m=\left\lfloor \frac{c H}{v\log(2+H)}\right\rfloor .
 \quad}                                                                \tag{2}
$$
(2) 不要求 $v D'(v)/D(v)$ 有界。若此比值有界，按[交界协方差 (7)](crossing.md)之后的原截尾，可把 $m$ 换为 $\lfloor c H/v\rfloor$，常数依赖该界。

写 $\bar q_t=ND'(t)$，$\sigma_t^2=\operatorname{Var}_{t,t}q_0$，$J(a,b)=-\log\langle b_a,b_b\rangle$，$J=J(0,v)$。[齐次涨落 (6)–(7)](growth.md)给出
$$
 \sigma_0^2\le A e^{-(H-1)/2},\qquad
 \sigma_t^2\le\sigma_0^2+\bar q_t\quad(0\le t\le v).
                                                                         \tag{3}
$$
这里 $H\ge C>1$。此外 $\bar q_v\ge A$ 由凸性。按[交界割线 (6)](crossing.md)及其后的实根尾界，对 $s\ge v/2$ 有
$$
 -J+(s-v/2) A\le \tfrac12\sigma_0^2(e^{2s}-1-2s).
$$
取 $s=H/8$ 即得 $J\ge c_0 A H$。同一页的脉冲比较对有限自由截面逐项成立，给出
$$
 \langle u_k,b_v\rangle\le e^{kvA-J},\qquad
 0\le\langle u_k,Q_{\rm rot}u_k\rangle\le \sigma_0^2(e^{2kv}-1).
$$
这就证明 (1)。

## 对交界均荷积分

为得到 (2)，须在没有端点斜率控制时截去近处的协方差。记 $z(a)=\mathbb E_{a,v}q_0$，$0\le a<v$。证明
$$
 \int_0^v z(a)\,da\le C v A \big[1+\log(1+J/A)\big].                   \tag{4}
$$

首先令 $f(s)=\log\langle b_a,e^{sQ_{\rm rot}} b_v\rangle$，$\delta=(v-a)/2$。由两个首值方程，和 $a=0$ 时一样有
$$
 \frac{f(\delta)-f(-\delta)}{2\delta}
     =\frac{N(D(v)-D(a))}{v-a}.
$$
$f'(0)=z(a)$。由[实根移动 (4)–(5)](crossing.md)及[方差增长 (6)](growth.md)的证明，
$$
 f''(0)\le \sigma_0^2+z(a),\qquad
 z(a)-f'(-\delta)\le (e^\delta-1) f''(0).
$$
前式沿各割面从零逐步增加到混合偏移，每次方差变化的绝对值不超过平均净荷增量。后式仅在中央割面减去 $\delta$，沿途方差至多是原方差乘以已减偏移的指数。因 $\delta\le1/2$，$e^\delta-1<1$，用割线不小于 $f'(-\delta)$ 即得
$$
 z(a)\le C\left[\frac{v A}{v-a}+\sigma_0^2\right].                       \tag{5}
$$

其次，凸性与 Cauchy 不等式给
$$
 -J(a,v)+z(a)\le f(1)
 \le \tfrac12\log\mathbb E_{a,a}e^{2q_0}
 \le \bar q_a+C\sigma_a^2 .
$$
末式为[单层实根尾界 (3)](interface.md)。[混合导数式 (7)](crossing.md)在 $[a,v]^2$ 上的积分为 $2J(a,v)$，被积函数非负，故 $J(a,v)\le J$。代入 (3) 得
$$
 z(a)\le C[\bar q_a+\sigma_0^2+J].                                       \tag{6}
$$
在 $v-a\ge v/(1+J/A)$ 用 (5)，其余用 (6)，再用 $\int_0^v\bar q_a\,da=v A$，证明 (4)。

对 $r\ge0$ 有 $\mathbb E_{a,v}q_{-r}\le z(a)$。确实，将观察点平移到零后，右半柱偏移 $v$ 开始的位置推后了 $r$ 步，因此偏移逐层不增，各割面间的协方差非负。可先在任意长自由柱上比较，再取时间极限。于是按[混合导数式 (7)](crossing.md)，对 $(a,b)\in[0,v]^2$ 积分，去掉 $r\le m$ 或 $s\le m$ 的损失至多
$$
 2(m+1)\int_0^v z(a)\,da\le C(m+1)v A[1+\log(1+J/A)] .
$$
由于 $J/A\ge c_0 H$，而 $x/[1+\log(1+x)]$ 递增，取 $m$ 中的 $c$ 足够小及 $H$ 足够大，上式至多 $J$。原总积分为 $2J$，余项中两指标的权均为一。除以 $v^2$ 再用交换对称性，得到 (2)。

## 临界推论

取 $\beta=\beta_\chi$，$v=\mu$，$0<\mu\le1$，记 $T=g(\mu)/\mu^3$。如[齐次涨落 (3)](growth.md)，先选全格场 $h M(h)=\mu^3$，再增大自由截面。对每个固定 $\mu$，充分大的截面上有 $D(\mu)\ge g(\mu)/2$ 和 $M_N(h)\le M(h)$。故若 $T$ 充分大，置 $A_*=N g(\mu)/\mu$、$H_*=\log T$，则 $A\ge A_*/2$、$H\ge H_*/2$。对所有 $0\le k\le cH_*/\mu$，有
$$
 \langle u_k,b_\mu\rangle\le e^{-c A_* H_*},\qquad
 \frac{\langle u_k,Q_{\rm rot}u_k\rangle}{\bar q_\mu}
       \le e^{-c H_*}.
$$
式 (2) 中 $A,H,v$ 可相应换成 $A_*,H_*,\mu$，调整常数即可。这里对均荷采用相对上界，不需要以 $g(\mu)$ 从上控制 $D(\mu)$。以上不要求 $\mu$ 为纪录点，也不要求全格二阶矩体积有界。尚缺利用临界性排除这类交界长程协方差的上界。
