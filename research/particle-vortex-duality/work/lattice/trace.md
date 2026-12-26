# 用粗面方差控制细格上每个面的余项

**研究推导，待复核。** 本页从[真实粗面的浓度](branch.md)推出齐次卷积余项与原 GG 的**细格指数精度**。辨认余项本身不需要 $\beta\le\beta_\chi$。辨认整数流时另用该温区的磁化控制。

## 陈述

固定[同一次深 Higgs 选数](branch.md#陈述)的 $\kappa,d,\ell$，取格距 $a=d5^{-N}$、$g^2=E_0^2 5^{-N}$、$c=g^2/(4\pi^2)$、$E_0=e^{-\ell}$。记 $m=5^N$、$L=mM$、$V=L^3$，$M$ 沿可容许环面取极限。与原 GG 同一反项，在每面取[卷积权](convolution.md)，$\beta\ge0$ 齐次，可以随 $M,N$ 改变。写 $X^{\rm G}$ 为原 GG 磁通，$Y=X-I$ 为卷积余项。令
$$
         D=E_W YY^{\mathsf T}-E_{\rm G}X^{\rm G}(X^{\rm G})^{\mathsf T},
          \qquad \mathfrak d=\operatorname{tr}D/V .
$$
则存在 $b,C>0$ 使
$$
       0\preceq D\preceq c\,\mathrm{Id},\qquad
       \limsup_{M\to\infty}\mathfrak d\le Cc\,e^{-b/c}.              \tag{1}
$$
特别地，对任意实边表 $B$，
$$
   0\le 1-\frac{E_W e^{i\langle B,Y\rangle}}
                     {E_{\rm G} e^{i\langle B,X^{\rm G}\rangle}}
         \le e^{c\|B\|_2^2}\|B\|_1\sqrt{\mathfrak d}.                \tag{2}
$$
故固定格距先取热力学极限后，所有固定阶的细格余项矩均以指数精度等于原 GG 的对应矩，允许位置移动、重合、格点求和总系数为 $e^{o(1/c)}$。条件 $c^2\|B\|_2^2=o(1)$、$\log(2+\|B\|_1)=o(1/c)$ 下，特征函数的相对误差也是指数小量。

## 纵向谱的总质量

$D\succeq0$ 和 (2) 由[双副本内积与压力差 (2)–(3)](pressure.md#固定有限环面的估计)。上界来自[纯余项高斯界 (5)](convolution.md#精确分解)，它不依赖 $\beta$。令 $p=\partial Y$ 为内部整数电荷。在[按电荷分组](pressure.md#固定有限环面的估计)中，任一 $p$ 的概率至多 $\exp(-\|p\|^2/(24c))$，分母至少一。因而
$$
      \log E_W e^{\|p\|^2/(48c)}\le
              V\log\sum_{j\in\mathbb Z} e^{-j^2/(48c)}
                \le C V e^{-1/(48c)} .
$$
由 Jensen 和原 GG 的闭性，
$$
      V^{-1}\operatorname{tr}(\partial D\partial^{\mathsf T})
               =V^{-1}E_W\|p\|^2\le C c e^{-1/(48c)} .             \tag{3}
$$

平移不变性使 $D$ 在格动量 $k\in(2\pi/L)\mathbb Z^3\bmod 2\pi$ 上为矩阵乘子 $D(k)$。取单位酉 Fourier 变换。$P$ 为到 $\ker\partial$ 的投影，含调和部分，$P^\perp=1-P$。在 $k\ne0$ 处 $\partial^*\partial$ 的符号是 $\lambda(k)P^\perp(k)$，$\lambda=4\sum_i\sin^2(k_i/2)$。对 $|k|\le\rho<1$ 用 $D(k)\preceq c\,\mathrm{Id}$，其余用 (3) 得
$$
      \frac{\operatorname{tr}(P^\perp D P^\perp)}{V}
          \le Cc\big((\rho+L^{-1})^3+\rho^{-2}e^{-1/(48c)}\big).   \tag{4}
$$

## 真实粗面的横向比较

记 $B_i$ 为以 $X^{\rm G}$ 读出一个法向 $i$ 的真粗面 $T_p$ 的表，$c\|B_i\|^2\le1$。由[末层差额的处理](branch.md#合入末层气体及辨认余项)，[浓度转移 (5)](weak.md#将浓度转成单窗的比较) 对所有充分大环面给
$$
   0\le \chi_{\rm G}(sB_i)-\chi_Y(sPB_i)
              \le C(t+m^3 e^{-1/(24c)}/t),\qquad |s|\le1,\quad
                                   0<t<t_0 .
$$
这里用式 (5) 以前的推导，唯一涉及 $\beta$ 的熵密度界适用于任意非负边强。它来自在固定整数梯度商条件下把各点独立圆高斯的相对密度夹在 $1\pm C e^{-1/(24c)}$ 之间，乘任意正的 XY 原权不改变相对误差界。没有采用[梯度槽的临界角律估计](separation.md#一般源和截断)。

取 $v=m^3 e^{-1/(24c)}$、$t=\sqrt v$、$s=v^{1/8}$。在 $N$ 充分大时这些数在允许范围内。对两项用四阶余项的一致 Taylor 界，原 GG 只读横向，故
$$
       B_i^* P D P B_i\le C(\sqrt v/s^2+s^2)
                                 \le C v^{1/4}.                       \tag{5}
$$

## 格点 Fourier 帐篷

取 $w_i=\sqrt c B_i$。除平移相位与方向符号外，窗口的非零方向为 $i$，其另外两轴是离散帐篷（两个长度 $m$ 区间指示函数卷积后除以 $m$），法向是长度 $m$ 的区间指示函数，整体再乘 $m^{-3/2}$，见 [AvgForm](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNTs.lean#L125-L137)。直接展开 $Q_0\cdots Q_{N-1}$ 也得到这个系数。令 $S_m(u)=\sum_{k=0}^{m-1} e^{iku}$，写 $W_i$ 为窗的**未归一** Fourier 变换。于是
$$
          |W_i(k)|=m^{-7/2}|S_m(k_i)|
                                    \prod_{j\ne i}|S_m(k_j)|^2 .
$$
这包含粗细格之间的混叠，不将不同 $k$ 当作同一个准动量。按 (5)，
$$
    \frac1V\sum_k |W_i(k)|^2\big(P(k)D(k)P(k)\big)_{ii}
                           \le C c v^{1/4}.                           \tag{6}
$$
三个被加权的实数列逐项非负。把某个 $|\sin(m k_j/2)|<\rho$ 的全部 $k$ 先删去，它们在所有频率中所占比例至多 $C(\rho+M^{-1})$，因为每个坐标的 $m k_j$ 模 $2\pi$ 在 $M$ 个等距点上均匀。其余各点有 $|S_m(k_j)|\ge \rho$，故 $|W_i|^2\ge m^{-7}\rho^{10}$。对删去处直接用 $D(k)\preceq c\,\mathrm{Id}$，(6) 给
$$
        \frac{\operatorname{tr}(P D P)}{V}
             \le C c \big(\rho+M^{-1}+m^7\rho^{-10}v^{1/4}\big).
                                                                    \tag{7}
$$
固定 $N$ 后送 $M\to\infty$，$m=E_0^2/(4\pi^2 c)$。取 $\rho=e^{-1/(2000c)}$，(4)、(7) 相加即得 (1)，例如 $b=1/3000$ 足够。若有有限多个小 $N$ 的例外，调大常数。零动量点已含在删去处的计数中。

## 携带磁标签和整数流

对 $s$ 个任意细边，$|u|\le1$ 时取 $B$ 为这些边带号相加后乘 $u$。由 (2) 和 (1)，两特征函数之差至多 $C_s e^{-b/(2c)}$。按[有界差商](weak.md#从三个方向到任意测试)和一致高斯矩，原点 $s$ 阶导数也以指数精度相同，指数常数可依赖 $s$。再极化得到任意同边或异边混合矩。舍入误差由[单面尾 (6)](convolution.md#精确分解)控制，此时 $|\widehat Y_e|\le1/2$，不依赖整数部分大小。

若另取 $\beta\in[\beta_0,\beta_\chi]$，将 (2) 与[整窗分离 (3)](window.md#结论)合并。对 $\sum|q_x|$ 有界、$|f|\le1$ 和该处 (2) 的 $E,B$，
$$
    \frac{[q; f(\widehat I|_E)e^{i\langle B,\widehat Y\rangle}]_W}
         {[0;e^{i\langle B,X^{\rm G}\rangle}]_{\rm G}}
       =[q;f(n|_E)]_{\rm XY}+O(e^{-b'/c}).                           \tag{8}
$$
误差理解为相同有限环面的读数先取 $M\to\infty$ 的上极限，$b'>0$。按[整角窗 (4)](spin.md#任意实磁通源) 可允许支撑满足同一增长条件的 $q$ 及局部任意铁磁改动，此时分母取未改动的原 GG。实际总磁通取 $f=e^{i\langle B,\widehat I\rangle}$ 即得。对固定阶混合矩，改用[渐近分离 (1)](separation.md#定理)和本页的细边矩结论，无需微分商。

这把[增盒的比值式](box.md#选择同一列)推广到齐次模型的上述源范围，同时需采用真实粗面的纸面论证。它没有推出全体细格变量的总变差趋零。尤其固定 $c$ 后环面体积可以任意大，(3) 控制的是非零内部电荷密度，不能据此扔掉全环面的所有内部电荷。
