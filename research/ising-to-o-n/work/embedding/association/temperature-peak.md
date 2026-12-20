# 荷二次幂上界下的温度刚性与三荷饱和

三维最近邻零场铁磁 XY，取普通自由盒的热力学极限。以下 $\beta_\chi\le\beta\le\gamma\le\beta_m$，逆温度记在下标。写
$$
 \begin{gathered}
   G_\beta(x)=\langle z_o\bar z_x\rangle_\beta,\qquad
   k_{m,\beta}(r)=\langle z_o^m\bar z_{r e_1}^m\rangle_\beta,\qquad
   g_\beta=k_{1,\beta},\\
   X_{\beta,R}=\sum_{x\in Q_R}G_\beta(x),\qquad
   Y_{\beta,R}=\sum_{x\in Q_R}\langle z_o^2\bar z_x^2\rangle_\beta,\qquad
   r_j=2^j,\qquad D_{\beta,j}=r_j^{-3/2}X_{\beta,r_j}.
 \end{gathered}
$$
$Q_R$ 为原点半径 $R$ 的立方盒。以下仅假设上端满足
$$
                   Y_{\gamma,R}=R^{o(1)}.                              \tag{1}
$$
若 $\gamma=\beta_\chi$ 且所有尺度极限的四点均满足 Wick 分解，则 (1) 由[荷二增长判据](../../large-charge/chargecriterion.md)成立。下文的纪录比较本身不需要高斯性。

## 纪录比较

固定 $0<\sigma<1/2$。取 $n$ 使
$$
     D_{\beta,n}\,2^{-\sigma n}=
                   \max_{0\le l\le n}D_{\beta,l}\,2^{-\sigma l}.
$$
令 $L_n=2+n Y_{\gamma,2^{2n}}$。存在常数 $C<\infty$，使所有充分大的上述纪录都满足
$$
  \boxed{\qquad
      1\le\frac{g_\gamma(r_n)}{g_\beta(r_n)}\le L_n^{C}=2^{o(n)} .
  \qquad}                                                            \tag{2}
$$
并且对某个 $n-C\log_2 L_n\le j\le n$，在**整个** $[\beta,\gamma]$ 上同时有
$$
 \boxed{\quad
  L_n^{-C}\le r_j^3\sqrt{k_{3,s}(r_j)g_s(r_j)}
                      \le r_j^3 k_{2,s}(r_j)\le L_n^{C},
     \qquad \beta\le s\le\gamma .
 \quad}                                                              \tag{3}
$$
常数可依赖两个温度和 $\sigma$。特别地，对 (2) 的半径，$\int_\beta^\gamma \partial_s\log g_s(r_n)\,ds=O(\log L_n)$，积分取几乎处处导数即可。这只用单调函数的导数积分不超过总增量，允许有奇异增量。


### 证明

以下不标温度的一律取 $\beta$。写
$$
 \alpha_l=r_l^{3/2} A(r_l e_1),\qquad
 t_l^*=\frac{A(r_l e_1)}{g(r_l)},\qquad
 w_l=r_l^3 k_2(r_l),\qquad
 V_l=r_l^3\sqrt{k_3(r_l)g(r_l)} .
$$
$A$ 为[普通无限臂的一访概率](../../xy-threshold/dormant/residence.md)。固定 $0<q<1/4$。由该文 (1) 和 $G,K$ 的温度单调性，
$\alpha_l^2+w_l\lesssim Y_{\gamma,r_l}$，从而
$$
             1+\sum_{l\ge0}2^{-q(l-n)_+}(\alpha_l^2+w_l)
                              \lesssim L_n .                          \tag{4}
$$
事实上前 $2n+1$ 项显然，尾部用 (1) 给出的 $Y_{\gamma,r_l}\le 2^{ql/4}$。

取 $\rho=5/4$，称 $i$ 为磁纪录若 $X_{r_i}/r_i^\rho$ 创从头起的历史纪录，允许平手。由[两尺度界及其闭带推广](../../infrared/sharpness/extension.md)，
$$
       c2^{-(n-l)/2}D_n\le D_l\le 2^{-\sigma(n-l)}D_n
                      \qquad (0\le l\le n),                           \tag{5}
$$
右边出自 $n$ 的选取。因此 $n$ 也是磁纪录。每个充分大的磁纪录 $i\le n$ 都满足
$$
      g(r_i)\asymp D_i/r_i^{3/2},\qquad
      \frac{c L_n^{-C}}{1+\max_{l\le i}D_l}\le t_i^*
                           \le C\frac{\sqrt{L_n}}{D_i}.               \tag{6}
$$
第一式由[磁纪录的局部比较 (4)](peak.md#两个磁化率纪录之间)，所需的 $X_{r_i}\ge2X_{r_{i-1}}$ 仍成立。第二式左端用[任意跨壳比较 (1)](transit.md#结论)，从固定尺度 $10$ 跳至 $i$，以 (4) 控制其加权和并用 $n\le L_n$。右端直接用 (4)。

选定大常数 $C_1$，令 $h=\lceil C_1\sigma^{-1}\log_2 L_n\rceil=o(n)$，取不超过 $n-h$ 的最后一个磁纪录 $i$。写 $\nu=3/2-\rho>0$。则
$$
 c2^{-h/2}D_n\le D_{n-h}
       \le 2^{-\nu(n-h-i)}D_i\le2^{-\nu(n-h-i)}2^{-\sigma h}D_n .
$$
故 $n-i\lesssim h$。又 $1+\max_{l\le i}D_l\lesssim 2^{-\sigma h}D_n$，由 (5) 及 $D_0\ge1$。代入 (6) 即得
$$
                      t_n^*/t_i^*\lesssim L_n^{C+1/2}2^{-\sigma h}.
$$
取 $C_1$ 充分大，便满足[三荷检测 (5)](third-peak.md#平面上的窗口)的固定小常数条件。应用该文 [(7)](third-peak.md#在窄带以外隔离三荷)，其参数
$$
 B=1+\sup_{l\ge0}2^{-q\,{\rm dist}(l,[i,n])}\alpha_l\lesssim\sqrt{L_n},
 \qquad m=\lceil C_0(1+n-i+\log_2 B)\rceil=O(\log L_n)
$$
满足 $i\ge2m$。这里仅调用该文从局部两纪录得 (5)–(8) 的部分，不用其中另外的全尺度 Wick 假设。于是
$$
                          V_j\ge L_n^{-C}
                       \qquad (i-2m\le j\le i-m).
$$
任取其中一个 $j$。$V_j$ 随逆温度不减，$V_j\le w_j$ 来自[背景核的反向乘积界](../../switch/background.md#定理)，而 $w_{\gamma,j}\lesssim Y_{\gamma,r_j}$。这给出 (3)。由 $k_3$ 的温度单调性，
$$
       \frac{g_\gamma(r_j)}{g_\beta(r_j)}
                     \le\frac{V_{\gamma,j}^2}{V_{\beta,j}^2}\le L_n^C.
$$
最后 $g_\gamma(r_n)\le g_\gamma(r_j)$，$g_\beta(r_j)\le C D_j/r_j^{3/2}\le C2^{(3/2-\sigma)(n-j)}g_\beta(r_n)$，即得 (2)。

## 幂指数的传递

仍只假设 (1)。若下端有
$$
                 X_{\beta,R}=R^{3/2+\delta+o(1)},\qquad \delta>0 ,
$$
则在整个 $[\beta,\gamma]$ 上一致地有
$$
 \boxed{\quad
 \begin{aligned}
            X_{s,R}&=R^{3/2+\delta+o(1)},&
            g_s(R)&=R^{-3/2+\delta+o(1)},\\
          k_{2,s}(R)&=R^{-3+o(1)},&
          k_{3,s}(R)&=R^{-9/2-\delta+o(1)} .
 \end{aligned}\quad}                                                   \tag{7}
$$
每个固定的 $s$ 还有 $A_s(R e_1)=R^{-3/2+o(1)}$。

确实，取 $0<\sigma<\delta$。由 $\log_2(2^{-\sigma n}D_{\beta,n})=(\delta-\sigma)n+o(n)$，任意充分大的 $n$ 前后都有相距 $o(n)$ 的上述纪录。更明确地，对每个固定 $\epsilon>0$，从 $(1-\epsilon)n$ 以前取得的最大值小于第 $n$ 项，从 $n$ 以前取得的最大值小于第 $\lfloor(1+\epsilon)n\rfloor$ 项。同样，每个充分大的 $n$ 前后都有相距 $o(n)$ 的 (3) 指标。

在纪录点由 (2)、(6) 得 $g_s(r_n)=r_n^{-3/2+\delta+o(1)}$。两侧纪录及轴向单调性给出全半径的结论。$X_{s,R}$ 下界来自下端，上界用 $G_s(x)\le g_s(|x|_\infty)$ 在壳上求和。代入 (3) 即得其中指标处的 $k_{2,s},k_{3,s}$ 的幂指数，再用轴向单调性插值。这些单调性只要求相应谐波的转移正性。最后在每个固定 $s$ 重做 (6)，用 $X_{s,R}$ 的指数定位该温度的纪录，得到这些纪录上 $t_n^*=r_n^{-\delta+o(1)}$，由[一访的轴向单调性](relative.md#以访问概率抽点)补齐全部半径。

故 (7) 的每个读数的对数在整个温区的总变差均为 $o(\log R)$。特别地，若区间两端磁化率盒和的幂指数不同而下端指数严格超过 $3/2$，则上端 $Y_{\gamma,R}$ 必有严格正的上增长指数。此结论本身未排除幂指数保持相同的情形，也未证明磁化率盒和的幂指数存在。
