# 从相对迹的磁配对到质量曲率

**研究推导，待复核。** 采用[相对迹方向 P40](../pulse/direction.md)的三维自由 XY 磁聚点 $\Phi_n\to P$，在单位距归一磁二点。$P$ 是共形不动场。取 $c_n>0$ 和充分小的 $\nu>0$，假设
$$
       \sqrt{A(S_t\Phi_n)}\le C c_n e^{\nu |t|},\qquad
                    Z_n=\theta_{\Phi_n}/c_n .
$$
$A$ 是欧氏迹 $\theta$ 的单位距二点。取 P40 所给的子列，使 $Z_n$ 对全部磁点词的分离极限由维三单态标量 $z$ 给出，允许 $z=0$。以 $\lambda_z$ 记[共形三点系数](../isolation/insertion.md#单磁腿附近)，故磁维数的响应为 $-4\pi\lambda_z$。用[质量预解式](resolvent.md)的 $S_j,q,e$ 及
$$
                t_\Phi(s)=S_3(s)-s S_4(s)-q(s)=e(s)S_3(s)/3.
$$
$t_\Phi$ 的自变量 $s$ 为质量平方的尺度。

## 结论

在 $(0,\infty)$ 的分布意义下，
$$
 \boxed{\qquad
       \frac{t_{\Phi_n}(s)}{c_n}
                  \ \longrightarrow\ -2\pi\lambda_z S_{3,P}(s),
      \qquad
       \frac{e_{\Phi_n}(s)}{c_n}
                  \ \longrightarrow\ -6\pi\lambda_z .
        \qquad}                                                     \tag{1}
$$
每个固定紧支光滑测试的读数有一致界，由其有限阶半范数控制。没有要求 $z$ 占满归一迹的极限真空范数。这里首先只讨论线性项，[结合正平方的后果](drift.md)另述。

## 从两份热磁点到一维核

记 $u_a=e^{-aH}\gamma$ 为重数空间热磁向量，$H=\mathsf M^2/4$，$R=\widehat R$。用[热向量的记号](scale.md#热向量的均匀图界)，设
$$
 \begin{aligned}
     C_\Phi(a,b)&=H(u_b,u_a)-\mathcal R(u_b,u_a)
        =- Z_\Phi'(a+b)+\tfrac12(\partial_a-\partial_b)^2 J_\Phi(a,b),\\
     B_\Phi(\ell)&=\int_0^1 r(1-r) C_\Phi(\ell r,\ell(1-r))\,dr .
 \end{aligned}
$$
此处 $Z_\Phi(\ell)=\int e^{-\ell E}d\nu_\Phi(E)$ 是单磁质量核，与 $Z_n$ 的含义不同。按[热向量图界 (3)](scale.md#热向量的均匀图界)，$r$ 近零时二阶导数的最坏次幂为 $r^{-7/4}$，近一同理。故该积分绝对收敛，且
$$
      |B_\Phi(\ell)|\lesssim\ell^{-1}(1+\ell^{-1/2}),\qquad
      t_\Phi(s)=\int_0^\infty e^{-s\ell}\ell^3 B_\Phi(\ell)\,d\ell .
                                                                    \tag{2}
$$
后一式由 $r$ 积分分部两次得到。确实 $(\partial_a-\partial_b)^2=\ell^{-2}\partial_r^2$，$J_\Phi$ 在两端趋零，$r(1-r)$ 乘一阶导数也趋零，故其贡献是 $-\ell\int_0^1J_\Phi(\ell r,\ell(1-r))\,dr$ 再作 Laplace 积分，恰为 $-q$。第一项给 $S_3-sS_4$。

物理空间取
$$
 \begin{gathered}
    \psi_A=e^{-aP_u-V_Ap+i k y_A}\phi(0)\Omega,\qquad
    \psi_B=e^{-bP_u-V_Bp+i k y_B}\phi(0)\Omega,\quad
                         a,b,V_A,V_B>0,\\
    X=a+b,\quad V=X(V_A+V_B)+(y_A-y_B)^2,\qquad
          \mathcal T_\Phi
                   =(P_u-\mathcal R_{\rm phys})(\psi_B,\psi_A).
 \end{gathered}
$$
$\mathcal R_{\rm phys}$ 用 $P_u,P_{y^2}$ 计算。按[物理曲率分解](scale.md#零迹和实际半径)，空间平移只在高斯积分中增加 $e^{-p(y_A-y_B)^2/X}$，轨道项仍消去。因此
$$
 \begin{split}
   \mathcal T_\Phi(a,b,V)
         &=\frac{2\sqrt\pi}{\sqrt X}
                 \int_0^\infty e^{-Vp/X} C_\Phi(a/p,b/p)
                                                    \frac{dp}{p^{3/2}},\\
   \mathcal J_\Phi(V)
       &:=X\int_0^1 r(1-r)
                  \mathcal T_\Phi(Xr,X(1-r),V)\,dr\\
       &=2\sqrt\pi\int_0^\infty e^{-V/\ell}
                                \ell^{-1/2}B_\Phi(\ell)\,d\ell .
 \end{split}                                                       \tag{3}
$$
第二行与 $X$ 无关，用 $\ell=X/p$ 即得。积分换序的绝对上盖同 (2)。比例平均的端点不能为方便直接删掉。

## 相反楔的相对迹积分

给实点 $x_A=(a,-V_A,y_A),\ x_B=(-b,V_B,y_B)$。作为内紧集上的分布，
$$
      \mathcal T_\Phi(a,b,V)
        =-\frac i4\int_{\mathbb R^2}
            \langle\phi(x_B)[\Theta_{\rm c}(0,v,y),\phi(x_A)]\rangle
                                                       \,dv\,dy ,
                                                                    \tag{4}
$$
其中实时间标量 $\Theta_{\rm c}$ 是 $-\theta$ 的延拓。先对实点作光滑内紧测试。[迹式 (3)](cluster.md#结论)可用于这两枚磁窗，先用有界磁酉差分再撤平均即可。具体地，左端的平移微分与 $P_{y^2}$ 图用[楔内高矩](moment.md)及差分在磁词真空和伴随端的图收敛，右端的因果带只见两磁窗乘积的固定阶平移和旋转图范数，见[二进带估计](trace.md#因果支撑及大负时间)。联合 Gevrey 级数或高阶差分均保留这些范数，再按测试连续性给全部光滑窗。将矩阵元左槽向下、右槽向上作虚推进 $\pi/2$，按[零迹时的同一换元](scale.md#零迹和实际半径)，左侧变成两热磁点，原右侧乘 $-i$。这是因为 $P_u-\mathcal R_{\rm phys}$ 在 $V_t$ 共轭下乘 $e^t$。即得 (4)。

现把右侧的 $\Theta_{\rm c}$ 除以 $c_n$。由[相对板界 (3)](../pulse/response.md#从一张镜面到自由预测)，该场的双热隙界至多
$$
                 C d_{\Phi_n} c_n^{-1}
                     s^{-3}\max(s^\nu,s^{-\nu}) ,
                      \qquad d_{\Phi_n}\le C c_n.
$$
这里 $d_{\Phi_n}$ 是 P39 的整个轨道包络。以下只需 $\nu$ 比一个固定的正数小。按[实时间能量带](../pairsector/wightman.md#时间约定和能量块)的证明，固定阶可用统一的多项式增长阶。因此固定紧支实时间磁窗及迹窗的配对按分离欧氏核的极限收敛。具体先留正虚时间隙，由谱锥和板界的局部正规族及欧氏实点唯一性得有序管收敛，再逐能量带以时间导数撤去虚隙。在固定紧部允许只对两枚磁腿涂抹而保留中间迹的点值，因为磁窗独立平滑使中间两端有任意阶能量图界，固定阶中间点导数也可如此控制。故可在光面 $u=0$ 上取值。大端及比例端点的统一性见下一节。

## 比例端点只损失一阶半轴窗

固定 $X$ 在正紧段，$V$ 在 $[1/2,2]$，先按 $V$ 作光滑测试。因 (3) 只依赖 $V$，可以在 $X$、$V_A/(V_A+V_B)$、$(y_A-y_B)/\sqrt V$ 和 $(y_A+y_B)/2$ 上各另取积分一的光滑权，分别紧支于 $(1,2),(1/3,2/3),(-1/2,1/2),(-1,1)$。换回两点的原坐标得到紧支联合测试，两个 $V_i$ 有一致正下界。除 $r$ 的端点外，各项光滑。分割 $r$ 区间，使每份至少一枚点的 $u$ 坐标离零有隙。近 $r=0$ 时第一枚磁窗在 $u$ 方向是
$$
                     u_+=\max(u,0)
$$
乘共同光滑紧支函数，因 $r(1-r)$ 只给一阶消失。近 $r=1$ 在反楔同理。先用 $u_+\chi(u/\epsilon)$，其中 $\chi$ 在 $u\le1$ 为零，$u\ge2$ 为一，再令 $\epsilon\downarrow0$。可对联合测试的光滑部分在固定盒内作 Fourier 展开并乘稍大的固定外窗，化到乘积测试。只要各项上盖仅用固定有限阶导数，级数代价可由提高联合测试的光滑阶数支付。

记两窗乘积的真空向量为 $\zeta$。取 $d_+<1/4$ 使[质量上幂 (1)](resolvent.md#质量标签支在零半径)成立，$\Delta_+=1/2+d_+$。若需可略增 $d_+$，使磁点的统一能量上幂至多 $\Delta_+$。这里用[点的磁化上盖](../pulse/overlap.md#一枚近磁点)所引的单窗板界及[长区间指数](../comparison/fixed.md#盒和的上下长区间指数)。令 $E_0=P_u+p$，$J_{\rm rot}$ 为普通空间转动生成元。对每个
$0<\epsilon_0<1/4-d_+$ 有
$$
     \|(1+E_0)^{3/2+\epsilon_0}\zeta\|
       +\|(1+E_0)^{1/2+\epsilon_0}J_{\rm rot}\zeta\|\le C .           \tag{5}
$$
常数与半轴的平滑参数无关。

确实两窗严格类空，可以把不光滑的一枚放到最右端。其 $u$ 向 Fourier 上盖为 $C(1+P_u)^{-2}$，一次位置微分后为 $C(1+P_u)^{-1}$，其余两方向保留任意负幂。这由半轴窗的二阶导数的统一一阶范数得到。一次向量的 $P_u\sim M\ge1$ 及任意固定 $p$ 权的平方质量，在略去该衰减的平方后至多 $C M^{d_+}$。直接按
$dp\,dk\,d\nu(E)/p,\ P_u=(k^2/4+E)/p$
积分即可。$p\le1/M$ 用 $|k|\le C\sqrt{Mp}$，其余 $k$ 用测试的衰减，$1/M\le p\le1$ 的积分用 $d_+>0$。因此这枚向量有任意严格低于 $2-d_+/2$ 的 $P_u$ 阶数及所有 $p$ 权，转动微分后少一阶。另一枚固定光滑磁窗付任意严格高于 $\Delta_+/2$ 的 $P_u$ 幂及固定的 $p$ 权，见[磁窗带界 (3)–(4)](scalar.md#一枚无界磁窗的代价)的单磁版本。可加任意固定 $p$ 权，导数落在窗上。于是剩下的最高阶为
$2-d_+/2-\Delta_+/2=7/4-d_+>3/2$，得 (5)。同一证明还给撤去半轴平滑时在稍小阶数的强收敛。

在 (4) 的因果支撑上只有 $v\le-c<0$ 和 $|y|\le C(1+|v|)^{1/2}$。这一上盖与 $a$ 趋零相容，因为 $u$ 向只用了紧支的上界，且 $V_A$ 离零有隙。迹与左楔窗类空，故右端由两份真空迹向量与 $\zeta$ 配对。取 $-v\sim L$，按[真空谱盒 (5)](cluster.md#小光向动量的横向平均)的第一项，用标量代替 $\nu_{ij}=1$。相对板界只多
$\max((MN)^{\nu/2},(MN)^{-\nu/2})$。具体地，在 $P_u\sim M,\ p\sim N$ 的盒上，真空向量上盖为
$$
     C_j L^{3/2}(MN)^{3/2}
                     \max((MN)^{\nu/2},(MN)^{-\nu/2})(1+LN)^{-j}.
$$
减去 $\zeta$ 的高阶能量权后，若 $N<M/8$，其空间方向限在长 $C\sqrt{N/M}$ 的圆弧。对 $\zeta$ 使用分数阶的角 Sobolev 界。由 (5) 及 $E_0$ 与 $J_{\rm rot}$ 交换，
$\|(1+E_0)^{3/2+\epsilon_0-\beta}(1+|J_{\rm rot}|)^\beta\zeta\|\le C$
对 $0<\beta<\epsilon_0/2$ 成立。在长度 $\delta$ 的方向弧上范数至多多付 $C\delta^\beta$，由角方向的投影随转动搬动及一维 $H^\beta\subset L^{2/(1-2\beta)}$ 得到。取 $\delta\asymp\sqrt{N/M}$，其余盒也可按常数倍用相同因子。故对 $0<\nu<\beta$，每带总上盖至多
$$
 \begin{split}
     C L^{-(\beta-\nu)/2}
       \sum_{M,N}&
        M^{3/2-\beta/2}\max(M^{\nu/2},M^{-\nu/2})
                       (1+M)^{-3/2-\epsilon_0+\beta}\\
       &\quad\cdot (LN)^{3/2+\beta/2}
              \max((LN)^{\nu/2},(LN)^{-\nu/2})(1+LN)^{-j}
             \ \lesssim\ L^{-(\beta-\nu)/2} .
 \end{split}                                                        \tag{6}
$$
固定紧部同样有界。首先对所有平滑端点取极限，按 (5) 的强收敛及 (6) 再去掉平滑，得到 (4) 除以 $c_n$ 后在比例积分中的收敛。反过来固定 $n$ 时，(2)–(3) 已给热向量一侧比例积分绝对收敛，故与本节的逼近同值。

## 三点的数值

在相反楔的实点记
$$
 d_A=V_A+(y-y_A)^2/a,\qquad
 d_B=V_B+(y-y_B)^2/b.
$$
由 P40，(4) 的极限只用一枚维三标量与两枚磁点的三点。对 $v<-d_A$，对应的实时间距离平方为 $a(v+d_A)$ 及 $b(d_B-v)$。前者在原次序走下岸，反序走上岸。$(-x-i0)^{-3/2}-(-x+i0)^{-3/2}=-2i x_+^{-3/2}$，负三半次幂取分布延拓。考虑 $\Theta_{\rm c}=-\theta$ 的号，得
$$
      \frac{\lambda_z}2\,
         V^{3/2-\Delta}(ab)^{-3/2}
               \int dy\int_0^\infty
                        t^{-3/2}(d_A+d_B+t)^{-3/2}\,dt .
$$
内积分按有限部分为 $-4(d_A+d_B)^{-2}$，一次分部即可。对 $y$ 配方积分，得
$$
        \mathcal T_{\Phi_n}/c_n
                 \longrightarrow -\pi\lambda_z\,\frac X{ab}V^{-\Delta},
         \qquad
        \mathcal J_{\Phi_n}/c_n
                 \longrightarrow -\pi\lambda_z V^{-\Delta}.
                                                                    \tag{7}
$$
最后一式按 $V$ 紧支光滑测试，$X$ 的归一积分已取掉。前一式先按互离内紧测试，比例积分由上节保证。上述数值还可在虚推进后的两热腿间直接以 $v$ 的 Fourier 积分核对。

## 连接两种 Laplace 核

对任意 $\varphi\in C_c^\infty(0,\infty)$，令
$$
      k_\varphi(V)=\int_0^\infty
           \varphi(s)(V/s)^{5/4} J_{5/2}(2\sqrt{sV})\,ds .
$$
这里 $J_{5/2}$ 是 Bessel 函数。由级数积分，
$$
       \int_0^\infty e^{-V/\ell} k_\varphi(V)\,dV
                 =\ell^{7/2}\int_0^\infty e^{-s\ell}\varphi(s)\,ds .
$$
$V\downarrow0$ 时 $k_\varphi=O(V^{5/2})$，在无穷远任意幂快降，一切固定阶 $V\partial_V$ 导数也如此。后一项由半整数 Bessel 的正弦余弦式及对 $\sqrt s$ 分部得到。因此 (2)–(3) 给出
$$
             \int \varphi(s)t_\Phi(s)\,ds
                 =\frac1{2\sqrt\pi}
                          \int k_\varphi(V)\mathcal J_\Phi(V)\,dV . \tag{8}
$$
绝对换序可用 (2) 的两端粗界与 $k_\varphi$ 的衰减，先按 $V$ 积分。

在 $V=L_0^2 v_0$，$1/2<v_0<2$，由跨场缩放及推进，
$$
      \mathcal J_{\Phi_n}(L_0^2 v_0)
             =\langle\Phi_n^1(0)\Phi_n^1(L_0 e_1)\rangle\,
                            \mathcal J_{S_{\log L_0}\Phi_n}(v_0).
$$
事实上把 $u$ 保持不变，$v,y$ 分别乘 $L_0^2,L_0$，在 (4) 中光面体积倍率 $L_0^3$ 恰消去迹的维数，余下的是两枚磁腿。故除以 $c_n$ 后，在 $v_0$ 的固定光滑测试上只付 $C\max(L_0^{\nu},L_0^{-\nu})$ 乘二点。这是因为该尺度的 P39 包络至多 $C c_n\max(L_0^\nu,L_0^{-\nu})$，前述各步上盖皆线性于该包络。二点在零端至多 $C L_0^{-2\Delta_+}$，故 (8) 的二进尾对 $n$ 一致可和。由 (7) 可以交换极限。单位距归一的共形基场有
$$
     Z_P(\ell)=(2\sqrt\pi\,\Gamma(\Delta))^{-1}
                                       \ell^{1/2-\Delta}.
$$
这由[物理二点 (5)](scale.md#从物理热矩恢复两个函数)直接得到。把 $B(\ell)=-\pi\lambda_z Z_P(\ell)/\ell$ 代入 (3)，恰为 (7) 末式，再代 (2) 得 $-2\pi\lambda_z S_{3,P}$。由 (8) 即证 (1) 的第一项，第二项用 $S_{3,\Phi_n}$ 的[局部光滑收敛](scale.md#结论)及正性。
