# 用两张光面切口计算完整模生成元的一阶变分

**研究推导，待复核。** 三维最近邻零场自由 XY，$\beta_\chi$，任一方差单位磁聚点及其[完整物理网](../armmotion/boost.md)。用[光面剖面的精确平移](../pulserow/profile.md)和[模对数的两半单调性](../armmotion/moment.md#沿另一光方向搬运二次矩)。不要求全格距收敛、伸缩律或磁投影为一。本页只在平直时间零剖面附近计算，不对单侧的发散熵求导。

## 结论

实时间为 $t$，空间坐标为 $(x,z)$，$q=z-t,\ v=z+t$。令
$$
       M(g)=\mathcal R(\{z<g(x)\}),\qquad M=M(0),\qquad
           K(N)=-\log\Delta_{N,\Omega},\qquad K_0=K(M).
$$
固定有界一致连续实函数 $f$。记[光面切口 (3)、(10)](../pulserow/profile.md#任意背景上的平移)沿 $v$ 方向的剖面生成元为 $P_f^v$。以 $\Theta$ 表[物理时间反演](../cofinal/mirror.md)的反酉，即该文单独的平面复共轭，不乘空间镜像。令
$$
                 P_f^q=\Theta P_f^v\Theta,\qquad
                            L_f=P_f^v+P_f^q .
$$
两份正向能量的方向均按时间向前取正，故 $P_1^v+P_1^q=H$ 是时间生成元，增加 $v$ 用 $e^{isP_1^v}$，增加 $q$ 用 $e^{-isP_1^q}$。同一上标下剖面线性、强对易，$f\ge0$ 时两项非负。特别 $|P_f^j|\le\|f\|_\infty P_1^j$。不需两个不同上标的剖面群彼此对易。

对 $\xi\in\operatorname{Dom}|K_0|^{1/2}\cap\operatorname{Dom}H^{1/2}$，有
$$
     \boxed{\quad
         K(M(hf))[\xi]-K_0[\xi]
                      = 2\pi h\,L_f[\xi]+o_\xi(|h|).
        \quad}                                                      \tag{1}
$$
左边是两份完整模对数的形式差。它由 $2\pi|h|\|f\|_\infty H$ 双侧上盖，因此也在全部 $H$ 形式域上按连续延拓理解。若 $f$ 为 Lipschitz，余项满足
$$
 \begin{aligned}
     |{\rm 余项}|&\le C_f h^2\log(e/|h|)\|(1+H)\xi\|^2 ,\\
     |{\rm 余项}|&\le C_{f,\eta}h^2
                     \|(1+H)^{1+\eta}\xi\|^2,\qquad 0<\eta\le1 .
 \end{aligned}                                                      \tag{2}
$$
相应地要求右侧范数有限。常数只依赖所列正则上界和 $\eta$。极化给交叉矩阵元。若两张实际下域在图 $hf$ 的上下 $o(|h|)$ 范围内夹住另一开片，(1) 对该开片仍成立。

## 共同的形式域

先取 $h>0$ 和 $0\le f\le C$。记
$$
       V(r)=\Delta_M^{-ir/(2\pi)}
             =e^{irK_0/(2\pi)},\qquad
       U_+(s)=e^{isP_g^v},\qquad U_-(s)=e^{-isP_g^q}.
$$
这里 $g\ge0$ 为稍后选择的有界连续剖面。用 $\sigma=+1,-1$ 表这两个下标，并写 $P_g^\sigma=P_g^v,P_g^q$。按[物理楔及剖面公式 (2)–(4)](../pulserow/profile.md#仿射剖面和半侧模群)，若 $J$ 为 $M$ 的模共轭，则
$$
 \begin{aligned}
  V(r)U_\sigma(s)V(-r)&=U_\sigma(e^{-\sigma r}s),&
           JU_\sigma(s)J&=U_\sigma(-s),\\
  N_\sigma(h)&=U_\sigma(h) M U_\sigma(-h)\supset M,&
   \Delta_{N_\sigma(h)}^{-ir/(2\pi)}
           &=U_\sigma(h(1-e^{-\sigma r}))V(r).
 \end{aligned}                                                      \tag{3}
$$
对正号，$N_+(h)$ 是 $\Gamma_-(hg)$ 的物理代数，用 $M=A(0)'$。负号由时间反演得到，$J$ 与 $\Theta$ 交换，因为 $\Theta$ 保持 $M,\Omega$。用[模生成元的绝对一阶矩 (3)](../armmotion/moment.md#两根生成元的共同形式域)所用的平方差积分，(3) 在 (1) 的共同域给
$$
              (K(N_\sigma(h))-K_0)[\xi]=2\pi h P_g^\sigma[\xi].
                                                                    \tag{4}
$$
具体是 $\int\|(e^{irB}-1)\xi\|^2\,dr/r^2=2\pi |B|[\xi]$。两个因子的绝对一阶矩有限则乘积亦有限，取零点一次差商时各差向量为 $o(\sqrt{|r|})$，所以交叉项除以 $r$ 趋零。常数图 $s$ 是两次整光向平移，其群交换，完全同样得
$$
               K(M(s))[\xi]=K_0[\xi]+2\pi s H[\xi].
                                                                    \tag{5}
$$
于是夹在 $M(-Ch),M(Ch)$ 中的一切标准代数在该域均有有限绝对一阶矩，按[两半单调性](../armmotion/moment.md#沿另一光方向搬运二次矩)即得 (1) 所称双侧上盖。平移一段常数距离不改变此共同域，也由 (5) 的绝对矩论证得到。共同域在 $H$ 形式域中稠密，例如先截到有界的平移能量带，再对几何推进作窄光滑平均。推进将两份零向能量反向伸缩，故该平均在 $H$ 形式范数中逼近。

## 取同时包含的两份增量

记 $\omega_f$ 为一致连续模，令
$$
                 g=(f-\omega_f(Ch))_+ .
$$
则
$$
       M\subset N_+(h),N_-(h)\subset M(hf)\subset M(Ch),
                                                                    \tag{6}
$$
中间两个包含分别使用。验证正号。取 $\Gamma_-(hg)$ 的点 $(q,x,v)$，故 $q<0$，且
$$
              v<hg(y)+(x-y)^2/(-q)
                           \quad\text{对任意 }y,\qquad v<hg(x).
$$
其在时间零的闭因果影 $(y,z')$ 满足
$(x-y)^2+(q-z')(v-z')\le0$。若 $v<0$，影子全在 $z'<0$。若 $v\ge0$ 且 $-q\ge v$，假设 $z'\ge hf(y)$，则
$$
     (x-y)^2\le(z'-q)(v-z')\le(-q)(v-z')
                                    \le(-q)(v-hg(y)),
$$
矛盾。最后若 $0<-q<v$，则 $|x-y|\le(v-q)/2<Ch$，$v>0$ 强制 $g(x)>0$，故 $z'\le v<hg(x)\le hf(y)$。因此整个闭影在所需开下域，按[物理水平投影 (1)](../armmotion/boost.md#水平投影与物理网)即得包含。负号由时间反演。使用 $g$ 只损失 $2\pi h\omega_f(Ch)H$，Lipschitz 时是二次量。

## 两个正交投影的共同部分

下面的计算对任意 $0\le g\le C$ 成立。物理空间记为 $\mathcal K$，在 $\mathcal K\oplus\overline{\mathcal K}$ 上以 $G_s(N)$ 表闭线性图
$$
        \{(\xi,s^{-1/2}\overline{S_N\xi}):\xi\in\operatorname{Dom}S_N\},
                    \qquad s>0 ,
$$
的正交投影，$S_N$ 是 Tomita 算子。代数包含给图包含。若 $\zeta=(\xi,0)$，则
$$
       G_s(M)\zeta=
           \left(\frac{s}{s+\Delta_M}\xi,\,
                       \mathcal J\frac{\sqrt{s\Delta_M}}{s+\Delta_M}\xi
           \right),\qquad
                  \mathcal J\xi=\overline{J\xi}.
                                                                    \tag{7}
$$
这是由 $S_M=J\Delta_M^{1/2}$ 直接投影，$\mathcal J$ 为线性酉。记
$$
         D_s=G_s(M(hf))-G_s(M),\qquad
         D_s^\sigma=G_s(N_\sigma(h))-G_s(M).
$$
由 (6)，三者均为正交投影，$D_sD_s^\sigma=D_s^\sigma$。不要求 $D_s^+D_s^-=0$。因此恒有
$$
 \begin{split}
       \|D_s\zeta\|^2={}&\|D_s^+\zeta\|^2+\|D_s^-\zeta\|^2
                     -2\Re\langle D_s^+\zeta,D_s^-\zeta\rangle\\
                    &+\|(D_s-D_s^+-D_s^-)\zeta\|^2 .
 \end{split}                                                        \tag{8}
$$
对任意一份嵌套代数的投影差，用 (7) 在 $ds/s$ 上积分，平方范数给相应完整模生成元的差。这是
$\int_0^\infty [s/(s+x)-s/(s+1)]\,ds/s=-\log x$，两份绝对一阶矩确保可相减。尤其 $D_s^\sigma$ 的积分恰为 (4)。

## 交叉项的两行相消

设 $0<h<1/2$，先在 $\operatorname{Dom}H$ 中计算。记 $\alpha=(\log s)/(2\pi)$。对 $\Delta_M=e^{-2\pi B}$，$V(r)=e^{irB}$，(7) 的两系数为
$$
  R(B+\alpha),\quad C_0(B+\alpha),\qquad
      R(b)=\tfrac12(1+\tanh\pi b),\qquad C_0(b)=\frac1{2\cosh\pi b}.
$$
按 $e^{irb}$ 作 Fourier 反演，其核分别是
$$
       \tfrac12\delta_0+\operatorname{pv}\frac1{4\pi i\sinh(r/2)},
              \qquad \frac1{4\pi\cosh(r/2)} .
$$
例如对 $1/\cosh\pi b$ 沿高度一的矩形平移，唯一内部极点 $i/2$ 给核；对 $R'$ 作同样计算得 $r/(4\pi\sinh(r/2))$，再除以 $ir$ 并按奇偶补回常数。

在 (7) 两侧分别共轭 $U_\sigma(h)\oplus\overline{U_\sigma(h)}$ 再相减。在第二行用
$\overline{U_\sigma(h)}\mathcal J=\mathcal J U_\sigma(-h)$，在两行用 (3) 将 $V(r)$ 放在左边，得到
$$
 \begin{aligned}
       D_s^\sigma\zeta &=\int_{\mathbb R} e^{ir\alpha}
                        \big(V(r)A_\sigma(r),\ \mathcal J V(r) B_\sigma(r)\big)\,dr,\\
        A_\sigma(r)&=\frac{[U_\sigma(h(e^{\sigma r}-1))-1]\xi}
                                        {4\pi i\sinh(r/2)},\\
        B_\sigma(r)&=\frac{[U_\sigma(-h(e^{\sigma r}+1))-1]\xi}
                                        {4\pi\cosh(r/2)} .
 \end{aligned}                                                       \tag{9}
$$
首行的常数核精确消失。可先在标量谱中截掉 $|r|<\epsilon$ 和远尾，主值的截断乘子一致有界，因 $\int_0^L\sin u\,du/u$ 有界。相减后 (9) 已是普通一阶、二阶均可积的向量函数变换。

用 $ds/s=2\pi\,d\alpha$ 和 Parseval，
$$
   \int_0^\infty \langle D_s^+\zeta,D_s^-\zeta\rangle\,\frac{ds}{s}
    = 4\pi^2\int_{\mathbb R}
          \big(\langle A_+(r),A_-(r)\rangle+
                         \langle B_+(r),B_-(r)\rangle\big)\,dr .
                                                                    \tag{10}
$$
在 $|r|\le L=\log(1/h)$，以每个 $U_\sigma(\tau)-1$ 的一次项 $i\sigma\tau P_g^\sigma$ 替换，两个内积之和逐点为零，因
$$
    \frac{(e^r-1)(e^{-r}-1)}{\sinh^2(r/2)}=-4,\qquad
    \frac{(e^r+1)(e^{-r}+1)}{\cosh^2(r/2)}=4 .
$$
只用标量系数相消，两个生成元的向量内积保留原顺序。

具体地，令 $N_j=\|(1+H)^j\xi\|$。$A_\sigma,B_\sigma$ 的范数及各自一次项范数均至多 $C' h e^{\sigma r/2}N_1$。用
$|e^{ia}-1-ia|\le C_\eta |a|^{1+\eta}$，$0<\eta\le1$，余项至多
$$
                C'_\eta h e^{\sigma r/2}
                          [h(1+e^{\sigma r})]^\eta N_{1+\eta}.
$$
这用到了同一光向的强对易，$|P_g^\sigma|^{1+\eta}$ 在范数上由 $C^{1+\eta}(P_1^\sigma)^{1+\eta}$ 控制。故相消后的积分在中段至多
$$
          C'_\eta h^2 N_{1+\eta}^2
                      \int_{-L}^L[h(1+e^{|r|})]^\eta dr
                   \le C''_\eta h^2 N_{1+\eta}^2 .
$$
若只有 $N_1$，不作一次项相消，直接得 $C h^2 L N_1^2$。对 $r>L$，正号用酉差至多二、负号用一次上界，乘积至多 $C h e^{-r} N_1^2$；$r<-L$ 交换两号。由此 (10) 的模有 (2) 两行上界，依赖 $g$ 只通过其上确界。计算也给出可积性，未对所有 $s$ 逐个估计非交换乘积的范数。

## 在上方平面作反向比较

将 (8) 积分，末项非负。由 (4)、(10) 及 $f-g$ 的上界得到
$$
          (K(M(hf))-K_0)[\xi]\ge 2\pi h L_f[\xi]
                   -2\pi h\omega_f(Ch)H[\xi]-\mathfrak r_h(\xi),
                                                                    \tag{11}
$$
$\mathfrak r_h$ 可取 (2) 中任一适用的上界。仍以 (1) 的共同域同相应能量域的交为测试。

换用上半面 $M'$，向下增加 $h(C-f)$。同一证明逐项成立。具体地 $J M J=M'$，模共轭的几何作用是 $(q,x,v)\mapsto(-q,x,-v)$，$J P_f^\sigma J=P_f^\sigma$，所以共轭 (11) 并用 $K(M')=-K_0$ 即给反向半面的下界。对空间片而言，这一步将图下域送到反向图的上域。再整体升高 $Ch$，所用测试向量改为 $\xi_h=T_z(-Ch)\xi$。变形后的开上域代数包含于 $M(hf)'$，真水平面则精确对偶。因此
$$
         (K(M(Ch))-K(M(hf)))[\xi]
                  \ge 2\pi h L_{C-f}[\xi_h]
                    -2\pi h\omega_f(Ch) H[\xi]
                    -\mathfrak r_h(\xi_h).
$$
不需要一般曲线的精确对偶。$\xi_h$ 的各个 $N_j$ 不变，且
$$
            |L_{C-f}[\xi_h]-L_{C-f}[\xi]|
                                     \le C' h\|H\xi\|^2
$$
由平移谱锥和 $\|L_{C-f}\eta\|\le C'\|H\eta\|$，对 $\eta=\xi,\xi_h$ 即得。用 (5) 及 $L_f+L_{C-f}=CH$，得到反向估计。一般有号 $f$ 可先加常数变为非负，再把整个图平移回来，按同一平移估计和 (5) 即可。$h<0$ 换 $f$ 的符号。

上述双侧估计给 (2)，对有界一致连续 $f$ 额外只付 $C h\omega_f(C'h)H[\xi]$。由公共上盖、能量带截断及小推进平均，(1) 传至 $H$ 形式域的全部向量。若形变边界只在 $o(h)$ 以内确定，先用 $h(f\pm\epsilon)$ 夹住，再送 $\epsilon\downarrow0$。最后，$f\ge0$ 时由 (8)、(10) 和刚证的上界还有
$$
        \int_0^\infty\|(D_s-D_s^+-D_s^-)\zeta\|^2\,\frac{ds}{s}
            \le C h\omega_f(Ch)H[\xi]+C_\eta h^2N_{1+\eta}^2 .
                                                                    \tag{12}
$$
它按整张 Tomita 图的两槽计算，不能把第二槽省去再用一次项的相消。
