# 三维 XY 磁化起点的同温度场上界

研究推导，待复核。令 $\beta_\chi\le\beta\le\beta_c$，$m=0$，允许两个端点重合。接[条件磁化与比热](radius.md)，用相同的零场二点幂 $p,q$，$1<p<3/2$。$M=M_\beta(h)$ 为正场体磁化。则
$$
 \boxed{\qquad
        M^{1+(14+4q)/p}\le C h\log^{(3+2q)/p}(2/h).
 \qquad}                                                            \tag{1}
$$
整个区间可用 $q=2$，若 $\beta>\beta_\chi$ 还可取 $q=3/2$。特别有某个 $\epsilon>0$ 使
$$
       M_{\beta_c}(h)\le C h^{1/23+\epsilon}\qquad(0<h\le1).
$$
由 Ginibre 对全部 $0<\beta\le\beta_c$ 也成立。此前[同温度估计](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/circle.md)给端点 $1/33$。严格在起点下侧时仍应使用[跨温度估计 (3)](../xy/endpoint.md)的更强指数。本文不把跨温度估计移到端点。

## 取两种非零磁化水平

写 $F_h(x)=\mu_h(s_0\cdot s_x)$，$g(l)=G(l e_1)$，$G=F_0$。取充分小的固定 $b>0$。令 $t$ 满足 $M_\beta(t)=bM$，$0<t<h$。存在性由磁化连续及 $M_\beta(0+)=0$ 得到。下文用
$$
           F_h(e_1)-F_t(e_1)\ \ge\ c M^4 r/X_r
                            \ \ge\ c' M^{2+4/p},
       \qquad r=\min\{l\ge1:g(l)\le M^2\}.                          \tag{2}
$$
这里不能先把 $t$ 换成零再在整个磁化区间上使用 (2) 所需的比热估计，因为它要用磁化的下界。

给出[一束平行线](../../../ising-to-o-n/work/xy-threshold/field.md#沿一束线求和)适用于两个非零水平的细节。对两种场均有
$$
                    G\le F_s\le G+M_\beta(s)^2,\qquad
                              F_s\ge M_\beta(s)^2 .
$$
取 $z_1=0$，$|z|_1\le r/2$。从 $z$ 沿第一轴走到首次 $G\le M^2$，步数记为 $s_z$。由位置比较，$1\le s_z\le r$，且首次处 $G\ge c_0 M^2$，因为邻步点积比有正下界。取固定整数 $D$ 使 $g(Dr)\le c_0 g(r)/8$，再取 $b^2\le c_0/8$。则 $F_t/F_h$ 在首次处至少为 $c_0/2$，走到 $Dr$ 处至多为 $c_0/4$。其间 $M^2\le F_h\le2M^2$。

用[两组正场的 Gram 式 (5)](../../../ising-to-o-n/work/xy-threshold/donor.md)，取 $i=0,j=e_1$，$w$ 为一键差，$V_x$ 为两荷供体。取 $S$ 为上述每线步数 $s_z+1,\ldots,Dr$ 处的点。则对
$$
                         W=\sum_{x\in S}\frac{V_x}{F_h(x)F_h(x-e_1)}
$$
有 $|\langle w,W\rangle|\ge c r^2$，由逐线相消。Gram 式中供体内积的第二项带负号，所乘两个角矩非负，可舍去。首项用四腿配对上界，得
$$
        \|W\|^2\le C M^{-4}\sum_{x,y\in S}F_t(x-y)
                     \le C' M^{-4}r^3 X_r .
$$
因 $X_{2Dr}\le C_D X_r$ 且 $M^2 r^3\le C X_r$，加上的常数项不影响估计。$\|w\|^2=2(F_h(e_1)-F_t(e_1))$，Cauchy 即给 (2) 第一项。再由 $r\le C M^{-2/p}$、$X_r\le C r^{3-p}$ 得第二项。

## 只沿这段场强积分

写 $\ell=\log(2/h)$，$R=\lceil (A_0\ell/M^2)^{1/p}\rceil$。对 $t\le s\le h$，$M_\beta(s)\ge bM$ 且 $\log(2/s)\le C\ell$。最后一步由[原同温度上界](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/circle.md#结论)及 $M\ge c h$ 得到，后者只需删去所有空间键。于是[比热 (2)](radius.md#结论)统一给这一段的每点总键能方差上界 $C R^{3-p+2q}\log(2R)$。

在周期盒内，以 $U$ 为全部近邻点积和、$S_X=\sum_i X_i$。有
$$
 \begin{aligned}
    3\big(F_{h,V}(e_1)-F_{t,V}(e_1)\big)
         &=\frac1V\int_t^h \operatorname{Cov}_s(U,S_X)\,ds\\
         &\le\left(\frac1V\int_t^h\operatorname{Var}_s U\,ds\right)^{1/2}
                       (M_V(h)-M_V(t))^{1/2}.
 \end{aligned}
$$
对固定 $t>0$，第一因子可用[径向上界](../../../ising-to-o-n/work/uniform-phase-diagram/arm/radial.md#结论)在积分内控制到 $C t^{-2/3}$ 的每点方差，再用逆 Fatou。代入 (2) 得
$$
          M^{4+8/p}\le C h M R^{3-p+2q}\log(2R)
                   \le C' h \ell^{(3+2q)/p} M^{3-(6+4q)/p}.
$$
这就是 (1)。从 $p>1$ 得到严格超过 $1/23$ 的指数时，已把对数因子吸收。
