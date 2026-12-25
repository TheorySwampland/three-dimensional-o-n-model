# 二荷比趋零时四荷混合量的相对误差

**研究推导，待复核。** 取[留一枚近端的三次方传递](cubicratio.md#结论)的全部假设。三维最近邻零场球面，$N=3,4$，偶周期磁化率端点，W，磁盒和上指数二，内端 $r$ 为作过近胞选择的共同回归档，外端 $s$ 为可积二荷牛顿纪录，$s g_s/(r g_r)\to1$。先送热力学体积。磁端 $h_l$、$B_m$、$q_{uv}=c_v/c_u$、$\tau_l,\sigma_l$ 用[三尺度约定](tower.md#记号与结论)。

## 结论

即使 $q_{rs}\to0$，仍有
$$
 \boxed{\qquad
   a_{rs}:=\frac{B_4(h_r^2,h_s^2)}{\sigma_r q_{rs}}\to1,\qquad
   A_{rs}:=\frac{B_4(h_r,h_s^3)}{\sigma_r(\tau_s/\tau_r)}\to1 .
 \qquad}                                                              \tag{1}
$$
两式都可用于任意二进子段。末式分母用真三荷的实际振幅比，不从其绝对误差推相对误差。

当 $q_{rs}$ 有正下界时，由[两枚外腿](../replica/outward.md#结论)、[三枚外腿](cubicratio.md#结论)和[真三荷比](../replica/cube.md#结论)已经得到两式。下设 $q_{rs}\to0$。沿用[三荷零比时的办法](../radiallaw/ratio.md#半平面和传递的三个输入)，但最远窗须放大两次。

## 三个尺度的系数

固定 $0<x<1$，选 $t$ 为 $c_t/c_r$ 首次不超过 $x$ 的二进档。则 $q_{rt}\to x$，$r\ll t\ll s$。记
$$
    y=q_{ts}\to0,\qquad L=\tau_s/\tau_t,\qquad
    n=\frac{B_4(h_r,h_t,h_s^2)}{\sigma_r x^3 y}.
$$
对每个固定 $\epsilon>0$，由[按区间相乘的幂界 (3)](tower.md#远镜中的相对范数)和[三枚外腿上界 (2)](cubicratio.md#结论)，
$$
 y^{3+\epsilon}\lesssim_\epsilon L\lesssim_\epsilon y^{3-\epsilon},
 \qquad \sigma_s/\sigma_t\lesssim_\epsilon y^{6-\epsilon},
 \qquad M_3(r,s)+M_3(t,s)\lesssim_\epsilon y^{3-\epsilon}.
                                                                    \tag{2}
$$
另有 $0\le n\le(2+o(1))a_{ts}$，由[三尺度乘积前的二次式比较](tower.md#通量与分段)，其中 $M_3(r,t)\to x^3$。

给 $F=Xh_r+Yh_t+Uh_s$，变量在上半平面。考虑
$$
         \mathcal N=B_4(F^4)/\sigma_r,\qquad
         \mathcal D=B_3(F^3)/\tau_r .
$$
$\mathcal N/\mathcal D$ 的虚部非负，由[增加一枚真根后的对数导数](../radiallaw/ratio.md#半平面和传递的三个输入)把三、二次换成四、三次即得。确切地，在三枚固定正根上加正源 $-\mathrm i u z_0$ 与反源 $-\mathrm i\bar z_F$，对 $u$ 的对数导数在零处为 $-B_4(F^4)/B_3(F^3)$。乘任一正常数、对变量作正缩放并在分母非零处取极限，所得分式仍有同样性质。其余变量取实数时用边界值。

写成
$$
 \begin{aligned}
  \mathcal D&=D_0+3UD_1+3U^2 y D_2+U^3 L D_3,\\
  \mathcal N&=N_0+4UN_1+6U^2 y N_2+4U^3 L N_3+U^4\sigma_s/\sigma_r .
 \end{aligned}
$$
$N_0,D_0$ 的系数有界。按[一根远腿的传递](tower.md#记号与结论)、[三荷零比的相对比较](../radiallaw/ratio.md#结论)、内段正比的三次方及[六次方](../replica/sixth.md#结论)，逐系数有
$$
 \begin{array}{ll}
    D_1\to P=X^2+2xXY+x^3Y^2,
      &D_2\to Q=xX+x^3Y,\quad D_3\to x^3,\\
    N_1\to H=X^3+3x X^2Y+3x^3 XY^2+x^6 Y^3. &
 \end{array}
$$
例如 $N_1$ 中的 $X^2Y$ 系数由固定两枚 $h_r$ 的一次换窗给出，$XY^2$ 系数由留一枚 $h_r$ 的一次换窗给出。三荷母窗约定若用 $(2,3)^3$，可把半径换为四倍并相应放缩母窗，见[同一换算](interlace.md#交错的两个首一多项式)。剩下的是恒等式
$$
 \begin{aligned}
    N_2&=q_{rt}a_{rs}X^2+2x^3 nXY
                          +(\sigma_t/\sigma_r)a_{ts}Y^2,\\
    N_3&=(\tau_t/\tau_r) A_{rs}X+(\sigma_t/\sigma_r)A_{ts}Y.
 \end{aligned}                                                       \tag{3}
$$

## 第一次放大最远窗

令 $U=T/y$，将分子分母各乘 $y$。由 (2)，$\mathcal N$ 的三、四次外窗项在缩放后趋零，$\mathcal D$ 的三次外窗项也趋零。若 $N_2$ 有系数极限 $K$，约去共同因子及正常数，得到
$$
              \frac{H+\tfrac32 T K}{P+TQ}.
$$
作为 $T$ 的函数，这个分式在实 $X,Y$ 上要求
$$
                       \tfrac32 KP-HQ\ge0 .                         \tag{4}
$$
若 $N_2$ 须先除以趋于无穷的正数才有极限 $K$，则可对分子作相同除法，此时 (4) 改为 $KP\ge0$。

先证 $a_{rs}$ 有界。否则把 $r$ 换为区间内使 $a_{r,s}$ 最大的初端并取发散列，此时仍有 $q_{rs}\to0$。取 $x=1/2$，在上段把分子除以 $a_{rs}$。因 $a_{ts}\le a_{rs}$ 且 $n\le(2+o(1))a_{ts}$，可以取到 $K$。$P$ 分解为两条不同实直线，在每条直线的非零点变号。故 $KP\ge0$ 迫使 $K$ 为 $P$ 的倍数。比 $X^2$ 系数得 $K=xP$，再比 $Y^2$ 系数得 $a_{ts}/a_{rs}\to x^{-2}>1$，矛盾。

现在取子列 $a_{rs}\to a$。对每个 $0<x<1$ 选上述 $t$，再取子列使 $a_{ts}\to b,\ n\to d$。$b,d$ 有不依赖 $x$ 的界，因为刚证的有界性适用于任意所选子段。在 (4) 用 $X=u x^2,\ Y=1$，除以 $3x^8/2$ 得
$$
 (a u^2+2d u+xb)(1+2u+xu^2)
     -\tfrac23(xu^3+3u^2+3u+x)(u+1)\ge0 .
$$
当 $x\downarrow0$，对 $d$ 的任一聚点 $d_*$，
$$
        2(a-1)u^3+(a+4d_*-4)u^2+2(d_*-1)u\ge0
                                      \quad(u\in\mathbb R).
$$
故三次及一次系数均为零，得到
$$
                         a=1,\qquad d\to1\quad(x\downarrow0).       \tag{5}
$$
第一式证明 (1) 的首项，特别是每个固定 $x$ 对应的 $b$ 也等于一。

## 第二次放大最远窗

令 $U=Ty/L$，分子分母各乘 $L^2/y^3$。低于二次的外窗项趋零，因 $L/y^2\to0$。四次项也趋零，因 $(\sigma_s/\sigma_r)y/L^2\to0$。由 (3)、(5)，本次 $N_2$ 的极限为
$$
                K=xX^2+2x^3 dXY+x^6Y^2 .
$$
若沿共同子列 $A_{rs}\to A,\ A_{ts}\to B$ 有限，则约去 $T^2$ 和正常数后得到
$$
         \frac{K+\tfrac23 T(x^3 A X+x^6 B Y)}
                           {xX+x^3Y+x^3T/3}.
$$
取实 $Y,T$，看成 $X$ 的分式。其在 $X=-x^2(Y+T/3)$ 的留数必须非正。代入并除以正因子，记 $v=T/3$，得到
$$
          (1-2d+x)Y^2+2(1-d-A+xB)Yv+(1-2A)v^2\le0 .                \tag{6}
$$

同样，若 $A_{rs}$ 无界，取区间中最大的初端，$x=1/2$，取到 $A_{ts}/A_{rs}\to b'\in[0,1]$。把本次分子再除以 $A_{rs}$，极限中 $K$ 消失，留数判据变成
$$
                           (-1+xb')Yv-v^2\le0 .
$$
这要求 $xb'=1$，矛盾。故 $A_{rs}$ 在所取子段上一致有界。

对 $A_{rs}$ 任一聚点 $A$，再令 $x\downarrow0$。由 (5)，$d\to1$，且 $xB\to0$。由 (6) 得
$$
                        -Y^2-2AYv+(1-2A)v^2\le0 .
$$
取 $Y=-Av$ 即 $(1-A)^2\le0$，故 $A=1$，完成 (1)。
