# 控制相对四阶亏损的递减磁振幅

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态，先送热力学极限。以下把[格点 Laplace 能量](../summable/laplacian.md)及[体积四阶绝对和](../summable/window.md)中的齐次反证用在有权平均上。不要求 W、普通磁振幅下界或二荷纪录。振幅趋于零时，各尺度的相对费用由同一个递减量支付。

## 结论

记 $z=s^1+\mathrm i s^2$，$G(x)=\langle z_0\bar z_x\rangle$，$L=-\Delta_{\rm lat}$，$D=L^2 G$。以 $j\ge0$ 为整数下标，写
$$
 \begin{aligned}
    R_j&=2^j,\qquad a_j=R_jG(R_je_1),\\
    e_j^2&=R_j^{-2}+R_j^5 D(\lfloor cR_j\rfloor e_1),\\
    F_j&=\frac1{R_j}\sum_{y\in\mathbb Z^2}
                             [G(R_j,y)-G(2R_j,y)] .
 \end{aligned}
$$
$c>0$ 固定充分小，$\lfloor cR_j\rfloor<8$ 时改取 $e_j=1$。$d_j$ 取[体积窗](../summable/average.md#两对变量的正性)的单色亏损，用 $C R_j^{-5/2}\mathbf1_{Q_{C R_j}}$，$Q_r=[-r,r]^3$，$C$ 固定充分大。所有固定的间隙、盒径和高度可以预先调整，或者在结论中把常数作相应调整。

取 $\rho<1$ 充分接近一，置
$$
    A_j=\sum_{i\ge0}\rho^{|i-j|}a_i,\qquad
    E_j=\sum_{i\ge j}2^{j-i}e_i .
$$
这里 $A_j$ 是平滑后的量，未平滑轴值用小写 $a_j$。存在正的递减列 $M_j\asymp A_j$。写 $\nabla M_j=M_j-M_{j+1}$，则
$$
  \boxed{\quad
      F_j-F_{j+1}+\sum_{i\ge0}\rho^{|i-j|}
                    \left(e_i^2+\frac{d_i}{A_i}\right)
                        \lesssim \nabla M_j .
       \quad}                                                       \tag{1}
$$
有 $E_j^2\lesssim\nabla M_j$，$M_{j+1}\asymp M_j$。可选取 $M_j$ 使某个固定 $c_\rho>0$ 满足
$$
       \boxed{\qquad |a_j-c_\rho M_j|
                          \lesssim\sqrt{M_j\nabla M_j} .\qquad}     \tag{2}
$$
以下常数可依赖已固定的 $\rho$。因而 $M_j\to0$ 当且仅当 $a_j\to0$。在 $\nabla M_j/M_j\to0$ 的任一子列，按 $G(R_j e_1)$ 定标，普通二点核在离开原点的紧区一致趋于牛顿核，体积磁窗的四阶亏损趋零。特别，选到一对 $a<b$ 使 $M_b/M_a\to1$ 后，中间任一处及两端都有这一结论。

## 二点的带权和

取径向光滑非负 $\psi$，支在 $1<|x|<2$，将径向函数用同一符号表示，令 $\int_1^2\psi(u)\,du/u^3=1$。置
$$
     q(x)=\int_0^1 t^2\psi(x/t)\frac{dt}t,\qquad
     Q_i=\sum_{x\in\mathbb Z^3}D(x)R_i^2 q(x/R_i),\qquad
     Z_i=Q_{i+1}-Q_i .
$$
$q(x)=|x|^2$ 于单位球内，支在半径二内。先证存在 $\delta>0$ 及固定 $C_1$，对所有充分接近一的 $\rho<1$ 及 $j\ge0$ 有
$$
       \sum_{i\ge0}\rho^{|i-j|}Z_i
          \ge \delta \sum_{i\ge0}\rho^{|i-j|} e_i^2-C_1\rho^j .      \tag{3}
$$

若不成立，记 $P_i=\rho^{|i-j|}$，可取 $\rho\uparrow1$ 和相应中心 $j$，使 $H=\sum_iP_i e_i^2$ 满足
$$
              \rho^j/H\to0,\qquad
                    \limsup H^{-1}\sum_i P_i Z_i\le0 .
$$
确实先取 $\delta\downarrow0, C_1\to\infty$，在违反 (3) 的参数上用 $|Z_i|\lesssim e_i^2$。后者由 $Z_i$ 中只剩 $R_i\le |x|\le4R_i$ 的非负权及[离开原点的轴向上界](../summable/laplacian.md#离开原点的界)。取 $D_*$ 为单位格多线性插值。考虑
$$
 B_{\rho,j}(x)=H^{-1}
     \sum_i P_i\int_{R_i}^{2R_i} t^5 D_*(t x)\frac{dt}t,
                      \qquad x\ne0 .
$$
按[二点的齐次平均](../summable/laplacian.md#发散时的平均)取极限。具体说，在任一紧环带，$t^5D_*(tx)$ 和它对 $x$ 的 Lipschitz 常数至多为 $C e_{i-l}^2$，$l$ 为固定整数，由该文 (2)、(3) 在最大坐标方向使用即可。略去的有限个首项的总贡献是 $O(\rho^j/H)$。每个固定平移 $l$ 的权比在 $\rho^{|l|},\rho^{-|l|}$ 之间，故有局部一致聚点 $B$，且换尺度给 $B(sx)=s^{-5}B(x)$。轴向单调性在每个二进积分区间上给出 $t^5D_*(te_1)\ge R_i^5D(2R_i e_1)$ 于充分大 $i$。将下标移动固定步数即可覆盖定义 $e_i$ 所用的较近轴点，$\sum_iP_i R_i^{-2}=O(\rho^j)$。于是 $B(e_1)>0$。

同一差分界给出以下两个通过极限的细节。位置取整和在格点及连续积分之间替换的误差均至多是上述 $C e_{i-l}^2$ 再乘 $O(1/R_i)$。归一后这类误差趋零，因为每个固定初段均可略去。故 $B$ 保留坐标与面对角平面的分离反射正性，且
$$
       \int_{\mathbb R^3} B(x)\psi(x)\,dx
                =\lim H^{-1}\sum_i P_i Z_i\le0 .
$$
最后一式用 $Z_i=\sum_xD(x)\int_{R_i}^{2R_i} t^2\psi(x/t)\,dt/t$，可先对子列取极限。

按[齐次核的角频率与消去](../summable/laplacian.md#反射空间中的角频率)，这样的立方对称核若球面均值为零且 $B(e_1)>0$ 就矛盾。若球面均值为负，先加 $c' |x|^{-5}$ 使均值为零，$c'>0$。这一项保留分离反射正性。确实 $|x|^{-5}$ 为 $e^{-m|x|}/|x|$ 对 $m^3dm$ 积分的固定正倍数，而后者在任一面法向正时间 $t$ 的切向 Fourier 变换为 $2\pi e^{-t\sqrt{m^2+|p|^2}}/\sqrt{m^2+|p|^2}$，由三维 $(-\Delta+m^2)$ 的基本解可直接算出。所得核轴值仍正，亦矛盾。故有 (3)。

## 四阶的带权和

对所有充分接近一的 $\rho<1$ 及 $j\ge0$，有
$$
           \boxed{\qquad
     \sum_{i\ge0} P_i\frac{d_i}{A_i}
                         \lesssim\sum_{i\ge0}P_i e_i^2 .
                    \qquad}                                        \tag{4}
$$
给出对[四阶绝对和证明](../summable/window.md#证明)的权和振幅调整。先记下两个统一界。$A_{i+l}/A_i\in[\rho^{|l|},\rho^{-|l|}]$。又对 $R_i\le t<2R_i$，普通窗 $[f]_t(x)=t^{-5/2} f(x/t)$ 在固定盒、固定高度下有
$$
                          G([|f|]_t,[|f|]_t)\lesssim A_i .          \tag{5}
$$
事实上按最大坐标取反射面，$|G(x)|$ 至多对应最大坐标的轴值。故 $Q_{Ct}$ 上 $G$ 的和至多 $C'(1+\sum_{l\le i+C'} 2^{2l} a_l)$，用 $a_l\le A_l$ 及权比即得。这里 $a_0>0$，可吸收原点。固定 $\rho$ 的允许下限大于 $2^{-1/4}$ 即可。

反设 (4) 失败，则可取 $\rho\uparrow1$ 和中心 $j$ 使左侧远大于右侧。取固定光滑非负 $\phi$，在足够大盒内盖住所用体积窗，令 $d_t(\phi)$ 为 $[\phi]_t$ 的亏损。用[尺度平均](../summable/average.md#齐次极限)的 $S_t$ 记号，在每个 $R_i\le t<2R_i$ 赋权 $w(t)=P_i/A_i$，取
$$
     J=\int_1^\infty w(t)d_t(\phi)\frac{dt}t,\qquad
     \mathcal S=\frac1J\int_1^\infty w(t) S_t\frac{dt}t .
$$
用非负窗的单调性，$J\gtrsim\sum P_i d_i/A_i$，故 $H/J\to0$。$\phi$ 的代入中 $J$ 有限，因为各固定 $\rho$ 下 $A_i$ 一致有界，用 (5) 即可。任一固定初段的权积分除 $J$ 后趋零，因 $A_i$ 在该段有正下界而 $H\ge\rho^j$。每个固定倍率 $s$ 的 $w(st)/w(t)\to1$ 一致成立。因此[四窗上界和齐次分布](../summable/average.md#齐次极限)的证明逐步适用。特别对于每个固定盒径 $K\ge1$，在极限中该文 (4) 的上界仍是 $K^{10}$ 乘固定常数，故聚点温和、平移不变、次数为 $-2$，在 $\phi$ 上的值为一，并保留带号的正性。

为核对[双 Laplace 支撑](../summable/double.md#结论)，在每个 $t$ 把所有格点自旋除以 $\sqrt{A_i}$，四阶平均相应的权为 $P_i A_i\,dt/t$。二点由 (5) 有统一上界。固定任意间隙，带星腿的跨面反射范数平方至多 $C e_{i-l}^2/A_i$，这里 $l$ 按间隙固定，仍略去有限初段。按[一侧三枚的估计 (3)](../summable/double.md#一侧一枚另一侧三枚)，该侧中心化的反射平方至多
$$
                  C(e_{i-l}^2/A_i+d_t^*/A_i^2) ,
$$
$d_t^*$ 为包含所需放大盒的体积亏损。这里六阶项在上述单位下至多 $C(d_t^*/A_i^2)^{3/2}$，由 (5) 可吸收。两项以 $P_i A_i\,dt/t$ 积分后分别是 $O(H)$ 和 $O(J)$，后者用固定倍率的四窗上界。故分离一枚星与另三枚时平均费用至多 $C\sqrt{H(H+J)}/J=o(1)$。

余下的调和传播是纯分布结论。对[两个分离的小对](../summable/double.md#两个小对)，先固定小参数 $\epsilon>0$，改用局部半径 $r=\epsilon t$。原来的 $\epsilon^{-6}$ 乘子保留，六面传播给 $\epsilon$，局部费用为 $C(e_{i'-l}^2/A_{i'}+d_r^*/A_{i'}^2)$，$R_{i'}\le r<2R_{i'}$。四枚标签还要乘 $(A_{i'}/A_i)^2$。乘回权后等于局部费用乘 $P_{i'} A_{i'}$ 再乘 $w(t)/w(r)$，末一比值在固定 $\epsilon$ 后一致趋于一。故极限中仍得到该文的 $C\epsilon^{-5}$，常数与 $\epsilon$ 无关。由此双 Laplace 的支撑只在相应两点重合处。[齐次分布命题](../summable/star.md#分布命题)迫使极限为零，矛盾，证明 (4)。

## 将径向量换成轴值和横向通量

下文固定一份满足 (3)、(4) 的 $\rho$。取足够大的固定整数 $l$，写 $a_i'=a_{\max(0,i-l)}$。定义
$$
                    T_i=\sum_{h\ge0}2^{-|h-i|}\sqrt{a_h' e_h^2} .
$$
有
$$
    |Q_i+24\pi a_i|+|F_i-2\pi a_i|\lesssim T_i,
      \qquad |Q_i|\lesssim a_i' .                                  \tag{6}
$$

先写 $R=R_i$，置 $\chi=\Delta q/12$，$\chi=1/2$ 于单位球内，$v=L[\chi(\cdot/R)]$。将 $D$ 上的两次格点 Laplace 分部，因内部 $q$ 是二次式，只有尺度 $R$ 的固定环带有贡献。格点 Taylor 展开给
$$
           Q_i=-12\, G(0,v)+O(a_i'R^{-2}),\qquad |Q_i|\lesssim a_i'.
$$
事实上 $L[R^2q(\cdot/R)]+12\chi(\cdot/R)$ 及其再作一次 $L$ 后的高度分别是 $O(R^{-2})$ 与 $O(R^{-4})$，均只在上述环带。$|G(x)|\lesssim a_i'/R$ 于此处。由[球壳通量比较](../reconnect/flux.md#证明)用于单点 $z_0$ 有
$$
                    |G(0,v)-F_i|\lesssim \sqrt{a_i'} E_i .
$$
也可直接按该证明对差势 $\chi(\cdot/R)-P_R$ 分部。在 $|x|\asymp R_h$，由[跨间隙反射](../summable/laplacian.md#离开原点的界)，
$$
              |L G(x)|\lesssim R_h^{-3}\sqrt{a_h'e_h^2} .           \tag{7}
$$
把中面放在最大坐标方向，点腿的范数为 $O(\sqrt{a_h'/R_h})$，带 $L$ 一侧的范数为 $O(e_h/R_h^{5/2})$。有限初段放大固定常数即可。差势内部为零，在 $h\ge i$ 的壳上一次范数 $O(R R_h^2)$，故直接得 $|G(0,v)-F_i|\lesssim T_i$。外截断分部的边缘项如[固定条带势](../reconnect/prefix.md#球壳和横向零动量的精确比较)趋零。

最后比较轴值。取格点核 $K=L^{-1}\delta_0$，令
$$
         u_R(x)=R K(x-R e_1)-2R K(R e_1)\chi(x/R) .
$$
$u_R(0)=0$。在半径 $r=R_h$ 壳上，其一次范数至多 $C r^3\min(r/R,R/r)$。远处直接用 $K(x)\lesssim(1+|x|)^{-1}$。近处因格步差为 $O(R^{-2})$ 且 $\chi$ 恒定得到 $O(r/R)$ 的高度。两个尺度可比时直接对 $K$ 求和。所用核界见[格点 Green 核](../plateau/border.md#外点写成体积窗和小反射向量)。所以由 (7) 得
$$
    |a_i-2R K(R e_1)G(0,v)|
               =\left|\sum_x u_R(x)L G(x)\right|\lesssim T_i .
$$
分部时在大球内取截断极限，$K,G$ 都为 $O(1/|x|)$，格步差为 $O(1/|x|^2)$，故边缘项消失。又 $R K(R e_1)=1/(4\pi)+O(R^{-1})$。为核对常数，取光滑截断 $\zeta$ 在 Fourier 原点附近为一，支于环面内部。格点乘子减去 $\zeta(p)/|p|^2$ 后，在原点附近本身及头两次导数分别为 $O(1),O(|p|^{-1}),O(|p|^{-2})$，两次分部给 $O(R^{-2})$。连续基本解的乘子中余下的 $(1-\zeta)/|p|^2$ 二阶导数可积，亦是同样的误差。由于 $|G(0,v)|\lesssim a_i'$ 且 $e_i\ge R^{-1}$，上述离散化误差均被 $T_i$ 吸收。这证明 (6)。

## 递减列

对序列写 $\bar Q_j=\sum_i P_i Q_i$，$H_j=\sum_i P_i e_i^2$。置
$$
               M_j^0=-\bar Q_j+C_2\rho^j,\qquad
                        M_j=M_j^0+F_j .
$$
由 (3)、$|Z_i|\lesssim e_i^2$ 及
$$
       \bar Q_{j+1}-\bar Q_j=\sum_i P_i Z_i+\rho^{j+1}Q_0,
$$
取 $C_2$ 充分大，得到 $\nabla M_j^0\asymp H_j$。$\rho^j$ 已由 $H_j$ 控制。由[格点 Laplace 能量的绝对和](../summable/laplacian.md#结论)，$e_i\to0$，且 $a_i$ 有统一上界，故 $T_i\to0$。由 (6) 知 $\liminf_j M_j^0\ge0$，于是 $M_j^0\gtrsim H_j$。$F_j$ 非负不增，见[通量正矩阵 (7)](../reconnect/prefix.md#利用通量的正矩阵)，由此及 (4) 得 (1)。

为比较振幅，(6) 给 $M_j^0\lesssim A_j$。再用
$$
       \sum_iP_i T_i
          \lesssim\sum_h P_h\sqrt{a_h' e_h^2}
          \lesssim \sqrt{A_j H_j} .
$$
第一步是 $2^{-1}<\rho$ 的几何卷积。故
$$
            24\pi A_j\le M_j^0+C\sqrt{A_j H_j} ,
$$
吸收后得 $A_j\lesssim M_j^0$。由 (6) 有 $F_j\lesssim A_j$，所以 $M_j\asymp A_j$。特别 $\nabla M^0_{j-1}\asymp\nabla M_j^0$，且对 $j\ge1$，
$$
      (1+\rho^2)M_j^0-\rho(M_{j-1}^0+M_{j+1}^0)
                                  =-(1-\rho^2)Q_j .
$$
于是 $M_j^0=-(1+\rho)Q_j/(1-\rho)+O(H_j)$。代入 (6) 得 (2)，其中
$$
                   c_\rho^{-1}=24\pi\frac{1+\rho}{1-\rho}+2\pi .
$$

## 单步下降趋零时的极限

取 $\nabla M_j/M_j\to0$。对每个固定 $h$，$e_{j+h}^2/M_j\to0$、$d_{j+h}/M_j^2\to0$，由 (1) 即知。$M_{j+h}/M_j$ 在两侧都有只依赖 $h$ 的正界。对 $x$ 在离开零点的任意紧环带，将 (6) 的 $u_R$ 改成
$$
             R K(\cdot-y)-2R K(y)\chi_0(\cdot/R),
                        \qquad y=\lfloor R x\rfloor,quad R=R_j .
$$
$\chi_0$ 可取原来的 $\chi$。同样有 $C_x T_j$ 的误差，常数在紧环带一致。故
$$
       \frac{R\,G(\lfloor R x\rfloor)}{M_j}
          =\frac{c_\rho}{|x|}+O\left(\sqrt{\nabla M_j/M_j}\right)
$$
在这些紧区一致，取整误差由 (1) 中的 $e_j^2\ge R^{-2}$ 及 $M_j\lesssim1$ 吸收。在 $Q_{2^{-k}R}$ 中 $G$ 的总量至多 $C R^2 A_j(4\rho)^{-k}$，由 (5) 的分壳证明。这给出原点附近的一致可积性。故体积磁窗的二点也按同一牛顿核收敛，方差单位的四阶结论由 (1) 及[带号四窗估计](../summable/average.md#两对变量的正性)得到。

若 $M_b/M_a\to1$，对 $a\le j<b$ 有 $\nabla M_j/M_j\to0$ 一致。对 $j=b$，仍有 $H_b\asymp H_{b-1}=o(M_b)$，而 (2) 和上述核估计的误差都可用 $H_b/M_b$ 开根，由 (6) 及递减列的证明即知。$d_b/A_b\lesssim H_b$ 由 (4) 得到。所以右端也给相同的极限。实际上 $F_b-F_{b+1}=o(M_b)$ 由 (6) 及 $M_{b+1}^0=M_b^0+o(M_b)$ 得到。
