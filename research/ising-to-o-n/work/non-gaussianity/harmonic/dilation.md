# 平均不同磁场强度以后，弱轴的负亏损只付严格小于二倍的强轴亏损

**研究推导，待复核。** 首先是一个有限图的两轴比较。用它在[全实场宽度](width.md)内消去一访损失的平方根主项，并得到补偿后真实二次倾斜在中等偏差下的压强。严格小于二的常数用在三个分量；若只求一个全场的逐点比较，简单的谱上界已经足够。

## 两轴与一个幂平均

取实概率律 $\pi$，假设
$$
              \pi\exp(-\mathrm i x X+yY)
$$
有实多项式在复紧集上的一致逼近，逼近式在 $\Im x>|\Im y|$ 上无零点。并假设 $(X,Y)$ 和 $(-X,-Y)$ 同律，磁读数有界。称 $X$ 为强轴。对单位实向量 $n=(n_1,n_2)$ 令
$$
     D_n(h)=\tfrac12 h^2\pi(n_1 X+n_2Y)^2
                  -\log\pi e^{h(n_1X+n_2Y)},\qquad D_e=D_{(1,0)} .
$$
由强轴实根性 $D_e\ge0$。有绝对常数 $C$，以及
$$
                        3/2<p<2,\qquad 1<\kappa<2
$$
使对所有 $h\ge0,\ L\ge1$ 及全部单位 $n$，
$$
 \boxed{\begin{aligned}
    D_n(h)&\ge-C D_e(h),\\
    \int_1^L D_n(h\sqrt y)\,\frac{dy}{y^{1+p}}
       &\ge-\kappa\int_1^L D_e(h\sqrt y)\,\frac{dy}{y^{1+p}}
                                   -C L^{-p}D_e(h\sqrt L).
 \end{aligned}}                                                      \tag{1}
$$
特别可取 $n=(0,1)$。该方向的共轭对根可以在任意角度。

### 谱比较

按[两枚磁读数](../skew/triple.md#两枚磁读数)中的 [Helton–Vinnikov 表示](https://arxiv.org/pdf/1411.1661#page=1)，每个逼近式可写为
$$
                 P(x,y)=c_0\det(H+xI+yJ)
$$
其中 $H,J$ 实对称，$\|J\|_{\rm op}\le1$，取逼近充分好使 $H$ 可逆。令 $A=H^{-1}$，$T=n_1 I-\mathrm i n_2 J$，则 $\|T\|_{\rm op}\le1$。记 $AT$ 的特征值为 $\lambda_i$，$A$ 的奇异值为 $s_i$。将 $P(\mathrm i h n_1,h n_2)$ 与参数同时反号的式子相乘，再除以 $P(0,0)^2$，得
$$
                            \prod_i(1+h^2\lambda_i^2).
$$
取模的对数再扣除二次项，极限为 $-2D_n(h)$。这是在任意固定实紧区间上的一致收敛，因真实配分处处正。强轴上相应的扣除量是 $-\sum_i d(h^2s_i^2)$，其中
$$
                d(r)=r-\log(1+r).
$$

对任意复数 $w$，设 $r=|w|$，则
$$
        \log|1+w|-\Re w\le F(r),\qquad
        F(r)=\begin{cases}
                      r^2/2,&0\le r\le2,\\
                      r+\log(r-1),&r\ge2 .
              \end{cases}
$$
直接在 $[-r,r]$ 上最大化 $\frac12\log(1+2u+r^2)-u$ 即得。故逐项有 $F(r)\le C d(r)$。并且
$$
                  \sum_i d(t|\lambda_i|^2)
                         \le\sum_i d(t s_i^2),\qquad t\ge0 .
$$
确实两表降序后，前 $k$ 个模的积由 $k$ 次外幂的算子范数比较，$T$ 的外幂都为收缩。于是对数表的所有前缀和满足弱主序，而 $u\mapsto d(t e^{2u})$ 递增凸。也可把它写成 $(u-a)_+$ 的正积分，零特征值按 $-\infty$ 处理。即得 (1) 首行。

### 小于二的常数

有上述 $p,\kappa$ 使所有 $t\ge0$ 满足
$$
            \int_t^\infty F(r)r^{-1-p}\,dr
                     \le\kappa\int_t^\infty d(r)r^{-1-p}\,dr.         \tag{2}
$$
先取 $p=3/2$，记右边未乘常数的积分为 $B(t)$，左边为 $A(t)$。分部积分得
$$
 \begin{aligned}
     B(2)&=\frac{2-\log3}{3\sqrt2}
                          +\frac43\arctan(1/\sqrt2),\\
     A(2)&=\frac2{3\sqrt2}
                 +\frac23\log\frac{\sqrt2+1}{\sqrt2-1}.
 \end{aligned}
$$
因此 $2B(2)-A(2)>1/4$。例如用 $\log3<11/10$、
$\arctan(1/\sqrt2)\ge (1-1/6)/\sqrt2$、$\log(3+2\sqrt2)<9/5$ 即够。在 $0<r\le2$，$d(r)/r^2=\int_0^1 u/(1+ur)\,du$ 不增，故 $2d(r)\ge(9/10)F(r)$。于是 $0\le t\le2$ 时
$$
          2B(t)-A(t)\ge 2B(2)-A(2)-\sqrt2/10>0 .
$$
对 $r\ge2$，$F(r)-2d(r)=\log(r-1)+2\log(r+1)-r$ 在二处严格正、严格凹且趋于负无穷。因此 $2B-A$ 在二以后先增再减至零，始终严格正。比值 $A/B$ 在无穷处趋于一。将 $t$ 紧化到 $[0,\infty]$，比值连续依赖于 $p$ 在 $3/2$ 附近的变化，因零点用统一可积性、无穷处用 $F(r)/d(r)\to1$ 即可。故可选严格大于 $3/2$ 的 $p$ 和严格小于二的 $\kappa$。

若 $tL\ge1$，在 (2) 换元 $r=ty$，截去 $y>L$ 的右尾至多多付 $C L^{-p}d(tL)$，由 $d(r)\le r$ 及 $tL\lesssim d(tL)$。若 $tL<1$，直接在 $r\le1$ 用 $F(r)\le\kappa d(r)$，可预先提高 $\kappa$，因为 $F(1)/d(1)<2$。由此
$$
    \int_1^L F(ty)y^{-1-p}\,dy
        \le \kappa\int_1^L d(ty)y^{-1-p}\,dy+C L^{-p}d(tL).
$$
取 $t=h^2|\lambda_i|^2$ 求和，仅对右侧用谱比较，再取逼近极限，即为 (1)。从有限上端截断以后才取其他极限很重要。

## 一访损失

取[全实场宽度](width.md#结论)的三维最近邻零场单位球面、任意固定有限整数 $N\ge3$、偶周期磁化率端点的周期热力学极限、W 和可积二荷纪录。$M=v^\top Y$ 的一轴零场方差为一，$a=h^2/2$，$L(a)=\langle e^{h n\cdot M}\rangle_0$，$\epsilon(a)=1-(\log L)(a)/a$，$\mu=(\log L)'(a)$。以下 $n$ 为任意单位色向量，$\pi_h$ 表加 $h n\cdot M$ 后的实场律。记
$$
 D_B=\sum_i Y_i^\top B Y_i,\qquad
 \pi_h D_B=c_a h^2 n^\top B n,\qquad c_{0,R}=\lim_{a\downarrow0} c_a
$$
其中 $B$ 实对称无迹，均值式由旋转，$c_a$ 可用任意含场轴的差平方计算。记 $c=\lim c_{0,R}=\lim\alpha b_R/g_R$。则
$$
 \boxed{\qquad
    h\to\infty,\quad \epsilon(a)\to0
         \quad\Longrightarrow\quad
                 0\le c_{0,R}-c_a=o(\sqrt{\epsilon(a)}) .
         \qquad}                                                     \tag{3}
$$
与[一访亲和度 (4)](virtual.md#对全部场强的尾界)相比，这里给出小量；不要求 $a\epsilon(a)$ 有界。

### 一个小势

固定实单位向量 $b$，取
$$
                         B=I-Nbb^\top .
$$
在零场先乘 $e^{sD_B}$ 归一，记为 $\nu_s$。当 $s\ge0$，这只在 $b$ 轴施加负二次势和一个常数。任取 $e\perp b$ 作时间方向，[实锥](../../continuity/cone-source.md#实铁磁图)给 (1) 的假设，$X=e\cdot M,Y=b\cdot M$。以后用
$$
               \Delta_s(l)=\tfrac12 l^\top V_s l-\log\nu_s e^{l\cdot M},
                          \qquad V_s=\nu_s MM^\top .
$$
对于任一 $n$，可选 $e$ 使它在这两根轴张成的平面内。由共同色旋转及[零场联合极限](quench.md#零场初值)，在 $s\to0$ 时
$$
 \begin{aligned}
       \log\langle e^{sD_B}\rangle_0&=O(s^2),\\
       V_s&=I+2s c_{0,R} B+4s^2 c^2 B^2+o(s^2).
 \end{aligned}                                                       \tag{4}
$$
第一导数用 $h$ 在零的二阶系数即为精确值。二阶系数取限以后，$D_B$ 可用 $cM^\top B M$ 加上独立的余模 Wick 平方代替，因为 $Kv=v$。用标准高斯计算即得 $4c^2 B^2$。小圆盘上一致的 Taylor 余项由[零场二荷指数矩](half.md#任意主磁场)及磁次高斯性给出。

### 在两根轴上使用同一个上界

记 $\sigma=\sqrt{\epsilon(a)}$，固定 $t\ge0$，取 $s=t\sigma$。对 $y>0$ 写
$$
        E_y=\epsilon(ay)/\epsilon(a),\qquad
             B_y=(c_{0,R}-c_{ay})/\sigma .
$$
两函数都非负、不减且凹。第一项由逐根的
$1-\log(1+u)/u=\int_0^1 uv/(1+uv)\,dv$，第二项由[单点交错的凸性](../continuation/space/pole.md#一访的损失)。已有 $E_y\le\max(1,y)$、$B_y\le C\sqrt{E_y}$。在任意正紧区间上有
$$
        \frac{\Delta_s(h\sqrt y\,n)}{a\sigma^2}
                 \le y\big(E_y+2t B_y n^\top B n\big)+o(1).          \tag{5}
$$
误差对 $n$ 一致。先置 $l=(I-2s c_{0,R}B)w$，$A=|w|^2/2$，$\mu_A=(\log L)'(A)$。用加场 $w\cdot M$ 的真实律作 Jensen，得
$$
   \log\langle e^{sD_B+l\cdot M}\rangle_0
        \ge A(1-\epsilon(A))
             +s(c_A-2c_{0,R}\mu_A) w^\top B w .
$$
而 $\tfrac12 l^\top V_s l=A-s c_{0,R}w^\top B w+o(s^2 A)$，由 (4)。相减时 $1-\mu_A\le2\epsilon(A)$。对 $l=h\sqrt y\,n$，$A/a=y(1+O(s))$；由所列凹性，$E_{A/a}-E_y$ 和 $B_{A/a}-B_y$ 都是 $O(s)$，而 $w$ 的单位方向与 $n$ 相差 $O(s)$。代入即得 (5)，归一配分的 $O(s^2)$ 项因 $a\to\infty$ 可以省去。

在 (1) 次行取弱方向 $b$，强方向 $e$，分别用 (5)，注意 $b^\top B b=-(N-1)$ 及 $e^\top B e=1$。对任一固定 $L>2$ 得
$$
 \begin{aligned}
   2t (N-1-\kappa)\int_1^L B_y\,y^{-p}\,dy
       \le (1+\kappa)\int_1^L E_y\,y^{-p}\,dy
                    +C L^{1-p}(E_L+2tB_L)+o(1).
 \end{aligned}
$$
左边至少为 $c_1 t B_1$，因 $N-1-\kappa>0$。先取格距上极限，除以 $t$ 后令 $t\to\infty$，最后用 $B_L\le C\sqrt L$ 及 $p>3/2$ 送 $L\to\infty$，证明 (3)。

## 补偿后的中等偏差

仍令 $h\to\infty,\ \sigma=\sqrt{\epsilon(a)}\to0$。对于任意固定实对称无迹矩阵 $B$，定义
$$
    R_B=D_B-\pi_h D_B-
                   2c_{0,R}\,h(Bn)\cdot(M-\mu h n) .
$$
那么对任意固定实数 $t$ 有
$$
        \boxed{\qquad
            0\le \log\pi_h e^{t\sigma R_B}
                                  =o(a\sigma^2).
            \qquad}                                                 \tag{6}
$$
该式在 $n$ 的全单位球和 $B,t$ 的各固定紧集一致。

先取上一节的 $B$，$t\ge0$。令 $s=t\sigma,\ l=(I-2s c_{0,R} B) h n$，用 (4) 及 (3) 直接展开，有
$$
        \frac{\log\pi_h e^{t\sigma R_B}}{a\sigma^2}
                       =1-\frac{\Delta_s(l)}{a\sigma^2}+o(1).
$$
对 $\Delta_s(l)$ 用 (1) 首行和强轴的 (5)。因 $|l|/h\to1$，(3) 使所得上极限至多为 $1+C$，与固定的 $t$ 无关。左侧关于 $t$ 凸、非负、在零为零，所以对 $0<t<T$，其上极限至多 $(t/T)(1+C)$。送 $T\to\infty$ 即为零。

最后，所有实对称无迹阵都是上述 $I-Nbb^\top$ 的非负线性组合。具体地在特征基中，特征值为 $\lambda_i$ 时取各系数 $(\max\lambda-\lambda_i)/N$ 即可。系数在紧集统一有界，凸性和 Hölder 给出 (6)，也处理负的 $t$。由此并未得到固定非零强度的补偿指数界；(6) 中的 $\sigma$ 随实场和格距改变。
