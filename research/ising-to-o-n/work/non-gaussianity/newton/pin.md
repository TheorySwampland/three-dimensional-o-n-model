# 第二次角比较时移走一根长腿

**研究推导，待复核。** 采用[内尺度的权比分离](separate.md)和[两个标记的外壳比较](reach.md)的三维零场最近邻铁磁球面、固定有限整数 $N\ge3$、偶周期磁化率端点及周期热力学极限。用 $p,x$ 表二荷时间与普通磁盒和的上增长指数，$\lambda=3-x$。不假设 Wick。有
$$
     \boxed{\qquad p\le12/11\quad\Longrightarrow\quad
              33\lambda^2+344\lambda-637\ge0 ,
              \qquad \lambda>1.6047 .\qquad}                       \tag{1}
$$
主要改动在[第二次比较 (6)](twice.md#第二次比较)的双角不等式之后。把六荷中的一枚真点腿和旧角二点交换，从而保持更高次数的两处间二荷。与原来的费用插值，小窗附近的距离求和只剩对数。

## 角图的两种插值

取 $p\le12/11$，固定 $\beta=21/11$。[初始算子 (8)](separate.md#初始算子越过原端点)及慢时间比较给 $\lambda\ge7/4-2/11$。反设 (1) 中的二次式严格负，所以 $\lambda<1.605$。在[外壳比较](reach.md#归约到两个相对位置)的磁纪录 $R$ 上，固定 $0<\eta<(\beta-\lambda)/2$ 充分接近上界，大窗 $F$ 和小窗 $Y$ 同该处，$h=\lfloor R^\eta\rfloor$。此处不要求该文的 $\Phi<0$。写 $D=|j|>4h,\ L=|j-\ell|>0,\ T=D\wedge(h\vee|\ell|)$。

在该处第一条桥 $P$ 的末图平方振幅 $b$ 上，写
$$
     C_{n,m}=\widehat{z_\ell^{n+m}\bar z_j^{\,n}\bar z_Y^m},
       \qquad H=C_{1,2},\qquad g=C_{1,0},\qquad V=G_b(Y,Y).
$$
在[小窗方差的估计](twice.md#小窗方差也保留)中已有
$$
           H^4\lesssim C_{2,4} V^2,\qquad g^4\le C_{2,0}.
$$
另在这份确定半径的 XY 图上用[钉点后的同号源 (2)](../reconnect/pin.md#钉点后的同号源)，以 $\ell$ 作钉点，以一枚 $j$ 为背景，其它两组分别是一枚 $j$ 和四枚 $Y$，得
$$
                   C_{2,4}\,g\le C_{1,4}\, C_{2,0}.
$$
两侧的实际半径幂相同。这给出 $H^4 g^9\lesssim C_{1,4} C_{2,0}^3 V^2$，因而
$$
 \begin{aligned}
          gH&\lesssim H^{2/3} C_{2,4}^{1/12}C_{2,0}^{1/4}V^{1/6},\\
          gH&\lesssim H^{5/9} C_{1,4}^{1/9} C_{2,0}^{1/3}V^{2/9}.
 \end{aligned}                                                       \tag{2}
$$
首行保留作插值。两式不除以 $g$，零值也允许。

沿用原证明，把 $V$ 限到 $O_*(a_h)$，以条件 Jensen 和真实磁高矩去掉例外。在 $\mathbb E_P T_j gH$ 中对 (2) 使用 Hölder。$C_{1,4}$ 对应的物理配对记为 $P_{1,4}$，它在两条 $j\to F$ 以外，含一条 $j\to\ell$ 及四条 $\ell\to Y$。用 $P_1=P_{1,2}, P_2=P_{2,4}$ 和 $K$ 如[原来的表](twice.md#第二次比较)。除任给负幂的误差外，同一积分至多为下列两式中较小者乘任意小幂，
$$
 \begin{aligned}
        I&=h^{-\lambda/6} P_1^{2/3}P_2^{1/12} K^{1/4},\\
        I'&=h^{-2\lambda/9} P_1^{5/9}P_{1,4}^{1/9} K^{1/3}.
 \end{aligned}                                                       \tag{3}
$$
各表均已回到原物理图。取 (3) 两式的几何平均时没有同时读取两份第二桥。

## 只换两部分位置的费用

用
$$
       I^{1/7}(I')^{6/7},\qquad
       E=3-\frac{223}{84}\beta+\frac{37}{28}\lambda
                                      -\frac{3}{14}\eta\lambda .
$$
当 $\eta\uparrow(\beta-\lambda)/2$ 时，
$308 E\to33\lambda^2+344\lambda-637$，故选定的 $\eta$ 可以使 $E<0$。

### $D\le8R,\ |\ell|\le32R$

[混合窗 (1)](mixed.md)在 $\ell$ 的外腿数由 $2n$ 改成任意固定 $m\ge1$ 时，给出
$$
                 P_{n,m}\lesssim_* B_R B_L^n B_T^m .
$$
事实上在该证明末段改取 $M_{n+2,n+m,2+m}$，对全大窗付 $C_* B_L^n B_R^{1+m} A_R^{-m}$，再除以 $w^m$。无需用 $m=2n$。另有 $K\lesssim_* B_R B_L^3/G(j,\ell)$。由磁纪录上的 $G(j,\ell)\gtrsim (R/L)a_R$，得到
$$
 \begin{aligned}
    I&\lesssim_* h^{-\lambda/6}R^{-\beta} A_R^{-1/2}
                        (L/R)^{1/4} L^{-19\beta/12}T^{-5\beta/3},\\
    I'&\lesssim_* h^{-2\lambda/9}R^{-\beta} A_R^{-2/3}
                        (L/R)^{1/3} L^{-5\beta/3}T^{-14\beta/9}.
 \end{aligned}
$$
每个二进档的位置数至多 $C L^3 T^3$。两行的 $L$ 总幂均正，合计至 $R$ 一档。$T$ 的总幂在上述比例下为
$$
                     3-\beta\left(\frac53-\frac{6}{7\cdot9}\right)
                        =3-\frac{11\beta}7=0 .
$$
所以对 $T\ge h$ 求和只付 $O(\log R)$。代入 $A_R^2=R^{-\lambda+o(1)}$，总和除以 $A_R^2$ 后至多 $C_*R^E$。

### $D>8R,\ |\ell|\le4D,\ L\ge D/2$

[在外盒加入两座小窗 (3)](reach.md#在外盒加入两座小窗)同理可取
$$
          P_{n,m}\lesssim_* \frac{a_D B_R^2}{a_R B_D}B_L^n B_T^m .
$$
指数 $m$ 只影响 $w$ 和 $Y$ 的次数。仍用 $K\lesssim_* a_R^{-1}a_D B_D^3\Theta_R$，其中 $\Theta_R=R^{-\beta}/a_R$。因 $L\asymp D$，
$$
 \begin{aligned}
     I&\lesssim_*h^{-\lambda/6}
             \frac{a_D}{a_R} B_R^{3/2}\Theta_R^{1/4}
                                       B_D^{5/6}B_T^{5/3},\\
     I'&\lesssim_*h^{-2\lambda/9}
             \frac{a_D}{a_R} B_R^{4/3}\Theta_R^{1/3}
                                         B_D B_T^{14/9}.
 \end{aligned}
$$
按 $O(D^3 T^3)$ 个位置，$T$ 的总幂同上为零。两行的 $D$ 总幂分别不超过 $3-\lambda-5\beta/6$、$3-\lambda-\beta$，均严格负，因为 $\lambda\ge7/4-2/11$。合计到 $D\asymp R$ 后仍付 $C_* A_R^2 R^E$。

## 合计

[其余位置](reach.md#第一处仍在原盒)仍按 $I$ 求和。具体地，$D\le8R,\ |\ell|>32R$ 和 $D>8R,\ L<D/2$ 两部分，除以 $A_R^2$ 后均至多付 $C_* R^\Psi$，其中
$$
                 \Psi=6+\lambda-4\beta-\eta\lambda/6<0
$$
由 $\lambda<1.605$ 即得。$D>8R,\ |\ell|>4D$ 的总幂至多 $\Psi+(\lambda-\beta)/3$。无内边表 $Z$、第一标记在 $Q_{4h}$ 以及第一次比较前的初末两项只需 $2\eta<\beta-\lambda$ 及[原来的负幂条件](reach.md#归约到两个相对位置)，均成立。

因此[第一次比较 (4)](twice.md#第一次比较)右侧比 $A_R^2$ 小固定幂，矛盾，证明 (1)。代入 $1.6047$ 时二次式仍严格负。另因 (1) 的证明只在该数值使用严格余量，稍微降低 $6/7$ 的插值比例使 $T$ 的总幂严格负，并用[内尺度权比分离](separate.md#初始算子越过原端点)，可得某个 $\epsilon_1>0$，使 $p\le12/11+\epsilon_1$ 时仍有 $\lambda>1.6047$。
