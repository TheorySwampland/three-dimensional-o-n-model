# 在一条普通桥上把真格点余磁换成平滑磁窗

**研究推导，待复核。** 取[三臂前缀](threeprefix.md#末端和已读资料)的三维最近邻、偶周期磁化率端点 $\beta_*$、W、$N\ge3$ 及内尺度 $r$ 的假设。本页不需要外尺度。固定非负光滑 $v$ 支在 $Q_{1/10}$。给普通桥用两枚非负紧支光滑母窗 $a,b$，都支在三个坐标均大于一的区域，按内磁窗
$$
                       [a](i)=a(i/r)/(r^3\sqrt{g_r})
$$
读，简写为 $\mu_{ab}$。$a,b$ 可相同。在这条桥后重抽真实余图的第三轴 $Y$，联合测度记为 $\widehat\mu_{ab}$，保持原来质量。用 $T_i$ 表桥上在 $i$ 的全部实际停留，$q_i=1-T_i$。写
$$
   L_i=\frac{T_i}{r^3 b_r},\qquad v_i=v(i/r),\qquad
            M=\frac1{r^3\sqrt{k_r}}\sum_i v_i T_iY_i .
$$
这里 $Y_i$ 用余图实际半径，未另作格点场归一。取非负光滑近似单位 $\rho_\epsilon$，支在半径 $\epsilon$ 内，记
$$
    Y_\epsilon(x)=Y_{[\rho_\epsilon(\cdot-x)]},\qquad
                M_\epsilon=\sum_i v_i L_iY_\epsilon(i/r).
$$

## 二阶逼近

记 $A=G*a,\ B=G*b,\ G(x)=1/|x|$，则
$$
 \boxed{\begin{gathered}
    \lim_r\int M^2\,d\widehat\mu_{ab}
       =\tfrac13\iint v(x)v(y) A(x)G(x-y)^2 B(y)\,dx\,dy,\\
    \lim_{\epsilon\downarrow0}\limsup_r
             \int |M-M_\epsilon/\sqrt3|^2 d\widehat\mu_{ab}=0 .
 \end{gathered}}                                                      \tag{1}
$$
这里和以下 $\lim_r$ 始终先送偶周期热力学极限。常数 $1/\sqrt3$ 来自真三荷与真二荷的不同定标。特别当 $a,b$ 为[前缀页](threeprefix.md#末端和已读资料)的 $f_D,f_D$ 或 $f_D,p_0$，第一行在取格距极限后对大 $D$ 有共同上界。

## 两枚三荷

记 $\Pi(i a,ij,ij,j b)$ 为四份指定普通桥的总质量，$a,b$ 仍用磁窗单位，重复的 $ij$ 逐根编号。在原路上切开 $i,j$ 的两次时间，再在余图读 $Y_iY_j$，有
$$
 \int T_iT_jY_iY_j\,d\widehat\mu_{ab}
       =\Pi(i a,ij,ij,j b)+\Pi(i b,ij,ij,j a).
$$
两位置相同也计两种次序。用三个互异的共纵轴零向量 $l,n,h$，即 $(e_1+\mathrm i u)/\sqrt2$，$u\perp e_1$ 为实单位向量。令 $l_i=l\cdot\mathbf S_i$ 等。按[实配对](../../continuity/real-wick.md#被标记的一条路)，
$$
  \langle l_i^3 n_j^3 h_a h_b\rangle
       =18(l\cdot n)^2(l\cdot h)(n\cdot h)
           \big[\Pi(i a,ij,ij,j b)+\Pi(i b,ij,ij,j a)\big].          \tag{2}
$$
每种次序有三乘三种选择，两根 $ij$ 还可互换。由[真三荷取等](transverse.md#结论)，在 $x=i/r,y=j/r$ 互离的紧区，除以 $k_r$ 后方括号趋于
$$
      \tfrac16\big[A(x)B(y)+A(y)B(x)\big]G(x-y)^2 .
$$
真三荷在两点各给 $1/\sqrt6$，普通腿为磁单位。为在 (2) 中用普通窗，先分割为互离的小盒。两枚普通窗同处或相邻小盒的部分在通常二阶范数下趋零，由普通四阶上界和局部可积的二点幂界得到。也可把其各自体积为 $O(\delta^3)$ 的小盒磁窗按四范数 $O(\delta^{3-\rho/2})$ 估计，普通磁二点取任一可用的 $\rho<3$，相邻盒总数为 $O(\delta^{-3})$。由一张坐标面把全部普通腿与两处高荷分开，另一侧用[两枚三荷的反射范数](vanishing.md#三枚三荷的分离费用)，故这个误差在 $k_r$ 单位可略去。

对近对角，设 $d\asymp 1+|i-j|_\infty\ll r$。用[两访中心化恒等式 (3)](../reconnect/third.md#把接线读成中心化局部词)及该页同侧处理，两枚普通窗可用第一坐标面同时隔开。两枚三荷的中心化差在六个近镜面用[假设的上界](majorization.md#假设与结论)，再由[远反射传播](../../continuity/prediction.md#结论)得
$$
   0\le \int T_iT_jY_iY_j\,d\widehat\mu_{ab}
          \lesssim_{a,b} k_r(r/d)^{3+\delta-1/2},
                   \qquad \delta<1/2 .
$$
因此 (1) 第一行无对角余量。

## 一枚三荷和一枚二荷

先说明下面用到的混合 Wick 公式。在互离位置放一枚真三荷、一枚真二荷和固定数目普通腿，用各自的 $r$ 级单位。在互离小盒作位置积分，真二荷用 $z^2/b_r$ 时给 $z_{\rm G}^2/\sqrt2$，真三荷用 $z^3/\sqrt{k_r}$ 时给 $z_{\rm G}^3/\sqrt6$，两者都禁自配。高荷可各自取不同方向。确实选一张坐标面隔开两枚高荷，取足够小的盒，令其它腿也都与此面有正间隙。三荷侧的反射平方由[真三荷分离界](../reconnect/three.md#等距量级的多点)控制，因每个普通腿盒都与其它盒隔开，同侧只有一枚三荷，反射后可把其与镜像用同一平面读。普通实色可先放开为同一平面正负荷配对和。二荷侧由[真空张量逼近](../plateau/selector.md)和固定高矩，先把真二荷的光滑积分换成磁平滑乘积。误差由通常二阶范数及反射 Cauchy 控制。固定平滑度时只剩一枚三荷和普通腿，两根平滑腿靠近的部分可如 (2) 后先在二荷侧按普通磁高矩去掉。使用[单枚真三荷投影](pole.md#结论)再合并平滑腿即得。不同方向用实正交变换及线性组合。可对非负乘积窗求和，也可由内侧的简单函数逼近读取下述非负指定配对。

对 $i\ne j$，切开原路及余图给
$$
 \int T_iT_j Y_iY_u\,d\widehat\mu_{ab}
   =\Pi(i a,ij,j b,iu)+\Pi(i b,ij,j a,iu) .
$$
取 $l=(e_1+\mathrm i e_3)/\sqrt2$，$n=(e_1+\mathrm i e_2)/\sqrt2$，$h=\bar n$。在
$\langle l_i^3 n_j^2 h_a h_b S_u^3\rangle$
中 $S_u^3$ 指第三坐标。它只能接 $i$。剩下 $i,j$ 各两腿，$a,b$ 之间不能互接，故恰有上述两种接法，颜色系数相同且非零。按刚证的混合式，在互离小盒上积分后，左端除以 $\sqrt{k_r} b_r\sqrt{g_r}$ 的密度极限为
$$
 \frac1{\sqrt{12}}\big[A(x)B(y)+A(y)B(x)\big]
                          G(x-y)G(x-u/r).
$$
所有待积分配对非负，所以取下极限时只须用互离小盒逼近，允许先去掉任意近碰。于是
$$
 \liminf_r\int M M_\epsilon\,d\widehat\mu_{ab}
 \ge\frac1{\sqrt{12}}\iint v(x)v(y)
     \big[A(x)B(y)+A(y)B(x)\big]G(x-y)
                               (G*\rho_\epsilon)(x-y)\,dx\,dy .
                                                                    \tag{3}
$$

## 两次时间和普通磁窗

固定 $\epsilon>0$，由[真实普通桥](../saturation/zero.md#牛顿平台)及末图磁读数，得到
$$
   \lim_r\int M_\epsilon^2\,d\widehat\mu_{ab}
       =\iint v(x)v(y) A(x)B(y)G(x-y)
                     G(\rho_\epsilon(\cdot-x),\rho_\epsilon(\cdot-y))
                                                        \,dx\,dy .
$$
这里两枚时间的次序在对称测试上给 $2\alpha^2=1$。明确地，将光滑平移族先以有限网逼近，误差受紧支时间和固定非负磁窗的高矩控制。用一枚额外真实桥读取余图两磁腿，即可用多桥乘积律及时间高矩。对更高次磁矩同样按有限个实配对求和。高矩也可先在原图用[时间标记的上界](../arrival/remote.md#标记及末图的矩)的内端版本，或以真二荷和磁窗的正表展开。这里两枚桥的端点全为固定光滑磁窗。

上述平滑协方差及 (3) 的平滑势都由 $C G(x-y)$ 上控，因 $\rho_\epsilon$ 取固定光滑核的伸缩。故最后两式依次送 $\epsilon\downarrow0$ 后，右边分别为 (1) 第一行的三倍与 $\sqrt3$ 倍。对平方展开即得第二行。
