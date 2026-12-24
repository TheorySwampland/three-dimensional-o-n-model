# 强磁源下一个实方向的混合导数

**研究推导，待复核。** 在[两种角源的高斯极限](coherent.md)外再用一次固定长度。只要对数导数里有一个给平面两种荷加同样实磁场的方向，二阶以上就能多读一阶 $1/t$ 修正。这里没有得到所有方向都反号时的修正，也没有由此排除 W。

## 结论

沿用[波函数和电荷律](coherent.md#波函数和电荷律)的全部记号、三维最近邻、周期磁化率端点、固定有限 $N\ge3$、W 及[可积二荷牛顿纪录](../plateau/selector.md)。普通磁核 $G(x)=1/|x|$，$p=G*f$，$U=\{f>0\}$。依次送偶周期热力学体积、格距和 $\min(t_+,t_-)$ 到各自极限，$t=t_++t_-$。令
$$
     \partial_{a,b}F=\left.\frac{d}{ds}\right|_{s=0}
                     F(\,\cdot+sa,\,\cdot+sb),\qquad
     D_v=\partial_{vp,vp},\qquad
     q_{a,b}=G*(a-b),
$$
$u,v,a,b$ 等测试都取 $U$ 中的实光滑紧支窗，$p$ 在 $U$ 光滑且严格正，所以 $D_v$ 包含全部同向磁窗导数。$X,Y$ 为所引页两份独立协方差 $G$ 的实高斯场。

在任意有限组方向的任意固定 Taylor 阶上，与所引页的随机整函数联合有
$$
  \boxed{\qquad
    t\big[D_v\log F(a,b)-D_v\log F(0,0)\big]
         \ \Longrightarrow\
          \int v q_{a,b}^2-(X-Y)(v q_{a,b}).
       \qquad}                                                      \tag{1}
$$
即上式取零点处系数，$\log F$ 用 $F(0,0)=1$ 的解析分支。特别是
$$
 \begin{aligned}
     t D_v\partial_{a,b}\log F(0,0)
                    &\ \Longrightarrow\ -(X-Y)(v q_{a,b}),\\
     t D_v\partial_{a,b}\partial_{c,d}\log F(0,0)
                    &\ \longrightarrow\ 2\int v q_{a,b}q_{c,d}.
 \end{aligned}                                                      \tag{2}
$$
在第二式再加入任意正数目的固定导数，极限为零。

## 用真实变量乘法

令 $\varphi_{\epsilon,x}$ 是实光滑紧支近似单位，$\epsilon$ 足够小，使 $x\in\operatorname{supp}v$ 时平滑窗都在 $U$。采用[平面平方的横向替代 (5)](../skew/mixing.md#纯平面平方可以在两端同侧换成横向真实读数)，有只读 $y$ 的实变量 $B_{R,\epsilon}(v)$ 使
$$
  \lim_{\epsilon\downarrow0}\limsup_R
      \left\|B_{R,\epsilon}(v)
           -\int v(x)\left(
                 Z_{\varphi_{\epsilon,x}} Z^-_{\varphi_{\epsilon,x}}
                    -G(\varphi_{\epsilon,x},\varphi_{\epsilon,x})
                            \right)dx\right\|_{L^4(0)}=0 .
$$
这里 $L^4(0)$ 指零场。原式若用格点零场期望扣中心，固定 $\epsilon$ 送 $R$ 后与这里相同。所引页将窗放在半空间内是为随后和盒缝读数配对，单用其 (5) 时任一紧支窗均可平移，带号窗可作差。

定义
$$
 \begin{aligned}
    p_\epsilon(x)&=G(f,\varphi_{\epsilon,x}),\\
    E(a,b)&=\exp\{Z_a+Z_b^--t G(f,a+b)\},\\
    \mathcal T_{v,\epsilon}F&=\int v(x)
         \left[\partial_{\varphi_{\epsilon,x},0}
                       \partial_{0,\varphi_{\epsilon,x}}
                      -G(\varphi_{\epsilon,x},\varphi_{\epsilon,x})\right]F\,dx .
 \end{aligned}
$$
因 $B_{R,\epsilon}$ 与[等距映射 (1)](coherent.md#波函数和电荷律)可交换，将上述近似乘 $E(a,b)$ 后取像，得
$$
   \left(B_{R,\epsilon}(v)-t^2\int v p_\epsilon^2\right)F(a,b)
            =t D_v F(a,b)+\mathcal T_{v,\epsilon}F(a,b)+o_{R,\epsilon}(1).
                                                                    \tag{3}
$$
这个等式在固定 $t$ 下对每个固定 Taylor 系数成立，误差按先 $R$ 再 $\epsilon$ 的次序二阶均方消失。确实每枚未经定心的磁窗插入，都给出相应导数加 $t p_\epsilon(x)$。一次导数所用的窗 $\int v(x)p_\epsilon(x)\varphi_{\epsilon,x}\,dx$ 可在 $\epsilon\downarrow0$ 时换回 $vp$。额外固定次磁窗以及从零场换到固定 $t$ 的指数，均在原始自旋上用 Hölder 和磁窗指数上界控制。

将 (3) 除以 $F(a,b)$ 并减去零点常数项，左边全部消去。在固定次数的形式系数中，除法只是 $F(0,0)=1$ 下的有限次多项式运算。故令 $Y_{R,t}$ 为 (1) 左边的任一所取系数，则
$$
      Y_{R,t}=
       \left[-\frac{\mathcal T_{v,\epsilon} F(a,b)}{F(a,b)}
                        +\mathcal T_{v,\epsilon} F(0,0)\right]_{\rm coeff}
                         +o_{\mathbb P}(1).                         \tag{4}
$$
误差仍先在固定 $t$ 下按上述次序取限。这里无需在增长的 $t$ 下先让零场替代误差一致小。

## 换序及两份实场

说明 (4) 右侧可先固定 $\epsilon$ 送实磁源到无穷，最后再令 $\epsilon\downarrow0$。首先 $\mathcal T_{v,\epsilon}F$ 每个固定系数的二阶均方由 (1) 所用的同一等距映射给出。取两个平滑宽度相减，在原始自旋上，差是中心化平面二次式之差乘若干定心磁窗。这里平面二次式采用的线性腿是
$$
        Z_\varphi-t G(f,\varphi),\qquad
        Z_\varphi^--t G(f,\varphi).
$$
固定任意 $t,\epsilon,\epsilon'$，格距极限后全部这些定心磁窗都是同一份零均值圆对称复高斯读数。故所得二阶均方与 $t$ 无关。它在 $\epsilon,\epsilon'\downarrow0$ 时趋零，因 $G^2$ 局部可积，平滑后的二次式在高斯空间任意固定阶都是 Cauchy 列。
而 $F$ 的有限组系数在格距极限后对 $t$ 一致紧。故在 (4) 的右侧，对已完成 $R$ 极限的任意聚点，可用固定小 $\epsilon$ 的式子逼近，误差依概率对 $t$ 一致。这给出所需换序。空间积分也可先用有限点求积，误差按同一二阶矩估计 在格距极限后对 $t$ 一致。

最后记
$$
      F_\infty(a,b)
          =\exp\{X(a)+Y(b)-G(a-b,a-b)/2\}.
$$
固定 $\epsilon$ 时，按[两份实场 (2)](coherent.md#随机整函数的极限)将 (4) 中的 $F$ 换成 $F_\infty$。记
$q_\epsilon(x)=G(\varphi_{\epsilon,x},a-b)$，则
$$
       \frac{\mathcal T_{v,\epsilon}F_\infty}{F_\infty}
          =\int v(x)
             (X(\varphi_{\epsilon,x})-q_\epsilon(x))
             (Y(\varphi_{\epsilon,x})+q_\epsilon(x))\,dx.
$$
混合导数的收缩恰被 $\mathcal T_{v,\epsilon}$ 中的负常数项扣去。再在 (4) 减去零点的读数，含 $XY$ 的项消去。令 $\epsilon\downarrow0$ 得到 (1)。

## 同时放入任意多个实方向

更强地，设 $U_v= Z_{vp}+Z^-_{vp}-2tG(f,vp)$，$\widehat Z_g=Z_g-tG(f,g)$，$\widehat Z_g^-=Z_g^--tG(f,g)$。以
$$
    Q_{v,\epsilon}=\int v(x)
       \left(\widehat Z_{\varphi_{\epsilon,x}}\widehat Z^-_{\varphi_{\epsilon,x}}
                          -G(\varphi_{\epsilon,x},\varphi_{\epsilon,x})\right)dx
$$
表平滑的定心二次式。取任意多枚 $U_v$ 和任意多枚 $\widehat Z_g,\widehat Z_k^-$，总数至少二。若有 $j$ 枚 $U_v$，则对应的 $\log F$ 在零点的联合导数乘 $t^j$ 有如下极限。

取与 $X,Y$ 独立的实中心高斯场 $\xi$，协方差也为 $G$。**只就 $\xi$ 取累积量**，每一枚标签替换为
$$
   \begin{aligned}
          \widehat Z_g&\ \mapsto\ X(g)+\mathrm i\xi(g),\\
          \widehat Z_k^-&\ \mapsto\ Y(k)-\mathrm i\xi(k),\\
          U_v&\ \mapsto\ -\int v\left[
                      XY+\mathrm i(Y-X)\xi+{:}\xi^2{:}\right].
   \end{aligned}                                                      \tag{5}
$$
这里的累积量是对复值随机变量按多线性延拓的通常累积量。场乘积一律按共同平滑后取极限，$\xi^2$ 扣去平滑后的均值。结果是 $X,Y$ 的随机读数，与 (1) 联合取限。

例如两枚实方向已有
$$
 \boxed{\begin{aligned}
    t^2 D_v D_u\log F(0,0)
       \ \Longrightarrow\,
       &2\iint v(x)G(x-y)^2 u(y)\,dx\,dy\\
       &-\iint v(x)(X-Y)(x)\,G(x-y)\,(X-Y)(y)u(y)\,dx\,dy .
 \end{aligned}}                                                       \tag{6}
$$
第二项中不另扣均值。它的均值正好抵消第一项。以上取限都指依分布收敛，(6) 未声称原对数导数的一致可积性。

为证 (5)，固定格点图的一份记录，把 $\mathcal U$ 看成常数项为一的线性泛函，通过通常的矩与累积量关系定义联合累积量。它对各自变量多线性，总阶数至少二时，只要有一枚标签是仅依赖 $y$ 的读数就等于零。这由 (1) 所用的与这类乘法可交换的性质直接得到。上文的替代给
$$
  tU_v+Q_{v,\epsilon}
       =B_{R,\epsilon}(v)-t^2\int v p_\epsilon^2+o_{R,\epsilon}(1)
$$
于固定 $t$ 的物理律中。误差可用任意固定阶矩，因为零场的四阶逼近与各固定阶一致上界给出插值，固定 $t$ 的实指数另用 Hölder 支付。这里各阶一致上界只需在固定 $\epsilon$ 取格距上极限以后使用，平滑高斯二次读数及真二荷矩和前节相同。

因此在联合累积量中可同时将每枚 $tU_v$ 换成 $-Q_{v,\epsilon}$，只留依概率消失的误差。具体地，任何含至少一枚误差的矩块由等距性及 Hölder 趋零，其余矩块紧，有限次乘积足够。替换后所有标签都只用定心磁窗，在固定 $\epsilon$ 取格距极限后，相关物理矩一律由同一个零均值高斯场计算，与 $t$ 无关。因此前节的平滑换序对全部矩块同时适用。

最后，[整函数极限 (2)](coherent.md#随机整函数的极限)恰等于
$$
       \mathbf E_\xi\exp\{X(a)+\mathrm i\xi(a)+Y(b)-\mathrm i\xi(b)\}.
$$
取 Taylor 系数即给出每个矩块的极限。特别
$(X+\mathrm i\xi)(Y-\mathrm i\xi)$
扣去一次 $\xi$ 的平滑方差即得 (5) 的被积式。由此证明 (5)，对最后两枚二次式算协方差得到 (6)。
