# 刚越过零增压端点的电荷代价

研究推导，待复核。三维最近邻单位球面，任意固定有限 $N\ge2$。在 $X,Y$ 平面沿第一格轴加化学势 $\mu$，允许另有齐次实场 $H\perp X,Y$，$|H|\le1$。$N=2$ 时只取 $H=0$。记 $g_H(\mu)$ 为相对于有场、无化学势的体增压，$e_H=g_H^*$。写 $G$ 为无偏移时 $X$ 轴的二点，$\tau$ 为沿第一格轴的真实质量，$\lambda=\min(\tau,1)$。由[体化学势的零增压区 (1)](../../../ising-to-o-n/work/continuity/charge-mass.md#定理)，$g_H$ 的零集为 $[-\tau,\tau]$。

## 结论

逆温度限制在任一正紧区间。对 $0<d\le1$ 有一致下界
$$
  \boxed{\qquad
       g_H(\tau+d)\ge c\,
             \frac{d^2(\lambda+d)}{\log^2(8/(\lambda+d))}.
         \qquad}                                                     \tag{1}
$$
固定任意有质量点，还可去掉对数，
$$
  \boxed{\quad
    \liminf_{d\downarrow0}\frac{g_H(\tau+d)}{\lambda d^2}\ge c,
      \qquad
    \limsup_{v\to0}\lambda\,
              \frac{e_H(v)-\tau|v|}{v^2}\le C .
       \quad}                                                       \tag{2}
$$
常数只依赖 $N$ 和温区，但 (2) 先固定参数点取极限。未给出刚越过端点时的上界，也未排除端点处一阶导数跳跃。对偶结论用凸性及 (1) 将上确界限于 $\mu$ 接近端点，再用前一式取二次函数共轭即可。

## 用原质量保留棋盘中的指数

先给全区间内的 $d^3/\log^2(8/d)$ 下界。$\tau=0$ 时 $H=0$，即[原棋盘下界 (1)](../neutrality/tile.md#零场棋盘直接给全部有限分量的三次对数界)。以下取 $\tau>0$。对于 $L\ge2$，
$$
                         G((L+1)e_1)\ge c L^{-2}e^{-\tau L}.
                                                                    \tag{3}
$$
事实上取半径 $L+1$ 的立方割，用[保留临界指数的切面](pole.md#在任一切口保留临界指数)，切面系数之和至少为 $e^{-\tau(L+2)}$。按[同场切面 (6)](../../../ising-to-o-n/work/continuity/charge-mass.md#二有垂直实场的切面与四点)，各系数之和至多为两层立方壳上的二点和乘以常数。在两层上由正转移、层内平移酉性和坐标置换，$G(x)\le G((L+1)e_1)$。壳点数为 $O(L^2)$，$\tau$ 有统一上界，证得 (3)。

在[棋盘中取小盒](../neutrality/tile.md#一张表上的小盒)的证明中保持 $H$，给定全部平面外分量，角图仍为零场圆周。盒外用 $(L+1)e_1$ 代替 $2Le_1$，故盒内从中心到指定两面的最大自由角二点 $F$ 满足
$$
                    \liminf_n\mathbb E_{n,H} F
                                  \ge c L^{-4} e^{-\tau L}.
$$
这里 $\mathbb E_{n,H}$ 是无化学势下的实际场律，保留所需的全部空间反射正性。该文 (3)–(5) 在此背景仍成立，因 $H$ 不动平面角，时间转移也保留整数荷。取 $s=2L+1$，沿 $X$ 补场 $s^{-3}$，仍只付 $2s^{-3}$，故
$$
                   s^3 g_H(\tau+d)\ge d L-10\log L-C .
$$
令 $L=\lceil A d^{-1}\log(8/d)\rceil$，$A$ 充分大，得到所需的三次下界。这里改用相邻盒外点是为使指数中恰好消去 $\tau L$。

## 两张真实层的试探向量

以下 $\tau>0$。令
$$
   f_l=\sum_y G(l,y),\quad c_l=e^{\tau l}f_l,\qquad
   Q_l=\left(\sum_y\sqrt{G(l,y)/f_l}\right)^2 .
$$
由[层谱边的原子](pole.md#结论)有 $c_l\downarrow w\ge c$，且 $c_0\le C\lambda^{-3}$，后一式由 $G(x)\le e^{-\tau |x|_\infty}$ 求和即可。对任意整数 $n\ge1,\ k\ge0$，令 $l=2k+n$。则
$$
 \boxed{\qquad
          n g_H(\tau+d)
             \ \ge\
               \frac{1}{Q_l}
                \left[\log\left(1+e^{d n}\frac{c_l}{c_{2k}}\right)-1\right].
        \qquad}                                                     \tag{4}
$$

先取横截面积 $A$ 的周期柱，时间无限，以 $\Omega$ 表示归一化真空，$T$ 是无偏移转移除以真空首值，$T_\nu$ 在荷 $j$ 乘 $e^{\nu j}$。空间量加下标 $A$。令 $Z_l=\sum_y(X+\mathrm iY)_{l,y}$，取此为正荷。定义
$$
        D_{l,A}(t)=\frac1A\log\langle e^{\sqrt t\,(\bar Z_0+Z_l)}\rangle_H,
                                   \qquad t\ge0.
$$
由[双荷源及一变量乘积](../../../ising-to-o-n/work/continuity/charge-mass.md#三固定层数的双荷源)，$D_{l,A}(t)=A^{-1}\sum_a\log(1+b_a t)$，$b_a>0$。这里可以只在两端各取一类荷，零坐标用连续性。均有
$$
       A^{-1}\sum b_a=2 f_{l,A},\qquad
       A^{-1}\sum b_a^2\le 4 f_{l,A}^2 Q_{l,A}.
$$
确实 $t^2$ 系数是两正两负的四阶累积量除以 $4A$，用[四点比较 (5)](../../../ising-to-o-n/work/continuity/charge-mass.md#二有垂直实场的切面与四点)及横向平移。记 $a_y=\sqrt{G_A(l,y)}$，要付的四边圈和除以面积为
$\|a*\check a\|_2^2\le\|a\|_1^2\|a\|_2^2=f_{l,A}^2 Q_{l,A}$，卷积和范数均用计数测度。按权 $b_a/\sum b_a$ 用 $x\mapsto\log(1+t x)/x$ 的凸性和单调性，得
$$
       Q_{l,A}^{-1}\log(1+2t f_{l,A}Q_{l,A})
                         \le D_{l,A}(t)\le 2t f_{l,A}.
$$

取向量 $T_\tau^k e^{\sqrt v\, Z_0}\Omega$。平方范数的对数除以 $A$ 为 $D_{2k,A}(v e^{2k\tau})$，夹入 $T_{\tau+d}^n$ 后为 $D_{l,A}(v e^{l\tau+d n})$。这只须在各荷扇区把 $\sqrt v$ 展开，两侧荷数相同。无需 $T_\tau$ 在固定柱上范数为一。由算子范数得
$$
  \frac nA\log\|T_{\tau+d}\|\ge
    Q_{l,A}^{-1}\log(1+2v e^{dn}c_{l,A}Q_{l,A})-2v c_{2k,A}.
$$
右边取 $2v=1/(Q_{l,A}c_{2k,A})$。对固定 $n,k$ 送截面边长趋于无穷，左边趋于 $n g_H(\tau+d)$。由[柱的局部收敛与一致尾 (7)](../../../ising-to-o-n/work/continuity/charge-mass.md#二有垂直实场的切面与四点)，右边趋于 (4) 的右侧。

## 扩散尺度的平方根和

记 $L_0=\log(8/\lambda)$。有
$$
 \begin{aligned}
       Q_l&\le C (l/\lambda) L_0
                           &&(l\ge L_0/\lambda),\\
       \limsup_{l\to\infty}\lambda Q_l/l&\le C
                           &&(\text{固定有质量点}).
 \end{aligned}                                                       \tag{5}
$$
首行由[扩散尾 (1)](diffusion.md#结论)，其中 $B=\lambda\sum_x G(x)\le C\lambda^{-2}$ 且 $c_l\ge c$。具体地，以 $R=\sqrt{l L_0/\lambda}$ 为单位，分成 $|y|_\infty\le C_0 R$ 及其外的二进环带。第 $j$ 个外环带的概率至多 $C\lambda^{-2}\exp(-c C_0 2^j L_0)$，因 $l\ge L_0/\lambda$。每个区域先用 Cauchy 付点数平方根乘概率平方根，再求和，取 $C_0$ 充分大即得。

次行要把尾界前的 $B$ 换成真实谱重。沿用[按质量步长展开转移](diffusion.md#按质量步长展开转移)的 $b=\lceil1/\lambda\rceil$，但将 $l$ 写为 $j+M b$，其中 $j/b$ 取在 $(l/b)^{1/4}$ 与它加二之间。对固定横轴频率 $p$，置
$$
    A_m(p)=\int(e^\tau r)^j
             C_m((e^\tau r)^b)\,d\omega_p(r)
$$
其中 $C_m$ 为第一类 Chebyshev 多项式。实频率界现在可取 $c_j$，因为 $F_j(p)\le f_j$。在条带 $|\Im p|\le c_0\lambda$，该文 (4) 仍给 $|A_m(p)|\le C B \exp(Cm+\tau j)$。故按三线引理，在 $p=\pm\mathrm i \sqrt{\lambda/l}$ 处有
$$
          |A_m(p)|\le c_j\exp\left(
                  \frac{C}{\sqrt{\lambda l}}
                     [m+\tau j+\log(2+C B/c_j)]\right).
$$
用 $M$ 步简单对称随机走 $S_M$ 的恒等式
$e^{\tau l}F_l(p)=\mathbb E A_{|S_M|}(p)$，及
$\mathbb E e^{C |S_M|/\sqrt{\lambda l}}\le 2 e^{C^2/2}$。固定正质量点，$\tau j=o(\sqrt{\lambda l})$，$c_j/c_l\to1$。因而按第 $l$ 层归一的两根横轴在缩放 $\sqrt{\lambda/l}$ 后均有指数矩的统一上极限。取 $R=\sqrt{l/\lambda}$ 再按首行分环带求和即得次行。这个证明允许全部层距，无须选择对数密度一的子列。

## 选取层距

对 $0<d\le\lambda$，在 (4) 取 $k=0,\ n=\lceil C_1 L_0/d\rceil$。因 $c_n/c_0\ge c\lambda^3$，取固定大 $C_1$ 后方括号至少为 $dn/2$。由 (5) 首行得 $g_H(\tau+d)\gtrsim \lambda d^2/L_0^2$。合用三次下界得 (1)。

对固定正质量点改取 $n=\lceil 3/d\rceil,\ k=n$。$d\downarrow0$ 时 $c_{3n}/c_{2n}\to1$，故 (4) 的方括号最终大于一。由 (5) 次行得 (2)。
