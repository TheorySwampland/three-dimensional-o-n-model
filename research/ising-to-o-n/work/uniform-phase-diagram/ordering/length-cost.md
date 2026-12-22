# 以换色代价控制长环与无限路径的密度

固定 $3\le N<\infty$，三维最近邻，$s=\log\beta$，$\beta$ 在正紧区间内且 $m_\beta=0$。沿用[无色配对图](equilibrium.md)记号。以 $\Pi_{s,L}$ 表示边长 $L$ 的零场立方环面概率，$V=L^3$。记
$$
     \alpha=\frac1{567077},\qquad
     \theta=\frac{\alpha}{1+\alpha},\qquad
                          b_L=\log^2(2L)/L^2 .
$$
以下为研究证明，待复核。

## 结论

令 $A_k$ 计环面上长度至少 $k$ 的所有闭环的总格边副本数。给定任意环面图律 $\lambda$，则
$$
 \boxed{\quad
       V^{-1}\mathbb E_\lambda A_k
           \le C\left[k^{-\alpha}
                  +\left(\frac{D(\lambda\Vert\Pi_{s,L})}V
                                 + b_L\right)^\theta\right]
         \quad\text{若 }\ D(\lambda\Vert\Pi_{s,L})\le V .
       \quad}                                                        \tag{1}
$$
在全格，对[速度变分式](velocity.md)中任意平移不变无色图律 $\nu$，以 $i_k(\nu)$ 记长度至少 $k$ 的路径访问密度，包括无限路径。若自由能亏损 $\mathcal D_s(\nu)\le1$，则
$$
    \boxed{\qquad i_k(\nu)\le C\left[k^{-\alpha}+
                                      \mathcal D_s(\nu)^\theta\right].
            \qquad}                                                 \tag{2}
$$
特别对固定密度的代价和按长度奖励的增压有
$$
 \boxed{\quad
     I(s,\delta)\ge c\delta^{1/\theta},\qquad
     0\le\Psi(s,t)-p(s)\le C t^{1+\alpha}
                           \qquad(0<\delta,t\le1).
       \quad}                                                        \tag{3}
$$
这里与[平衡图的一致尾 (1)](finite.md#两个截断)的区别是允许对整份图律作变分，并把无限访问的代价从严格正提高到幂下界。指数很弱，未得到排除重入所需的温度符号。

## 一　用一个标量扰动支付每条长环

在原模型中选三根互相正交单位轴 $T,X,Y$。以
$$
                F=\beta\sum_{i\sim j}(X_iX_j-Y_iY_j)
$$
为每边一次的读数。它在交换 $X,Y$ 下反号，每点梯度及整张 Hessian 的算子范数均有一致上界。由[隐去 $T$ 符号的压强界 (1)](../center/pressure.md#结论)及[有限尺寸改进 (3)](../center/finite.md#零磁化点)，在零场环面上，
$$
                  V^{-1}\log\mu_L e^{uF}\le C(u^{1+\alpha}+b_L),
                     \qquad 0\le u\le1 .
$$
固定无色图，全部闭环独立均匀选 $N$ 种实色，记 $B$ 为 $X$ 色与 $Y$ 色格边副本总数之差。对两种边强分别乘 $e^u,e^{-u}$ 后，指数在真实自旋上只比原作用加 $uF$ 多 $O(Vu^2)$。按[实坐标收缩 (1)](palette.md#两套坐标与平衡熵)即得
$$
      V^{-1}\log\mathbb E_{\Pi_{s,L}}
             \prod_{\ell}\frac{N-2+2\cosh(u|\ell|)}N
       =V^{-1}\log\mathbb E e^{uB}\le C(u^{1+\alpha}+b_L).            \tag{4}
$$
每个因子至少为一，在 $u|\ell|\ge2\log N$ 时至少为 $e^{u|\ell|/2}$。因此若 $k\ge2\log N/u$，
$$
            V^{-1}\log\mathbb E_{\Pi_{s,L}} e^{uA_k/2}
                       \le C(u^{1+\alpha}+b_L).                      \tag{5}
$$
用熵不等式，选 $u=\max\{2\log N/k,(D/V+b_L)^{1/(1+\alpha)}\}$。若 $u>1$，可直接使用总副本数的单位指数矩至多 $e^{CV}$，因为只需把 $\beta$ 乘 $\mathrm e$。这就证明了 (1)，也可将熵限制中的一换成任意固定常数。

## 二　不截掉无限路径

取 $\nu$ 的单盒记录重接成环面图，沿用[边界重接 (6)、(7)](../../phase-diagram/variational.md#二把平移不变图的出盒段接为一条返回游走)，取一份盒子。仅改变边界层上记录，输出律 $\lambda_L$ 满足
$$
       \limsup_L V^{-1}D(\lambda_L\Vert\Pi_{s,L})
                                      \le\mathcal D_s(\nu).
$$
给定 $k$，把 $A_k$ 改按访问点登记，每闭环的配对访问数与副本数相同。判定一处访问的路径是否长度至少 $k$ 只读以该点为中心、半径 $k$ 的记录。故在距离边界大于 $k+1$ 的位置完全保留 $\nu$ 的计数。由 (1) 得 (2)。再送 $k\to\infty$，即 $i(\nu)\le C\mathcal D_s(\nu)^\theta$。

因此 $\mathcal D_s(\nu)\ge c\,\min\{1,i(\nu)^{1/\theta}\}$，由[密度变分式 (1)](../../phase-diagram/variational.md)得到 (3) 第一式。为证第二式，用该文 (8)，或直接用
$$
     \Psi(s,t)-p(s)
                =\max_\nu\{t i(\nu)-\mathcal D_s(\nu)\}.
$$
总副本密度至多为 $\mathcal D_s(\nu)+p(s+1)-p(s)$，由将同一律放在 $s+1$ 的变分式得到。故充分小的 $t$ 下只需亏损至多一的图律，此时对 $C t x^\theta-x$ 取上确界即可。其余 $t\le1$ 直接用 $\Psi(s,t)\le p(s+1)$。

由[速度变分式 (1)](velocity.md#速度变分式)，若按充分小的轴向化学势 $a>0$ 取任何一份极大律，则 $i(\nu_a)\le C a^{2\theta}$。确实 $g_s(2a)\le C a^2$，来自逐边取模，而
$$
         0\le\mathcal D_s(\nu_a)\le aJ(\nu_a)
                                   \le g_s(2a)-g_s(a) .
$$
因而若在某列上 $g_s(a)\ge a^2/(C_0\log(1/a))$，每份遍历极大律的[公共轴向速度 (5)](velocity.md#四所有无限线同速)都满足
$$
             v_1\ge c_{C_0}\,\frac{a^{1-2\theta}}{\log(1/a)} .       \tag{6}
$$
[固定中心异常 (3)](../../center-plane/tilt-cost.md#结论)会给出这样一列，例如 $a=L^{-1/4}$。这里因为 $\beta$ 是零磁化点，没有使用有序相的[弱偏移速度极限](einstein.md)。
