# 线段多项式的最高次系数

**研究推导，待复核。** 采用[等时交换子的线段公式 (8)–(9)](geodesic.md#时间零与线段内的核)及其记号。这里 $l\ge1$ 是奇自旋，$d>l+1$，$a=(d-l)/2>1/2$，$\nu=2a-3/2$。令
$$
             W=1-s^2,\qquad R=r\sqrt W,\qquad
             \mathcal E=R\partial_R,\qquad n=l-1 .
$$
在 $R>0$ 上置
$$
          H(R)=\int_0^\infty M^{2a-1}m(M)\,
                         \mathcal B_{\nu+l}(MR)\,dM .                \tag{1}
$$
按径向测试理解，远端由[反复分部积分](geodesic.md#时间零与线段内的核)控制。这篇只做一项代数计算，以便不用预设 $m$ 按质量齐次。

## 结论

式 (8) 的 $F$ 满足
$$
               F(r,s)=W^a p_s(\mathcal E)H(R),
$$
$p_s$ 是 $s$ 的次数不超过 $n$ 的多项式，每个系数是 $\mathcal E$ 的多项式。若 $G(s)$ 的最高次系数为 $g_l>0$，则
$$
       \boxed{\quad
         [s^n] p_s(\mathcal E)=
                 \frac{g_l}{2(\nu+1)_l}
                       \frac{(3/2)_n(2a-1)_n}{n!}>0 .
                \quad}                                              \tag{2}
$$
特别这个系数与 $\mathcal E$ 无关。若 $\partial_s|_r F$ 在任一 $s$ 开片和所有 $r>0$ 上为零，则必有
$$
                          H(R)=C R^{1-d}.                           \tag{3}
$$

## 多项式的次数

由[归一的 Bessel 级数](geodesic.md#初级三点的一个实参数)，写 $z=MR$ 时有
$$
 \begin{aligned}
      \mathcal B_{\eta-1}(z)
            &=(1+\mathcal E/(2\eta))\mathcal B_\eta(z),\\
      z^2\mathcal B_{\eta+1}(z)
            &=-2(\eta+1)\mathcal E\mathcal B_\eta(z).
 \end{aligned}
$$
所以 $(MR)^{2p}\mathcal B_{\nu+j}(MR)/(\nu+1)_j$ 是 $\mathcal B_{\nu+l}(MR)$ 乘 $\mathcal E$ 的多项式算子。把多项式自变量暂写成 $-2a-2z_0$，其值为
$$
        \frac{4^p(a+z_0)_p}{(\nu+1)_l}
                        (a-1/2-z_0+j-p)_{l-j+p}.                   \tag{4}
$$
确实先降低 $p$ 次，遇到 $z^{2h}\mathcal E=(\mathcal E-2h)z^{2h}$，再将阶数 $\nu+j-p$ 提到 $\nu+l$。这一常系数算子关系在 (1) 的分布中成立。

对 $R=r\sqrt W$，保持 $r$ 的微分为
$$
         \partial_s\big|_r=\partial_s\big|_R-\frac{s}{W}\mathcal E .
$$
设 $m=j-1-2p$ 是本项中的整数次数。从 $W^{a-1+j-p}G^{(j)}$ 出发，每次微分把 $W$ 的指数降一，用 $\mathcal E=-2a-2z_0$ 时剩余多项式按
$$
       f\longmapsto W f' -2s(j-1-p-z_0-i)f
$$
变换，$i$ 是已作微分的次数。故最后剩 $W^{a+p}$，约掉 $W^a$ 后 $s$ 的次数至多 $l-j+m+2p=n$。最高次系数除 $g_l l!/(l-j)!$ 外为
$$
                    (-1)^{m+p}(l-2z_0)_m .                         \tag{5}
$$
这是因为第 $i+1$ 次的最高次乘数是 $-(l+j-2-2p-2z_0-i)$，另有 $W^p$ 的符号。这里只在多项式上代入自由变量，没有对真实 $H$ 作 Mellin 展开。

## 一次变元代换和两次系数求和

写
$$
           b=a+1/2-z_0,\quad c=a+z_0,\qquad
           T=l-2z_0=n+1/2+b-c .
$$
合并 (4)–(5) 及[横向缩并 (6)](geodesic.md#取横向矢量的系数)，将最高次系数乘 $2(\nu+1)_l/g_l$，得到
$$
 S_n=\sum_{m+2p\le n}
   \frac{(-1)^m(3/2)_{m+p}}{m!p!}\,
        \frac{(3+m+2p)_{n-m-2p}}{(n-m-2p)!}
          (T)_m(c)_p (b+m+p)_{n-m-p}.                             \tag{6}
$$
先令 $z_0$ 取实且 $b>3/2$。取 $X\sim\mathrm{Beta}(3/2,b-3/2)$，故
$\mathbb E X^j=(3/2)_j/(b)_j$。用 $t$ 在零处的幂级数，(6) 等于
$$
 \begin{aligned}
 S_n&=(b)_n[t^n](1-t)^{-3}\,
    \mathbb E\left[
       (1+t X/(1-t))^{-T}
       (1-t^2X/(1-t)^2)^{-c}\right]\\
    &=(b)_n[t^n](1-t)^{T+2c-3}
       \mathbb E\left[(1-tY)^{-T}(1-2t+t^2Y)^{-c}\right],
                          \qquad Y=1-X .
 \end{aligned}                                                       \tag{7}
$$
第一行按两个括号展开，余下的 $(1-t)^{-3-m-2p}$ 恰给 (6) 中的第二个商。

在第二行的实积分作 $Y'=Y(1-t)/(1-tY)$，取实 $|t|$ 充分小。令 $D=1-t+tY'$，则
$$
    Y=Y'/D,\quad 1-tY=(1-t)/D,\quad
               1-2t+t^2Y=(1-t)(1-2t+tY')/D .
$$
Beta 密度连同 Jacobian 相对于同参数的 $Y'$ 密度正好多出 $(1-t)^{3/2}D^{-b}$。由于 $T+c-b=n+1/2$，以 $X=1-Y'$ 重写 (7)，得
$$
    S_n=(b)_n[t^n](1-t)^{-3/2}
         \mathbb E\left[(1-tX)^{n+1/2}
                          (1-t X/(1-t))^{-c}\right] .              \tag{8}
$$

令前后两个括号各取 $k,j$ 次，使用
$$
   (-n-1/2)_k(3/2+j)_{n-j-k}
             =(-1)^k(3/2)_n/(3/2)_j .
$$
于是
$$
   S_n=(b)_n(3/2)_n
        \sum_{j=0}^n\frac{(c)_j}{j!(b)_j}
          \sum_{k=0}^{n-j}
            \frac{(-1)^k(3/2+j)_k}
                   {k!(n-j-k)!(b+j)_k}.
$$
内和是 $(b-3/2)_{n-j}/((n-j)!(b+j)_{n-j})$，例如对
$Z\sim\mathrm{Beta}(3/2+j,b-3/2)$ 展开 $(1-Z)^{n-j}$ 即得。最后
$$
       S_n=(3/2)_n\sum_{j=0}^n
                  \frac{(c)_j(b-3/2)_{n-j}}{j!(n-j)!}
            =(3/2)_n\frac{(2a-1)_n}{n!}.
$$
由 (6) 这是多项式恒等式，不再限制 $z_0$。证得 (2)。

## 一个开片即得幂次

若 $\partial_s|_r F=0$ 于所述开片，换 $r$ 为 $R$ 后有分布等式
$$
         W(\partial_s p_s)(\mathcal E)H
                       -s(\mathcal E+2a)p_s(\mathcal E)H=0 .
$$
对 $R$ 先取任意紧支测试，这就是 $s$ 的多项式恒等式。比较 $s^{n+1}$ 的系数，由 (2) 得
$(\mathcal E+2a+n)H=0$。$2a+n=d-1$，在 $\log R$ 上解一阶常系数方程即为 (3)。这一论证不需要将内段零传播到任一端点。
