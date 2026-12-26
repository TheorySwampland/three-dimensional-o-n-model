# 一枚普通磁腿的复角与预解式

**原格推导，待复核。** 用[单点 Bessel 比的矩](../mirror/feedback.md#schur-范数的精确值)及[半步逆转移](../energy/inverse.md)。不改真实竖向 Fourier 权。在另一端不测本点时，可以取得分数逆步的端点并再省一个可和因子。另一端不需要是角乘子或能量受限的算子。

## 结论

在最大度四的有限横图上，令
$$
 U=\exp\Big(\frac12\sum_{ij}J_{ij}\cos(\theta_i-\theta_j)\Big),\quad
 V=\bigotimes_i v(N_i),\quad N_i=-i\partial_{\theta_i},\quad
 v(n)=I_{|n|}(\beta)/I_0(\beta),\quad A=\frac{U V U}{\|U V U\|}.
$$
横边各一次，$|J_{ij}|\le\beta\le12/25$，$\beta>0$。取固定 $\Lambda>0$，$P=\mathbf1_{A\ge e^{-\Lambda}}$，$Z_i=e^{i\theta_i}$。固定一点 $i$，令 $Y$ 为该点以外及任意辅助空间上的收缩。下列各算子统称 $K$：
$$
       A^{-1}Z_i^{\pm1} A,\qquad
       A^{-1}D_i,\qquad
       D_i=U V d(N_i) U/\|U V U\|,\qquad
       d(n)=I_{|n|}'(\beta)/I_{|n|}(\beta).
$$
$D_i$ 是一条真竖键的强度导数，竖核归一化和首值分母在求导时固定。对每个 $K$ 及其伴随，$KP$ 一致有界。对 $0<t\le1$ 设
$$
  h=\log(1/t),\qquad b_c(t)=\exp[-c h/\log(2+h)].
$$
有
$$
 \boxed{\qquad
       \|P Y (A+t)^{-1} K P\|
        +t\,\|P Y(A+t)^{-2}K P\|
                    \le C t^{-1/2} b_c(t).
      \qquad}                                                        \tag{1}
$$
这里只在 (1) 中对列出的 $K$ 取界，反向次序由取伴随得到。常数只依赖 $\beta,\Lambda$。[竖边强度](../mirror/temperature.md)的温区包含各向同性自由磁化率端点。

## 相反移位的合并

写 $b=\beta/2$，$s_n=v(n)/v(n+1)$，$u_n=1/s_n$ 对 $n\ge0$ 定义。单点动量函数 $f$ 取 $s_n,1/s_{n-1},d(n)$，其中前两式的 $s$ 按全部整数定义。正负半轴上 $f(\pm n)$，$n\ge1$，都可写为
$$
          a n+b_0 + \int_{[0,1]} t^{n-1}\,d\mu(t)                    \tag{2}
$$
且 $\mu$ 为有限有符号测度。事实上 $s_n=(n+1)/b+u_{n+1}$，$s_{-n-1}=u_n$，$d(n)=n/\beta+u_n$。对 $u_n$ 用前引[单项式乘子论证](../mirror/feedback.md#schur-范数的精确值)中
$|\sum c_n u_n|\le C_\beta\|\sum c_n x^n\|_{L^2[0,1]}$
及 Riesz 表示。下标从 $n-1$ 起是为了容纳 $s_{-n}=u_{n-1}$。零处单列。

以 $\Delta f(m)=f(m+1)-f(m)$。给定 $\delta>0$，任意 $k\ge0$ 和整数 $p,r$，$0\le r\le k/2$，有
$$
 |\Delta^k f(p-r)| \le C_\delta^{1+|p|+r}(1+\delta)^k .                \tag{3}
$$
把 $f(n)$ 换成 $f(-n)$ 也成立。若 $p-r\ge1$，直接在 (2) 中取差分。否则令 $l=1-p+r$。在
$\sum_{j=0}^k(-1)^{k-j}\binom{k}{j}f(p-r+j)$
中，$j<l$ 的项只需线性增长及
$\sum_{j\le l}\binom{k}{j}\le C_\delta^{1+l}(1+\delta)^k$。
对 $j\ge l$ 的一次多项式可补齐再减掉前段。积分项用
$$
    \left|\sum_{j=l}^k (-1)^j \binom{k}{j}t^{j-l}\right|
                       \le \binom{k}{l}\qquad(0\le t\le1),
$$
这是 $(1-t)^k$ 的 Taylor 余项，$l>k$ 时和为空。由此得 (3)。

## 临界的半次权

令 $S$ 为 $i$ 及其全部邻点，$E$ 取 $U$ 中碰到 $S$ 的边，写
$$
          A=E R E,\qquad
          R=V_S\otimes R_0,\qquad
          R_0=T_{\bar S}/\|U V U\| .
$$
$T_{\bar S}$ 指删去 $S$ 后的未除首值转移。$E,E^{-1},R_0$ 一致有界。上面列出的 $K$ 依次为
$U^{-1}Z_i^\ell f(N_i)U$，其中 $\ell=1,-1,0$。这可先将公式乘回 $A$ 检验。因为只用本点的动量，$K$ 支在 $S$。其伴随也只有固定移位、一次以内的动量增长和有界光滑乘子，故 $KP,K^*P$ 一致有界，可用 $P=A(A^{-1}P)$ 并切开 $S$ 验证。

写 $B=\sum_{j\sim i}J_{ij}\cos(\theta_i-\theta_j)$，$W_S=\sum_{j\in S}|N_j|$。在本地 Fourier 基中定义
$$
   L=V_S^{-1/2} Z_i^\ell e^{-B} f(N_i)e^B V_S .
$$
对任意 $\rho>\log 2$ 存在 $a>0$ 使
$$
                     \|e^{a W_S-\rho |N_i|}L\|\le C .               \tag{4}
$$
这里没有把 $L$ 本身当作有界算子。

为证 (4)，先合并两份指数在每条边上的两种有向次数 $n_j^\pm$，正向指 $i$ 上加一。置
$$
 n_j=n_j^++n_j^-,\qquad k=\sum n_j,\qquad
 r=\min(\sum n_j^+,\sum n_j^-),\qquad m=k-2r .
$$
设正向次数更多，反向情形反射 $i$ 及全部邻点的角，按 $f(-n)$ 估计。输入荷 $p$，输出荷 $q$。则 $q_i=p_i+\ell+m$，$q_j=p_j-n_j^++n_j^-$。把每个有向次数在 $e^B$ 和 $e^{-B}$ 间的分派求和，得到系数，除去不影响模的符号，
$$
   \prod_j\frac{(J_{ij}/2)^{n_j}}{n_j^+!n_j^-!}
                              \ \Delta^k f(p_i-r).
$$
这是正、负两种差分各作相应次数，负差分是正差分移一格再取负。合并前的展开对每个固定输入、输出绝对收敛。

记 $|p|=\sum |p_j|$。因 $v(n)\asymp b^{|n|}/|n|!$，$|q|\le |p|+1+2k$，竖向权与 $b^k$ 的合并至多为
$$
       C^{1+|p|}\frac{\sqrt{\prod |q_j|!}}{\prod |p_j|!}
         \le
       C_\delta^{1+|p|}(1+\delta)^k
         \frac{\sqrt{m!\prod_{j\sim i} n_j!}}{\sqrt{\prod |p_j|!}} .
$$
最后一步逐点用
$\binom{h+d}{d}\le(1+\delta)^h(1+1/\delta)^d$
并吸收 $|\ell|\le1$。再有
$$
   \frac{\sqrt{m!\prod_j n_j!}}{\prod_j n_j^+!n_j^-!}
     =\sqrt{\frac{k!}{\prod_j n_j!}}\sqrt{\frac{m!}{k!}}
                              \prod_j\binom{n_j}{n_j^-}
     \le 2^k\,\frac{(1+\delta)^k C_\delta^r}{\sqrt{(2r)!}} .
$$
后一式中 $j$ 只遍历至多四邻。结合 (3)，乘入 (4) 的权后可用
$$
       C_{\delta,\rho}^{1+|p|}\frac{1}{\sqrt{\prod |p_j|!}}\,
       \frac{C_{\delta,\rho}^{r}}{\sqrt{(2r)!}}\,
       \left(2 e^{2a-\rho}(1+\delta)^3\right)^k
$$
控制。先选 $a,\delta$ 使括号小于一，每个 $k$ 仅多项式个有向次数表，故按全部矩阵元绝对和求和得 (4)。

## 只转动另一端的一个角

取 $\log2<\rho$ 使 $4\beta\sinh\rho<\pi/2$。可行是因为在 $\rho=\log2$ 时左端至多 $1.44$。对 $w=\pm\rho$ 写 $E_w=e^{wN_i} E e^{-wN_i}$，这是移到复角 $\theta_i-iw$ 的乘子。于是
$$
               \Re E_w^2\ge c I .
$$
更一般地，对 $|\Re w|\le\rho$ 有同一界。由此得
$$
 \left\| e^{wN_i} R^{1/2}E(A+t)^{-1} e^{-wN_i}\right\|
  =\left\|(R^{1/2} E_w^2 R^{1/2}+t)^{-1} R^{1/2}E_w\right\|
                      \le C t^{-1/2}.                             \tag{5}
$$
证明时先在纯虚 $w$ 上移动因子，再对有限本点荷矩阵元全纯延拓。右端算子的分母 $M$ 有
$\Re M\ge cR+t$，取伴随解 $M^*v=u$，得
$t\|v\|^2+c\|R^{1/2}v\|^2\le\|v\|\|u\|$。
这证明 (5)。把 $t$ 换到半径 $t/2$ 的复盘仍成立。$Y^*$ 与 $N_i$ 交换，且 $\|e^{\pm\rho N_i}P\|\le C$，后者由 $P=A(A^{-1}P)$、$A=ERE$ 及 $V_S$ 的阶乘尾可见。故
$$
   \big\|P Y(A+t)^{-1} E R^{1/2}e^{\rho|N_i|}\big\|\le C t^{-1/2} .
$$
只需按 $N_i$ 正负投影分开取 (5) 的伴随。

最后有
$$
       K P= E R^{1/2}\big(L\otimes R_0^{1/2}\big) E A^{-1}P ,
$$
按 $W_S$ 的输出截断理解。事实上 $E^{-1}K E=Z_i^\ell e^{-B} f(N_i)e^B$，且 $V_S^{1/2}L$ 是有界的。对 $W_S>M$ 的部分，(4)、(5) 给 $C e^{-a M}t^{-1/2}$。对其余部分将 $E R^{1/2}$ 写为 $A E^{-1}R^{-1/2}$，此处 $R_0^{-1/2}$ 与 $R_0^{1/2}$ 相消，$V_S^{-1/2}$ 只在 $W_S\le M$ 取上界，代价至多 $\exp(C(M+1)\log(2+M))$，而 $(A+t)^{-1}A$ 一致有界。取 $M$ 为 $h/\log(2+h)$ 的充分小固定倍数取整即得首项。上述界在 $t$ 的小复盘不变，再用 Cauchy 估计即得第二项。这里的外端不测本点至关重要，(1) 不是 $\|A^{-1/2}KP\|$ 的估计。
