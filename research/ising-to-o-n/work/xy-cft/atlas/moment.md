# 辅助分布的高阶矩与临界平方和

**研究推导，待复核。** 取三维自由 XY 在 $\beta_\chi$ 的[非零全格距极限 W](../normalization.md)。记四点的内表为时间零单位圆上三枚互异的点，$\nu(y,r)$ 是[Stieltjes 分布](stieltjes.md)。这里 $q=2\Delta$，$\kappa=\Delta-1/2$，$\beta=(q+1)/4$。$\eta>0$ 为[远根首项的余幂](slit.md#两侧的球谐)，取 $\eta\le1$。实分量任意。

## 结论

对二维多重指标 $\alpha$，设 $j=|\alpha|$，记
$$
                       m_\alpha(r)=\int y^\alpha\,d_y\nu(y,r).
$$
先按分布理解。这些矩在 $r>0$ 均为实解析函数。在 $r\ge r_0$，$r_0$ 足够大时有
$$
 \begin{aligned}
     m_0(r)&=\frac{\sin(\pi\Delta)}{\pi}\,\gamma(Y)r^{-\Delta}
                   +O\big(r^{-\Delta-\eta/2}(1+\log r)^C\big),\\
     |m_\alpha(r)|&\le C r^{-\Delta}(1+\log r)^C\qquad (j=1),\\
     |m_\alpha(r)|&\le C^{j+1} r^{-\beta}\qquad (j\ge2).
 \end{aligned}                                                     \tag{1}
$$
$\gamma$ 是[无穷远系数](slit.md)。还有临界幂上的平方可积性
$$
                \boxed{\quad
               \int_{r_0}^{\infty}|r^\beta m_\alpha(r)|^2
                            \frac{dr}r\le C^{2j+2}.
                \quad}                                             \tag{2}
$$
于是每个固定 $j$ 均有 $m_\alpha(r)=o(r^{-\beta})$。以上常数可对 $Y$ 在互离紧片上一致。趋零先对每张固定点表。若四点共形，则每个 $m_\alpha$ 在整个正轴上恰是固定常数乘 $r^{-\Delta}$。以下结论没有给出此等式。

## 类时值的横向导数

把 [Stieltjes 反演 (4)](stieltjes.md#从类时跳跃反解) 写为
$$
        m_\alpha^{(j)}(r)=
        -\frac{2^{-j}}\pi\,\left.\partial_x^\alpha
                   \Im W(\sqrt{r+1+|x|^2},x;Y)\right|_{x=0}.         \tag{3}
$$
各固定 $r>0$ 及小 $x$ 时类时区的解析性给出右边为实解析函数，故 $m_\alpha$ 也是。令 $T=\sqrt{1+r}$，用[纯虚半径两侧的复球谐](slit.md#两侧的球谐)，右侧的外腿矩是
$$
             (iT)^{-q}\,U\big(iT,\omega(x);Y\big),\qquad
        \omega(x)=\left(\sqrt{1+|x|^2/T^2},-i x/T\right) .
$$
在 $x=0$ 及其小邻域，这两个芽相合。可先将 $Z=iT$ 略向右半平面移动，固定复平方半径 $Z^2$，位置为 $(\sqrt{Z^2-|x|^2},x)$，根号在 $x=0$ 取 $Z$。实欧氏片上两边相同，沿 $\Re Z>0$ 在 $x=0$ 附近均有解析芽，逐 $x$ 导数相合，再取实时间解析值。

每个球谐 $P_l U$ 在时间分量上偶，因内点都在时间零。故将时间分量平方换成 $1-\omega_1^2-\omega_2^2$ 后是横向两变量中次数至多 $l$ 的多项式。其实单位小盒上的上界控制各单项式系数，只多付 $C^{l+1}$，用两次 Chebyshev 展开即可。因此 $j$ 阶导数只从 $l\ge j$ 获得，且每项另有 $j!\,C^{l+1}T^{-j}$ 代价。复球谐 (1) 对 $l$ 给可和的几何尾，故允许对解析芽逐项求导。从 (3) 得
$$
       |m_\alpha^{(j)}(r)|\le C^{j+1} j!\,r^{-j-\beta}
                                                           \quad(j\ge2).
                                                                    \tag{4}
$$
当 $j=1$ 时一次球谐的改进给 $C r^{-1-\Delta}(1+\log r)^C$。零次式先用球平均的首项，再用一次及以上的总界，实相位 $(i T)^{-q}=e^{-i\pi\Delta}T^{-q}$ 给出 (1) 第一行。将时间分量上的偶性用在求导之前很重要，否则低阶球谐也会在根号上留下任意阶导数。

## 从无穷远确定积分常数

对 $j\ge1$ 定义
$$
              f_\alpha(r)=\frac{(-1)^j}{(j-1)!}
                      \int_r^\infty (v-r)^{j-1}m_\alpha^{(j)}(v)\,dv .
$$
它与 $m_\alpha$ 在大端至多相差一个次数不超过 $j-1$ 的多项式。按 (4) 及一次式，$f_\alpha$ 满足 (1) 余下两行，并且 $r\partial_r f_\alpha$ 有同阶界。确实 $j\ge2$ 时积分中的 $(v-r)^{j-1}v^{-j-\beta}$ 至多 $v^{-1-\beta}$，多出的次数因子可收入 $C^{j+1}$。

对大正数 $D$，按[正边比的大端界 (1)](mass.md#结论)及 Cauchy 估计，
$$
   2^j j!\left\langle m_\alpha,(r+D)^{-j-1}\right\rangle
     =\left.\partial_x^\alpha
               \widehat S\big((D-2x\cdot n_i)_{i=1}^3\big)\right|_{x=0}
                       =O_j(D^{-j-\beta}).
$$
这里可逐阶对壳积分求导。保留 $f_\alpha$ 的大端也满足此界，因为 $\beta<1$。有界段的分布给 $O_j(D^{-j-1})$。若上述差含非零最高项 $c r^l$，大端配对的首项为
$$
                   c D^{l-j}\int_0^\infty \frac{u^l\,du}{(1+u)^{j+1}},
                       \qquad 0\le l<j ,
$$
产生矛盾。故 $m_\alpha=f_\alpha$，特别地 $r^\beta m_\alpha$ 关于 $\log r$ 有一致的一阶导数界。对 $j=0$ 同一界由[远根各模的固定阶导数](slit.md#两侧的球谐)得到。

## 用一次谱取得临界积分

设 $B(y,b)$ 为[质量余弦分布](parabola.md#真格读法)。取固定紧支光滑 $\chi$ 在 $y$ 三角形邻域为一，令
$$
             b_\alpha(b)=\langle B(\,\cdot\,,b),
                                      \chi(y)y^\alpha\rangle_y .
$$
取固定实光滑紧支卷积核 $\rho$，质量一。令 $a=2-q\in(0,1)$。由[交叉谱的加权平方 (3)](mass.md#交叉谱的加权平方)，有
$$
        \int_{\mathbb R} |m|^a
               |\widehat{\rho*b_\alpha}(m)|^2\,dm\le C^{2j+2}.
                                                                    \tag{5}
$$
具体地，$b_\alpha$ 的 Fourier 变换在 $m>0$ 上是常数乘
$$
                   m^{-a}\int g(m,p)
                           \widehat{\chi y^\alpha}(-p)\,dp ,
$$
再作偶延拓，没有零质量原子。在 $p$ 上用 Cauchy，第一因子平方留下 $|g|^2(1+E)^{-N}m^{-a}/E$ 的积分。另一因子平方是
$$
             |\widehat\rho(m)|^2\int E(1+E)^N
                                 |\widehat{\chi y^\alpha}(-p)|^2\,dp ,
$$
它对 $m$ 一致至多 $C^{2j+2}$，只用到固定次光滑半范数。证得 (5)。

按一维 Fourier 变换，(5) 还给
$$
      \int_{\mathbb R} |b|^{-a}|(\rho*b_\alpha)(b)|^2\,db
                                              \le C^{2j+2}.         \tag{6}
$$
这里可直接分带。在 $|b|\asymp 2^l$ 上取带权 $L^2$，来自 $|m|\asymp 2^k$ 的部分至多为其 (5) 带范数乘
$$
                   C\,2^{-a(l+k)/2}\min(1,2^{(l+k)/2}).
$$
前项用 Plancherel，后项用逆变换的绝对积分。这个系数在 $l+k$ 上可和，因为 $0<a<1$。先作有限和，用卷积估计，再由分布收敛去截断即可。

最后在 $b_0$ 大正时，
$$
                (\rho*b_\alpha)(b_0)
                    = b_0\,m_\alpha(b_0^2)+O(C^{j+1}/b_0).          \tag{7}
$$
证明时在正半轴将 $B$ 推到 $t=\sqrt{|y|^2+b^2-1}$，只取 $b$ 足够大、$y$ 在 $\chi$ 支撑内。按偶性和 $r=t^2$ 的 Jacobian，推前配 $\chi y^\alpha$ 正是 $t m_\alpha(t^2)$。在固定宽度的 $b_0$ 邻域内，$\rho(b_0-b)$ 和 $\rho(b_0-t)$ 的差及任一固定阶 $y,b$ 导数均为 $O(1/b_0)$。配 $B$ 时只需平移一致的有限阶界，这是其 Fourier 端为多项式增长的测度的直接结果。再以 (1) 及上一节的导数界，将 $\rho$ 平均的 $t m_\alpha(t^2)$ 换成中心值，误差也至多 $C^{j+1}/b_0$，证得 (7)。

由 $4\beta-3=-a$，把 (7) 代入 (6) 并取 $r=b_0^2$，正是 (2)。最后结合关于 $\log r$ 的一致一阶导数，得到所述小量。这个平方和保留了 $m_\alpha$ 本身，未对其作尺度平滑。
