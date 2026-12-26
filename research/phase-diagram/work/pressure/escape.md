# 大的最近邻响应需要横向二点的位移逃逸

**研究推导，待复核。** 三维最近邻各向同性单位球面，固定 $N\ge3$。逆温在正紧区间 $J$，令 $Z=J\cap\{m=0\}$，不预设其中任何一段属于发散集。同时考虑下列两种尺度，各条结论分别成立。
$$
 \begin{array}{c|c}
     \text{固定场} & h_j=2^{-j},\quad t_j=P_\beta(h_j)\\
     \text{固定增压} & t_j=2^{-j},\quad h_j=b_\beta(t_j) .
 \end{array}
$$
设 $M_j=M_\beta(h_j)$，$R_j=(h_jM_j)^{-1/3}$，$T_{h_j}$ 为横向二点，$\chi_j=M_j/h_j$。定义
$$
   W_j(\beta)=\frac{|d(\beta,h_j)|}{\sqrt{t_j}},\qquad
   q_j(\beta,b)=\frac1{\chi_j}
        \sum_{|x|_\infty>bR_j}T_{h_j}(x).
$$

## 两种尺度的结论

对每个固定 $1\le b<\infty$，
$$
 \boxed{\quad
  \lim_{\eta\downarrow0}\limsup_{n\to\infty}
     \frac1n\sum_{j=1}^n\int_Z W_j(\beta)\,
             \mathbf1_{\{q_j(\beta,b)\le\eta\}}\,d\beta=0 .
        \quad}                                                      \tag{1}
$$
更精确地，(1) 内层的上极限在取遍 $b$ 后的上确界仍随 $\eta\downarrow0$ 趋零。$N=3,4$ 时还可把平均换成单项的 $\limsup_{j\to\infty}$。因此，若 $W_j$ 的温度积分平均上极限为正，则有 $\eta_0,c>0$ 使对任意固定的 $b$，
$$
          \limsup_n \frac1n\sum_{j=1}^n
              |\{\beta\in Z:q_j(\beta,b)>\eta_0\}|\ge c.
$$
这是横向二点有正比例质量跑到任意大固定倍半径以外。只让二阶矩被少量远端质量抬高不够。

对每个固定 $K$，由二阶矩上界 $q_j(\beta,b)\le6\xi(h_j)^2/(bR_j)^2$，得
$$
    \boxed{\quad
     \lim_{n\to\infty}\frac1n\sum_{j=1}^n\int_Z W_j(\beta)
             \mathbf1_{\{\rho(h_j)\le Kt_j^{1/3}\}}\,d\beta=0.
             \quad}                                                \tag{2}
$$
这里 $\rho=hM\xi^2$。不要求 $\rho$ 在别的尺度满足任何上界。固定场时在 $\mathcal D_N\cap Z$ 有 $h_j^{8/11}\overline V(\beta,h_j)\lesssim W_j$，由[弱场下界](../disorder/average.md)。固定增压时 $\sqrt{t_j}\,|\partial_\beta\log b_\beta(t_j)|\asymp W_j$。因此两项都适用 (1)–(2)。

## 控制一个尺度上亏额小的温度

记 $B_j(B)$ 为边长 $\lfloor B R_j\rfloor$ 的立方盒，$B$ 是固定正整数。取整只在 $j$ 充分大后使用。依[局部增压](window.md)定义
$$
                  \lambda_j(\beta,B)=
                      1-L_{\beta,B}(h_j)/t_j .
$$
先证明不取场平均的估计，
$$
      \lim_{\delta\downarrow0}\sup_{B\ge1}\limsup_{j\to\infty}
            \int_Z W_j\mathbf1_{\{\lambda_j(\beta,B)\le\delta\}}\,d\beta
                        =0.                                        \tag{3}
$$
上确界在 $j$ 的上极限之外。令 $D$ 为[零场曲率极大函数](level.md#不限倍数的变化)，$A_j=h_j M_j-t_j$。由[压强支撑面 (7)](budget.md#温度窗内实际负部的上界)取步长 $\sqrt{A_j/D}$，有
$$
                    W_j\lesssim \sqrt{D A_j/t_j}\le\sqrt D .                        \tag{4}
$$
$\sqrt D$ 局部可积。先限制在 $D\le H$ 的部分，$H$ 固定。再删去任意小测度的集合，使[局部变温 (4)](window.md#小盒和变温同时铺满)对所取的 $B$ 在 $h_j$ 处有一致余项。用 Egorov 即可，不要求各 $B$ 共用同一个删去集合。因 $n(\beta)\le H$，在所余 $\lambda_j\le\delta$ 的温度 $x$ 上，当 $j$ 足够大、$|z|\le\sqrt{t_j(x)}$ 时有
$$
      P_{x+z}(h_j(x))\ge(1-2\delta)t_j(x)-C_H z^2 .                  \tag{5}
$$

固定 $w>0$，分别看 $d/\sqrt{t_j}\ge w$ 与 $d/\sqrt{t_j}\le-w$。若同号的两点为 $x,y$，沿响应方向从 $x$ 到 $y$，$r=|y-x|$，且 $r\le c_H w\sqrt{t_j(x)}$，则
$$
                  r\le C_H\delta\sqrt{t_j(x)}/w .                  \tag{6}
$$
这里 $w\le C\sqrt H$，可取 $c_H$ 充分小。固定场时，压强支撑面先给
$$
      t_j(y)-t_j(x)\ge3wr\sqrt{t_j(x)}-C_H r^2\ge0 .
$$
在 $y$ 用 (5) 取 $z=x-y$，得 $t_j(y)-t_j(x)\le C\delta t_j(x)+C_H r^2$，其中 $\delta<1/4$。两式合并得到 (6)。固定增压时，写 $t=t_j$。由同一压强支撑面，
$$
     3wr\sqrt t\le M_j(x)(h_j(x)-h_j(y))+C_H r^2 .
$$
若场差为正，在 $y$ 用 (5)，再用 $P_x(h_j(y))\le t h_j(y)/h_j(x)$，即得 $1-h_j(y)/h_j(x)\le2\delta+C_H r^2/t$。代入并用 $h_j(x)M_j(x)\le2t$ 得 (6)。场差非正时前式已排除不同两点。

由 (6)，上述同号集合的测度至多 $C_{H,J}\delta/w^2$。固定增压只需把 $J$ 分成长度 $c_H w\sqrt{t_j}$ 的小区间，每个小区间内该集合的直径有 (6) 上界。固定场要允许半径变化。此时由两点的支撑面及 (4) 得
$$
          |\sqrt{t_j(y)}-\sqrt{t_j(x)}|\le C_H |y-x| .
$$
确实在增压较大端用支撑面即得 $|t_j(y)-t_j(x)|\le C_H[r\sqrt{\max(t_j(y),t_j(x))}+r^2]$。故从各点半径 $c'_H w\sqrt{t_j(x)}$ 的区间取不交子族，五倍放大覆盖，选 $c'_H$ 足够小，每个放大区间内的集合各点均有相当半径且两两可用 (6)。每个放大区间内测度至多为原长的 $C_H\delta/w^2$ 倍。不交区间的总长有界，得证。正负两类合并，先令 $\delta\to0$，再送 $w\to0$、令删去的测度趋零、送 $H\to\infty$，由 (4) 即有 (3)。

## 不需要小场磁化积分的一致性

在一个固定温度沿两种尺度分别作以下计数。记
$$
       E_j(\epsilon)=M_j^{-1}\int_0^{\epsilon h_j}\chi(s)\,ds .
$$
对于固定 $\zeta,\lambda>0$，
$$
       \lim_{q\to\infty}\limsup_n\frac1n\#
         \{j\le n:A_j/t_j>\zeta,\ E_j(2^{-q})>\lambda\}=0 .        \tag{7}
$$
两个尺度均满足 $1/2\le h_{j+1}/h_j\le2^{-1/2}$，由 $1\le hM/P\le2$。故
$$
                E_j(2^{-q})\le C\sum_{k\ge j+q} M_k/M_j .
$$
称 $A_j/t_j>\zeta$ 的指标为选中。取仅依赖 $\zeta$ 的整数 $l$，使 $2^{-l/2}$ 充分小，则每个选中指标满足 $M_{j+l}\le\tau M_j$，其中 $0<\tau<1$。这是因为
$$
     (h_j-h_{j+l})M_{j+l}\le t_j\le h_jM_j/(1+\zeta).
$$
故 $k\ge j$ 时 $M_k/M_j\le C_\zeta e^{-c_\zeta N(j,k)}$，$N(j,k)$ 为 $[j,k)$ 中选中指标的数目。每隔 $l$ 个选中指标取一个即可。

固定正整数 $D_0$。满足 $N(j,j+q)<D_0$ 的选中指标 $j\le n$ 至多 $D_0(1+n/q)$ 个，分成长度 $q$ 的段看每段最后 $D_0$ 个选中指标即可。对其余选中指标，把上述双和按 $k$ 先固定。若 $k\le C_0 n$，则 $N(j,k)\ge D_0$，且随选中的 $j$ 后退而严格递增，故对 $j$ 的和至多 $C_\zeta e^{-c_\zeta D_0}$。对 $k>C_0 n$，利用 $M_k\le C2^{-\alpha k/2}$、$M_j\ge c2^{-n}$，取 $C_0>4/\alpha$ 后双和为 $o(1)$。上界来自[未磁化端点](../anisotropy/combine.md)，下界用 $M(h)\gtrsim h$。故 (7) 的内层上极限至多
$$
             D_0/q+C_{\zeta,C_0}\lambda^{-1}e^{-c_\zeta D_0}.
$$
依次送 $q,D_0$ 至无穷即得。此处允许在 $m=0$ 的温度积分，使用频率上界一作支配。

## 代入位移尾

由 (4)，在 $A_j/t_j\le\zeta$ 的部分，积分至多 $C\sqrt\zeta\int_J\sqrt D$。其余部分可由 (7) 及可积支配，在平均中去掉 $E_j(2^{-q})>\lambda$，只须先固定 $\lambda$ 再取 $q$ 充分大。对 $q_j(\beta,b)\le\eta$ 的点，
$$
       \theta_{h_j}(B_j(B))\le \eta+C b/B .
$$
固定 $\delta>0$，取 $\lambda$ 充分小，固定上述 $q$ 后再取 $\eta$ 充分小、$B/b$ 充分大。[有限集的增压误差 (1)](fill.md#结论)使所余部分全有 $\lambda_j(\beta,B)\le\delta$。现在 (3) 给 (1)，因为其中的上确界允许 $B$ 随 $b$ 选定。$N=3,4$ 时直接用该文 (2)，无需 (7)。最后，关于逃逸集合测度的断言由 (4) 的可积支配直接得到。
