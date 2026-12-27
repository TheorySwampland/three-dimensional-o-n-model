# 在三分量正场保留两处二荷

研究推导，待复核。取任意有限各向同性铁磁球面图，$N\ge3$，真实场表 $H\ge0$ 沿 $Z$ 轴，两根正交空轴记 $X,Y$。沿用[三角形](triangle.md)的指定路，第三轴不够时只按实配对中指定的连接计数。正场下令外窗等于 $H$，包括齐次场 $H=h\Sigma$。则有
$$
 \boxed{\qquad
     K(f,g)T(f,g,H)
       \le 3 A_f(g,H) A_g(f,H)+A_f(g,g)A_H(f,g) .
            \qquad}                                                \tag{1}
$$
窗 $f,g$ 是任意非负实表。相对[仅用两空轴的比较](pair.md)，(1) 在各向同性去掉整盒误差。若 $H=hb$，可先除以 $h^2$ 再取 $h\downarrow0$，故在零场也适用于任意第三窗 $b$。

## 保持物理场长的复转动

记 $z=Z+\mathrm i X$，用
$$
 \begin{aligned}
  k&=E Y_fY_g,\qquad p=E Y_fY_g X_f X_g,\\
  M_f&=E z_f,\quad a_f=E z_f^2,\qquad C=E z_f z_g,\\
  W_f&=E Y_fY_g Z_f,\quad G_f=E z_f^2 z_g,\quad U=E z_f^2 z_g^2,\\
  T&=E Y_fY_g (Z_f Z_g-X_f X_g)
 \end{aligned}
$$
以及 $f,g$ 交换后的读数。实配对直接给
$$
        p=A_f(g,g),\quad C=A_H(f,g),\quad
                    W_f=A_f(g,H),\quad T=T(f,g,H).
$$
例如 $Y_f,Y_g$ 必互连，其余两个 $Z$ 标签互连的项由 $X_fX_g$ 抵消，剩下的两标签各去一个场端。标签有编号，场端沿 $H$ 求和，余下的真空权不变。$G_f,U$ 分别是所列标签全部接场的权，均非负。

取 $u_\pm=(X\pm \mathrm iY)/\sqrt2$。任意 $s\ge0$ 令
$$
   n=\sqrt{1+2s}\,Z-\mathrm i\sqrt{2s}\,X,\qquad
   F(x,y)=\frac1{Z(H)}
       \int \exp\{n\cdot S_H+x\,u_+\cdot S_f+y\,u_-\cdot S_g\}\,d\mu_0 ,
$$
其中 $S_f$ 是自旋向量按 $f$ 的和，$d\mu_0$ 含全部普通边且不含场，$Z(H)$ 取同一归一。因双线性平方 $n^2=1$，有 $F(0,0)=1$。$F(-\mathrm i x,-\mathrm i y)$ 是实稳定函数。确实取时间轴 $X$，$Z$ 轴的真实场为 $\sqrt{1+2s}\,H$，而 $X$ 轴的额外纯虚场可由第三个窗 $H$ 上的 $-\mathrm i t X$ 在实数 $t=\sqrt{2s}$ 特化。用[锥管稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#单点逼近)即得，系数实性也可由配对读出。

用 $u_+\cdot u_-=1,\ u_\pm^2=0,\ n\cdot u_\pm=-\mathrm i\sqrt s$，逐项缩并 $F_{jk}=[x^j y^k]F$ 得
$$
 \begin{aligned}
 F_{11}&=k-s C,\qquad
 F_{21}=-\mathrm i\sqrt s(W_f-sG_f/2),\quad
 F_{12}=-\mathrm i\sqrt s(W_g-sG_g/2),\\
 F_{22}&=p/2-s T+s^2 U/4 .
 \end{aligned}
$$
在 $\partial_x\partial_y [F(-\mathrm i x,-\mathrm i y)]$ 的原点用 [Rayleigh 差](triangle.md#三角形)，有
$$
     (k-s C)(p/2-s T+s^2 U/4)
                 +s(W_f-s G_f/2)(W_g-s G_g/2)\ge0 .                \tag{2}
$$
这里 $s$ 任意，右侧读数始终在同一个真实场 $H$ 上。

## 选取角度

按[同号比值](../anisotropy/harmonic.md#改变场强的两个界)的实稳定偏导证明，任意非负表方向再加一枚同号标签，其比值不增。重复使用得
$$
       G_f\le C\,a_f/M_f,\qquad U\le C\,a_f a_g/(M_f M_g).
$$
而 $k a_f\le 2 M_f W_f$。这也可直接由同一个 $F$ 在 $\partial_x[F(-\mathrm i x,-\mathrm i y)]$ 的原点用 Rayleigh 差得到。具体地 $F_{10}=-\mathrm i\sqrt s M_f,\ F_{20}=-s a_f/2$，代入后给
$$
        2 M_f(W_f-s G_f/2)\ge a_f(k-s C),
$$
再令 $s\downarrow0$。同理交换 $f,g$。

取 $s=k/(2 C)$，则 $0\le s G_f/2\le W_f/2$，$s U/4\le W_f W_g/(2k)$。代入 (2) 即得
$$
         k T\le p C+\tfrac52 W_f W_g ,
$$
故有 (1)。所有分母可先取连通图、严格正场表及正窗，最后连续延拓。

在[均匀图的记号](triangle.md#沿路长度的二阶矩)中，即使三分量、正场，也得到
$$
       \mathbf E D^2\le C\mathbf E D+
               C S\sum_x k_x(r_x^2+t_x^2) .
$$
这里切两步时须保留指定接法。证明见下节。本页没有在已经增键的各向异性图使用复转动。

## 不合并割口的版本

为避免估计三条指定路条件下的局部次数，沿 $i\to j$ 与 $x\to y$ 两个有向割口，取 $f=e_i+e_j,\ g=e_x+e_y$。割开后的质量由 $T(f,g,H)/h^2$ 上估，因为其中每份接法计非负，包含所求那一份。对 $k,p,W_f,W_g$ 的比较只涉及至多两根空轴的实矩，例如
$$
      W_f/h=E X_f X_g Y_f Y_\Sigma,\qquad p=E X_f X_g Y_fY_g .
$$
每一色仅有两枚腿。这时[实标签移动](triangle.md#沿路长度的二阶矩)逐项适用，得到
$$
      k\asymp k_{x-i},\quad p\le C p_{x-i},\quad
                 W_f/h+W_g/h\le C w_{x-i}.
$$
又 $C/h^2=A_\Sigma(f,g)\le K(\Sigma,f)K(\Sigma,g)=4S^2$，由 $C\le M_f M_g$ 及 Ward。故 (1) 对两个割口求和并除以 $VS$ 给出上面的二阶矩式，所用一步切口亦只有两根空轴。
