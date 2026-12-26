# 在预测的方差单位下逐层控制条件对数矩

**条件定理，研究推导待复核。** 取[盒壁的高指数尾](tail.md)的三维临界自由 XY、标准柱曲率上界和记号。仍取
$$
        \alpha=9/5,\qquad \sigma=1/100,\qquad
        \zeta=(3/2-\sigma)\alpha-5/2>0 .
$$
置 $\mathcal E_n=\sigma(s_{Q_n^c})$，在全格中定义
$$
 \begin{aligned}
      L_n(u)&=\log E[\exp(u U_n/a_n)\mid\mathcal E_n],\\
      H_n(u)&=L_n(u)-E L_n(u)-u X_n,\qquad X_n=B_n/a_n.
 \end{aligned}
$$
$E L_n(u)$ 始终为全格均值。两变量可按同一个 Gibbs 核在任意大自由盒中读取，因为它们只用半径 $n+r+1$ 内的真角。下文 $\sigma$ 作为事件域生成符号时与指数无关。

## 结论

存在 $u_*>0,M<\infty$，使
$$
          \boxed{\qquad
                 \|H_n(u)\|_{\psi_1}\le M |u|^\alpha
                        \qquad (n\ge 2r,\ |u|\le u_*).
          \qquad}                                                   \tag{1}
$$
范数可在全格或半径 $256l_n$ 同心自由盒下取。常数只依赖模型、曲率界、固定局部范围与[归一化上界](tail.md)的常数。允许 $a_n$ 只给到某个有限末项。特别地，尽管没有对 $u U_n/a_n$ 自身的方差加统一上界，扣去确定的对数矩中心及随机一次项后，余项仍有 (1)。

## 三个条件积分估计

设 $\mathcal G$ 为事件域。以下 $\psi_p$ 是[同一指数矩范数](tail.md)。所有常数在给定原范数上界时一致。

一、若 $\|A\|_{\psi_\alpha}\le C$，$|t|\le1$，则
$$
       \|\log E[e^{t A}\mid\mathcal G]
                     -t E[A\mid\mathcal G]\|_{\psi_1}
                                  \le C' |t|^\alpha .               \tag{2}
$$
设 $D=1+\log E[\exp(c|A|^\alpha)\mid\mathcal G]$，其中 $c$ 足够小，则 $\|D\|_{\psi_1}\le C'$，且 $A/D^{1/\alpha}$ 的条件 $\psi_\alpha$ 范数一致有界，由条件 Jensen 即可。若 $|t|D^{1/\alpha}\le1$，普通指数展开给误差 $C |t|^2 D^{2/\alpha}\le C |t|^\alpha D$。若大于一，则
$$
          |t A|\le c|A|^\alpha/2+C_c|t|^{\alpha/(\alpha-1)} .
$$
这只给 $O(D)$，因此在这部分还须使用尾部截断。给定 $D$，$|A|>(2D/c)^{1/\alpha}$ 以外的条件尾概率在门槛 $s$ 处至多 $e^{-c s^\alpha/2}$。对该尾部积分，$|t|\le1$ 时 $E[e^{|t A|}\mathbf1_{\{|A|>(2D/c)^{1/\alpha}\}}\mid\mathcal G]\le C_c$。其余部分至多 $e^{C|t|D^{1/\alpha}}$。故取对数并扣一次项后至多 $C |t|D^{1/\alpha}\le C |t|^\alpha D$，得 (2)。

二、若 $\|V\|_{\psi_1}\le1/4$，则
$$
        \|\log E[e^{2|V|}\mid\mathcal G]\|_{\psi_1}
                           \le 2\|V\|_{\psi_1}.                     \tag{3}
$$
确实对条件积分取 $1/(2\|V\|_{\psi_1})$ 次幂用 Jensen，零范数直接处理。

三、若 $\|A\|_{\psi_2},\|B\|_{\psi_2}\le C$，$0\le d\le1$，则对任意实 $\lambda$，
$$
   \left\|\log\frac{E[e^{\lambda(A+dB)}\mid\mathcal G]}
                      {E[e^{\lambda A}\mid\mathcal G]}
                       -\lambda d E[B\mid\mathcal G]\right\|_{\psi_1}
                   \le C' \lambda^2 d .                             \tag{4}
$$
令 $D=1+\log E[e^{c(A^2+B^2)}\mid\mathcal G]$。给定 $\mathcal G$，$A+sB$ 在 $0\le s\le1$ 有 $C\sqrt D$ 的条件 $\psi_2$ 范数，$B$ 亦然。于是减均值后的对数矩母函数至多 $C\lambda^2 D$，用小参数展开及配方即可。令 $\nu$ 表这种条件律，以 $e^{\lambda(A+sB)}$ 倾斜为 $\nu_\lambda$，则
$$
          D_{\rm KL}(\nu_\lambda\Vert\nu)\le C\lambda^2 D .
$$
这是由 Jensen 用倾斜密度平方积分上控。将熵变分用于 $\pm(B-E_\nu B)$ 并优化乘子，得 $|E_{\nu_\lambda} B-E_\nu B|\le C|\lambda|D$。对 $s$ 从零到 $d$ 积分，因 $D$ 本身有一致 $\psi_1$ 范数，得 (4)。

## 固定倍率的递推

先固定充分大的奇数 $K$，稍后选定。对 $n\ge C_r K$ 取[单盒分块](self.md#有限分块的指数提升)中的 $m=\lfloor n/K\rfloor-2r-4$，置
$$
      b=((2m+1)/(2n+1))^{3/2},\qquad
      q=b a_m/a_n\le C K^{-3/2+\sigma}.
$$
用 $i$ 表各子盒指标。写 $U'=b\sum_i U_i$，故在全格及母盒的自由参考上
$$
              \|U'\|_{\psi_2}\le C,\qquad
                  \|U_n-U'\|_{\psi_2}\le C_r\sqrt{K/n}.
$$
这是将所有未覆盖中心的原读数作一次平方和估计。由 (4)，在 $L_n(u)$ 中以 $U'$ 代替 $U_n$，同时在一次项中作相同替换，扣去各自的全格中心后，$\psi_1$ 误差至多
$$
             C_r u^2 a_n^{-2}\sqrt{K/n}\le C_K u^2 .                \tag{5}
$$
在自由参考下扣去的也是全格中心，另用全格误差控制这项常数。

先条件到各子盒的共同外部，再缩回 $\mathcal E_n$。在两种图中，子盒具有同一局部 Gibbs 核，给定共同外部后相互独立。故把 $U'$ 用于 $L_n$ 所得的随机量等于
$$
       K^3 E L_m(uq)+
            \log E[\exp(u A+V)\mid\mathcal E_n],\quad
       A=q\sum_i X_{m,i},\qquad V=\sum_i H_{m,i}(uq).                \tag{6}
$$
第一项为全格的常数，$X_{m,i}, H_{m,i}$ 为相应的平移。一次项恰好是 $u E[A\mid\mathcal E_n]$。由[阵列高指数尾 (1)](tail.md#结论)，$\|A\|_{\psi_\alpha}\le C K^\sigma$。此处 $K$ 固定，$K l_m\le l_n$，所以母盒的自由参考给足了阵列的几何余量。

归纳假设 $m$ 已有 (1)。取 $K$ 大到 $q\le1$。每个 $H_{m,i}$ 在全格中心化，故[一般指数尾的阵列 (2)](tail.md#结论)给出
$$
        \|V\|_{\psi_1}\le C M |u|^\alpha q^\alpha K^{5/2}
                           \le C' M |u|^\alpha K^{-\zeta} .         \tag{7}
$$
这一项中的 $C'$ **不依赖 $K$**。只要右边至多 $1/4$，就有
$$
  \left\|\log E[e^{u A+V}\mid\mathcal E_n]
                         -u E[A\mid\mathcal E_n]\right\|_{\psi_1}
       \le C_K |u|^\alpha+C'' M |u|^\alpha K^{-\zeta}.
$$
具体地，下界用 Jensen，扣掉一次项后至少为 $E[V\mid\mathcal E_n]$。上界用 Cauchy，所得两份对数矩分别用 (2) 的 $t=2u$ 和 (3)。取 $|u|\le1/2$。扣去全格中心至多再乘绝对常数，$C''$ 仍独立于 $K$。

加入 (5)，先选 $K$ 充分大使含 $M$ 的系数至多 $1/2$，再选 $M$ 足够大支付其余各项。起始的 $n<C_r K$ 用 $a_n$ 的下界及 $U_n$ 的固定模界，扣一次项后的误差至多 $C_K u^2$，可同时计入。最后取固定 $u_*$ 足够小使 (7) 至多 $1/4$。递推闭合，证明 (1)。

## 任意趋于无穷的盒数

取[多小盒试验](moderate.md)的 $I\subset[0,k)^3$，$k\to\infty$，不用限制 $n$ 的增长速度。只要求
$$
                         |\theta|a_n\le C k^{-3/2}.
$$
则仍有
$$
   \boxed{\quad
     \left\|\frac{E[e^{\theta\sum_{i\in I}U_i}\mid\mathcal G]}
                         {E e^{\theta\sum_{i\in I}U_i}}
                  -\frac{e^{\theta\sum_{i\in I}B_i}}
                         {E e^{\theta\sum_{i\in I}B_i}}\right\|_1
                       \longrightarrow0 .
    \quad}                                                          \tag{8}
$$
事实上令 $u=\theta a_n$，对数条件矩扣去确定项及所列一次项后就是 $\sum_{i\in I}H_{n,i}(u)$。其 $\psi_1$ 范数至多 $C M k^{5/2-3\alpha/2}=o(1)$，归一化预测和则由 (1) 的上游[高指数尾](tail.md#结论)有全部固定参数的一致指数矩。确定项在归一化时相消，用 Cauchy 即得 (8)。这里不再要求 $|\theta|\le C k^{-11/8}$。即使实际的单盒原始实倾斜参数无界也可使用。
