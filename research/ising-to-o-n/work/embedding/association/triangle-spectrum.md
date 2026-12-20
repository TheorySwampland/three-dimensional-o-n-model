# 三角波和第一角谐波的边谱比较

取三维最近邻 XY 铁磁，$\beta>0$，全对齐磁化为零，$\nu$ 为自由极限。对实奇周期函数 $g$，令
$$
          Y_g(b)=\sum_{x,a} b_{x,a}\,
                          g(\alpha_{x+e_a}-\alpha_x)
$$
其中 $b$ 是任意有限支撑的复系数表。定义归一化三角波
$$
         h(t)=\frac{\pi}{4}\arcsin(\sin t)
              =\sin t+W(t),\qquad
         W(t)=\sum_{m=3,5,\ldots}
                \frac{(-1)^{(m-1)/2}}{m^2}\sin(mt).
$$
该展开由分段积分得到。则
$$
   \boxed{\qquad
      \nu |Y_{\sin}(b)|^2\ge0.030\|b\|_2^2,\qquad
      \nu |Y_W(b)|^2\le0.027\|b\|_2^2 .
   \qquad}                                                         \tag{1}
$$
因而两类边场的交叉谱满足严格正下界。具体地，
$$
   \Re\nu\big[\overline{Y_{\sin}(b)}Y_h(b)\big]
           \ge(1-\sqrt{0.9})\nu|Y_{\sin}(b)|^2.                     \tag{2}
$$
(2) 由 Cauchy 即得。估计的用处在于，交错的两端符号乘积在共同旋转下平均就是三角波的固定倍数。

## 温度和单点常数

本页用 $\beta<0.507$。沿用[红外界](quarter.md#一个足够的温度常数)中 $\beta\le\frac13\sum b_n$ 的推导和[前 1201 项的整数和界](bit.md#温度范围和后验模型)，只改进尾和。将 $\varphi\ge0$ 的半区再分成 $|p|\le 1/2$ 和其余部分。前者有
$1-\cos p_j\ge(47/48)p_j^2/2$，后者用原先的二次界。故
$$
 b_n\le\frac{2}{(2\pi)^3}
              \int_{\mathbb R^3} e^{-47n|p|^2/144}\,dp
                    +e^{-n/(3\pi^2)}
      \le 0.242\,n^{-3/2}+e^{-n/(3\pi^2)} .
$$
这给 $\sum b_n<1.504+0.484/\sqrt{1200}+10^{-12}<1.521$。

写 $T=3.042$，$A(t)=I_1(t)/I_0(t)$，$I_m$ 是修正 Bessel 函数。对 $0\le t\le T$ 用下列界，零点取连续值。
$$
 \begin{aligned}
 &A'(t)=1-A(t)^2-A(t)/t>0.071,\quad A(t)/t>0.071 ,\\
 &A(t)^2<0.367+0.035t^2,\qquad I_2(t)/I_0(t)<0.48 ,\\
 &\left(\frac{I_m(t)}{t I_0(t)}\right)^2
       \le c_m^2\,[1+(t/T)^{2m-2}],\qquad m=3,5,7 ,\\
 &c_3=0.0482,\qquad c_5=0.0046,\qquad c_7=0.00024 .
 \end{aligned}                                                       \tag{3}
$$
[区间证书](bit-edge.py)已逐一检验。将 $[0,T]$ 分成 $30420$ 个长 $10^{-4}$ 的闭小区间，在 Arb 实区间算术中直接代入 (3)。具体计算
$$
       I_m(t)/(t/2)^m=\sum_{k=0}^{20}
                   \frac{(t^2/4)^k}{k!(k+m)!}+R_m,\qquad
       |R_m|\le 2\cdot2.32^{21}/(21!)^2<10^{-29}.
$$
余项用首项上界和相邻项之比小于一半。在除以 $t$ 之前约去显式幂。复算命令为
```sh
uv run --with python-flint python -B bit-edge.py
```

对 $m\ge9$ 可直接取 $c_m=T^{m-1}/(2^m m!)$，由逐项级数比较即得。于是
$$
             \sum_{m=3,5,\ldots} c_m/m^2 < 0.00555 .                 \tag{4}
$$
从 $m=9$ 起可用相邻奇数项之比小于 $1/40$ 求和。

## 第一谐波的下界

写单点场为 $H_i=\beta\sum_{j\sim i}s_j$，长度 $t_i\le T$。令 $q=\nu A(t_i)^2$。给定偶点，奇点独立，条件均值长度为 $A(t_i)$。故同一星的两个不同邻点的点积期望至多为 $q$。由 (3) 得
$$
        \nu(t_i^2)\le \beta^2(6+30q),\qquad
        q\le 0.367+0.035\cdot0.507^2(6+30q).
$$
解得 $q<0.577$，$\nu(t_i^2)<6$。

单点条件协方差矩阵的两个特征值是 $A'(t_i),A(t_i)/t_i$，由对场求均值的导数即得。因此给定奇点后，$Y_{\sin}$ 的条件方差至少为
$$
         0.071\sum_{i\ {\rm 偶}}\left|\sum_{j\sim i}b_{ij}s_j\right|^2 ,
$$
其中 $b$ 在反向延拓时变号。对每个向量平方再给定偶点，奇邻点的条件独立涨落在取平均后至少贡献 $(1-q)\sum_{j\sim i}|b_{ij}|^2$，因为单点条件协方差的迹为 $1-A(t_j)^2$。用 $0.071(1-0.577)>0.030$ 就得 (1) 第一式。

## 余项的两项局部估计

固定一条最近邻边 $ij$，令 $\delta=\alpha_j-\alpha_i$，$g_l=\nu\cos(l\delta)$。由[二端绕数](../../os/terminal.md#两个方向的比较)，$g_l$ 非负、递减，且 $g_{l+2}\le g_2 g_l$，这里直接由自由盒传递。给定 $i$ 外的自旋，二次谐波的模长是 $I_2(t_i)/I_0(t_i)$，故 $g_2\le0.48$。由此
$$
           a:=\nu W(\delta)^2
           \le \tfrac12\sum_{m=3,5,\ldots}m^{-4}
           =\pi^4/192-1/2<0.00734 .                                \tag{5}
$$
事实上每个平方项由 $(1-g_{2m})/2\le1/2$ 控制。固定较小的奇数 $n\ge3$，与 $m=n+2l$ 的交叉项依 $l=1,2,\ldots$ 正负交替，第一项为负。它的绝对值为
$(g_{2l}-g_{2l+2n})/(n^2 m^2)$，随 $l$ 不增，因为
$g_{2l}-g_{2l+2n}\ge(1-g_2^n)g_{2l}\ge g_{2l+2}$。各级数都绝对可和。

第二项是一次条件更新后的均方
$$
                    r=\nu\left[\nu(W(\delta)\mid s_{i^c})^2\right].
$$
设 $\psi$ 为从 $H_i$ 到 $s_j$ 的角差，$t=t_i$。取 $t=0$ 时可任定 $\psi$。更新给出
$$
 \nu(\sin(m\delta)\mid s_{i^c})=\frac{I_m(t)}{I_0(t)}\sin(m\psi).
$$
关键是在平方上界中保留一个可读符号的高次多项式。由 (3)，设 $u=(t/T)^{2m-2}\le1$，则
$$
 \begin{aligned}
   \left(\tfrac{I_m(t)}{I_0(t)}\right)^2\sin^2(m\psi)
        &\le c_m^2 t^2 (1+u)\sin^2(m\psi)\\
        &\le c_m^2 \left(t^2-\tfrac{t^{2m}}{T^{2m-2}}\cos(2m\psi)\right).
 \end{aligned}
$$
最后的差额为 $c_m^2t^2(1-u)\cos^2(m\psi)$。而
$$
   t^{2m}\cos(2m\psi)
       =\Re\left(\beta\sum_{k\sim i}e^{\mathrm i(\alpha_j-\alpha_k)}
                                                \right)^{2m}
$$
在 $\nu$ 下的均值非负，因为每个 Fourier 电荷的系数非负，且自由盒的 Fourier 矩非负。由二范数三角不等式和 (4)，
$$
        r\le \nu(t^2)\left(\sum_{m=3,5,\ldots} c_m/m^2\right)^2
                <6\,(0.00555)^2<0.000185 .                          \tag{6}
$$
将 (5) 和 (6) 代入[反对称边谱 (1)](bond-spectrum.md)，
$0.00734+105\cdot0.000185<0.027$，得到 (1) 第二式。

本页只对平移不变的自由参考态计算交叉谱。其反射正性、混合性来自[自由态和齐向态](../../continuity/order.md)及[平移不变态分类](../../continuity/state.md)。
