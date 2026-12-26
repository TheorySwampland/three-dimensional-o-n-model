# 用一份普通真空纵向流表示半周扭转的局部差额

研究推导，待复核。续[固定半周扭转](column.md)。保留普通转移的 Fourier 指标和一份物理流。半周符号在每步只是一个 $\pm1$。用两种首向量之比，可以按**一段两端的平方差**作正改权。所需段长只有 $O(R^2\log R)$，不必达到整根周期。另有只按一步改权后沿纵向求和的精确式。

## 一步的真空律

取有限连通截面，在纵坐标 $z\in\mathbb Z$ 上重复。截面内键强度固定为正，可不齐次，取一份固定半周符号表 $\epsilon_e=\pm1$。纵键均为普通正键。用[两种纵向转移](column.md#扭转后的纵向谱隙) $T_0,T_\pi$，首值为 $\Lambda_0,\Lambda_\pi$。设
$$
    0< r=\Lambda_\pi/\Lambda_0<1,\qquad \delta=1-r,\qquad
        4\delta<\gamma,
$$
其中 $\gamma$ 是 $T_0/\Lambda_0$ 的谱隙下界。以下可取 $\gamma\le1$。

在整层 Fourier 基中，两转移都保持总荷，正首值在零荷空间，因为角表示中的首向量严格正且唯一，整体转动后不变。在零荷指标 $x$ 上取两种实单位首向量 $\psi(x),\phi(x)$，前者每项严格正。确实普通半层的 Fourier 系数对每个零荷都严格正，故 $T_0$ 的零荷块逐项严格正。设
$$
       \mu(x)=\psi(x)^2,\qquad f(x)=\phi(x)/\psi(x).
$$
用 $T_0(x,x')\psi(x')/(\Lambda_0\psi(x))$ 作转移得到平稳可逆链 $X_j$，转移算子记为 $K$。在每步保留给出该 Fourier 矩阵元的全部箭头。具体地，起层一半截面键、纵键、末层一半截面键依次展开，各截面半层用 $J_e/2$ 作强度。纵键净数表 $m$ 是中间的 Fourier 指标，两半层散度可分别写成 $x-m,m-x'$。每步给定 $x,x'$ 后按普通非负矩阵元归一。如此串接，内部每个截面的两半合并后就是普通真空物理流，另保留公平拆分和中间指标。也可先在纵向周期取展开，送周期趋于无穷得到此律。

以 $\xi_j$ 表第 $j$ 步两个半层所有副本的 $\epsilon_e$ 之积，步号 $j$ 从 $X_{j-1}$ 走到 $X_j$。记 $Y_{a,b}=\prod_{a<j\le b}\xi_j$。带符号转移为
$$
          K_\pi u(x)=\mathbb E[\xi_1 u(X_1)\mid X_0=x],
                  \qquad K_\pi f=rf .
$$
乘 $f$ 前后各一次的带符号期望
$$
       \mathbb E^\sharp_\pi F
         =r^{-(b-a)}\mathbb E[f(X_a)Y_{a,b}f(X_b)F]                 \tag{1}
$$
对任意支于 $a+1,\ldots,b$ 步的有界读数，与所选区间无关。用 $K_\pi f=rf$ 和可逆性即可。此处 $\mathbb E$ 是普通真空，(1) 是有符号泛函。对有限多枚真实计数的乘积也可按箭头展开使用 (1)。这些读数在两端首向量之间的转移算子，正是将相应半层系数分别作对数强度导数所得。因而在带符号图恢复角积分后，异键的两向总数乘积对应相应带号余弦的乘积，各乘键强。一个坐标用两次时另有一次导数项。

## 正改权

对一段 $m\ge1$ 步，在**一份普通真空流**上定义
$$
        Y=Y_{0,m},\qquad d_m=1-r^m,\qquad
        Z_m=\frac{(f(X_0)-Y f(X_m))^2}{2 d_m}.
$$
令 $\mathbb E^{[m]}F=\mathbb E[Z_m F]$。则
$$
 \boxed{\begin{aligned}
       &\mathbb E Z_m=1,\qquad
         \mathbb E Z_m^2\le C/d_m,\qquad
         \|f^2-1\|_{L^2(\mu)}\le C\sqrt{\delta/\gamma},\\
       &\left|\mathbb E^{[m]}F-
                       \frac{\mathbb E F-r^m\mathbb E^\sharp_\pi F}{d_m}\right|
            \le \frac{C\sqrt{\delta/\gamma}\,(1-\gamma)^l}{d_m}
                                                      \|F\|_{L^2} .
 \end{aligned}}                                                     \tag{2}
$$
末行要求 $F$ 只用第 $l+1$ 步至第 $m-l$ 步及其端点指标。特别在有限真计数或其固定次乘积上误差只按局部矩付费。

为证首行，先控首向量比。任取 $a\ge1$，$a\delta<\gamma$，有
$$
               \|f\|_{2a}^{2a}
                  \le\frac{\|f\|_a^{2a}}{1-a\delta/\gamma}
                                 \quad\text{若 }\|f\|_a<\infty.       \tag{3}
$$
取 $u(t)=|t|\min(|t|,B)^{a-1}$、$v(t)=t\min(|t|,B)^{2a-2}$。分段有 $u'(t)^2\le a v'(t)$，故
$$
      (u(s)-u(t))^2\le a(s-t)(v(s)-v(t)).
$$
应用于 $s=f(X_0),t=\xi_1 f(X_1)$，用 $u$ 偶、$v$ 奇及可逆性，得
$$
        \gamma\operatorname{Var}_\mu(u(f))
           \le\langle u(f),(1-K)u(f)\rangle
           \le a\delta\,\mathbb E[f v(f)]
           =a\delta\,\mathbb E u(f)^2 .
$$
移项后令 $B\to\infty$ 得 (3)。取 $a=2$，由 $\|f\|_2=1$ 得所需的 $f^2$ 估计。

由 (1) 取 $F=1$ 得 $\mathbb E Z_m=1$。再用 $(s-t)^4\le4(s-t)(s^3-t^3)$，取 $s=f(X_0)$、$t=Y f(X_m)$，有
$$
             \mathbb E(s-t)^4\le8d_m\,\mathbb E f^4.
$$
这证明 (2) 首行。末行只须展开平方，交叉项精确给 $-r^m\mathbb E^\sharp_\pi F/d_m$，另外两项由普通谱隙先从两端各走 $l$ 步再用 Cauchy。

还可以用符号 $s(x)=\operatorname{sign} f(x)$，零处任选正负。在 $L^2(\mu)$ 中 $\|s-f\|_2^2\le C\delta/\gamma$。将 $s$ 分解到 $f$ 和其正交补，因 $\|K_\pi\|\le1$，可见
$$
     \left|\Pr\{s(X_0)s(X_m)\ne Y\}-d_m/2\right|
                                                \le C\delta/\gamma .
$$
当 $m\gamma\to\infty$ 且 $m\delta\to0$，这一错误概率渐近 $m\delta/2$。但 (2) 是平方改权公式，不把符号事件当作同一改权。

## 一步改权的纵向求和

取任意可逆对称的一步读数 $L$，例如两半层同一底边的两向总数之和。只要求普通二阶矩有限。用 $L_j$ 表第 $j$ 步的这项读数，置
$$
        B_i=\mathbb E^{[1]}L_{1+i}-\mathbb E L_1,\qquad
                                 \rho=2r-1 .
$$
有精确恒等式
$$
     \boxed{\qquad
       \frac{r}{\delta}\left(\mathbb E L_1-\mathbb E^\sharp_\pi L_1\right)
            = B_0+2\sum_{i\ge1}\rho^{-i}B_i .
             \qquad}                                                \tag{4}
$$
此处 $\rho>1-\gamma$，级数绝对收敛。具体地令 $v(x)=\mathbb E[L_1\mid X_0=x]$。直接展开得
$$
    \delta B_0=r(\mathbb E L_1-\mathbb E^\sharp_\pi L_1)
                          +\langle f^2-1,v\rangle .
$$
又有 $2\delta\mathbb E[Z_1-1\mid X_1]=(K-\rho)(f^2-1)$，故
$$
            2\delta B_i=
               \langle(K-\rho)(f^2-1), K^{i-1}v\rangle\quad(i\ge1).
$$
在常数的正交补上求几何级数即得 (4)。各 $B_i$ 无须同号。

## 移动初层的一枚单位偶极

令 $a$ 为任一截面键，取定方向，$d$ 是该方向的一枚散度。若 $J_a$ 在固定正紧区间，有
$$
  \boxed{\quad
      \sum_x \min(\mu(x),\mu(x+d))
              |f(x+d)-\epsilon_a f(x)|^2
          \le C\delta\,
            \frac{\log(e^e/\delta)}{\log\log(e^e/\delta)} .
    \quad}                                                          \tag{5}
$$
注意右边没有再乘纵向弛豫时间。证明在给定初值 $x$ 后取第一步，插入中间项 $\epsilon_a\xi_1 f(X_1)$，用平方三角。含 $f(x)-\xi_1f(X_1)$ 的部分把最小权放大到 $\mu(x)$ 就付 $4\delta$。另一部分在第一步初半层添一枚该方向箭，起始指标变成 $x+d$，符号变成 $\epsilon_a\xi_1$，末端不动。以 $n$ 记添完后的该处同向半层箭数，则两项概率权的原值与新值之比为
$$
                     \frac{\psi(x)}{\psi(x+d)}
                                      \,\frac{4n}{J_a} .
$$
再乘原先的 $\min(\mu(x),\mu(x+d))/\mu(x)$，首向量比的总因子至多一。还原成未添箭的求和后，故只付 $C\delta\,\mathbb E^{[1]}n$。普通律下 $n$ 有一致阶乘尾，在一键上把强度乘 $t\ge1$，由角积分得概率母函数上界 $\exp(C t)$ 即可。用 (2) 首行和 Cauchy，在 $n\ge C'\log(e^e/\delta)/\log\log(e^e/\delta)$ 处截断，尾部对改权期望有一致常数界。得到 (5)。

## 在稀疏子层的应用

取[固定半周扭转的周期构造](column.md#选择强度和纵向周期)所用的无限柱，记 $P=-\log r$。沿其尺度列有 $R^{-C_A}\le P\le R^{-A}$，其中 $A>6$ 可预先取大，$\gamma\ge cR^{-2}$。对任意预定 $D>0$，取 $l=\lceil C_D R^2\log R\rceil,m=3l$，选大 $C_D$ 后，(2) 右侧系数至多 $R^{-D}$。可同时用于所有内部真箭头读数，费用只再乘其普通二阶范数。对一个纵位置上所有受测层内穿键的总数 $L$，由于 $\mathbb E L-\mathbb E^\sharp_\pi L=s\,\partial_{\mathcal D} P$，有
$$
           \mathbb E^{[m]}L-\mathbb E L
                    =\frac{r^m}{1-r^m}\,s\,\partial_{\mathcal D}P
                         +O(R^{-D})
$$
其中 $D$ 可由增大 $C_D$ 保持。这还不控制按一条指定能量差重新归一以后的远处总亏量。
