# 在一个选定长度上反演二次响应

**条件推导，待复核。** 采用[单列有界柱](peak.md)的三维最近邻 $\beta_\chi$ 全格零场自由 XY、W 和 $\liminf_n\mathcal T_n<\infty$。在连续极限用 $R^{-3}a_R^{-1}\sum S_x$ 的体积单位，坐标面上用 $R^{-2}a_R^{-1}\sum S_x$，$a_R^2=X_R/R^3$。记极限二点核为 $A_\infty(x,y)=C|x-y|^{-p}$，颜色取正交和，$p=2\Delta$。在一张坐标面的有限方窗或立方体六面上取实对称系数密度 $f$，先允许有限张阶梯函数。记
$$
       N_\infty(f)^2=\langle f,(A_\infty\otimes A_\infty) f\rangle ,
       \qquad F_\infty(f)=\int f_{ab}(x,y)
                           \big(d\Phi_x^a d\Phi_y^b-E[d\Phi_x^a d\Phi_y^b]\big).
$$
积分为按[面磁迹](../normalization.md#由格点直接取低维磁迹)的中心化二次词，颜色求和。各面取面积元。所有不等式常数均与方窗或立方体大小无关。

## 结论

给定长度 $l>0$ 及常数 $0<b<B$。取 $z\in l\mathbb Z^3$，允许每个 $z$ 使用自己的光滑测试 $h_z$，支在 $x,y\in z+Q_{B l}$ 且 $|x-y|_\infty\ge b l$，在三维位置上两变量合计至多 $16$ 阶导数满足 $|\partial^\alpha h_z|\le l^{-|\alpha|}$。定义
$$
               S_l(f)^2=\sum_z \sup_{h_z}
                    \left| l^{-p}\int f(x,y)\cdot h_z(x,y)\,dx\,dy\right|^2 .
$$
则对任意充分小固定 $\epsilon>0$ 有
$$
          \boxed{\quad S_l(f)
                \le C\big(\epsilon^{-2}\|F_\infty(f)\|_2
                                  +\epsilon^4 N_\infty(f)\big).\quad} \tag{1}
$$
本页一次只需要一个 $l$。在固定 $l,\epsilon$ 后可以按它们选择原格距列。W 使各次选取的连续磁场相同。[对数尺度局部化](limit.md)将用这一点避开对每个原格长度的柱曲率要求。

## 一个原格半径

选[整块条件磁响应 (3)](peak.md#结论)的半径 $r\to\infty$。令 $R$ 是靠近 $r/(\epsilon l)$ 的整数，$L=Rl$，故 $r/L\to\epsilon$。中心 $x,y$ 在原格上，以下假定 $|x-y|_\infty\ge b L/2$。分别使用 $x+Q_r,y+Q_r$ 上的 $W_c,W_d$。定义矩阵
$$
   K_{uv}(x,y)_{ab,cd}=(r^3a_r)^{-2}
           E[(\tau_x w_c^a(u))(\tau_y w_d^b(v))],\quad
   T(x,y)=\sum_{u,v} K_{uv}(x,y).
$$
由 (3) 的二阶界和[任意块最大相关](../../continuity/maximal.md)，$\|T-I\|\le C r/L$，因而可逆。仍有[逐点提取 (3)](moment.md#给每条腿取一个有条件抵消的块)，在 $k=2$ 时只用条件均值零。

这里只控制带频率的和。记 $\xi=(\xi_1,\xi_2)$ 为六维格频率，
$$
         K^\xi(x,y)=\sum_{u,v} e^{-\mathrm i(\xi_1 u+\xi_2 v)}
                                                          K_{uv}(x,y)
$$
其中配对按点积。对任意固定多指标 $\alpha$，有
$$
 \begin{split}
    \|\nabla^\alpha K^\xi\|_\infty &\le C_\alpha L^{-|\alpha|},\\
    \|\nabla^\alpha(K^\xi-T)\|_\infty
                   &\le C_\alpha L^{-|\alpha|}\min(1,r|\xi|).
 \end{split}                                                        \tag{2}
$$
事实上两边各自的带相位和在除以 $r^3a_r$ 后为局部二阶有界读数，和去掉相位的差还有 $\min(1,r|\xi|)$ 因子，直接用该文 (3)。选达到最大间距的坐标轴留比例 $L$ 的转移。两端反射范数由普通二阶范数上界。法向格差的乘子由正转移给出，切向格差用[真谱锥](../../ward/flux/cone.md#联合谱的下界)，故任意混合格差均付 $C_\alpha L^{-|\alpha|}$。也可先截断两端读数，再由二阶收敛传递。逆矩阵 $T^{-1}$ 的格差满足第一式的同型界。

## 在频率绝对和中作四次修正

对支在相应原格小盒的表 $h$，取
$$
      \|h\|_{\mathcal W_m}=\int
               (1+L|\xi|)^m|\widehat h(\xi)|\,d\xi
$$
用六维归一 Haar。将 $h_z$ 取格点值后，$\mathcal W_6$ 范数一致有界，由紧支及十六次分部差分即可。定义
$$
 \begin{aligned}
       V(h)&=\frac{a_L^2}{2(r^3 a_r)^2}
                 \sum_{x,y,c,d}(T^{-1} h)_{cd}(x,y)
                                  (\tau_x W_c)(\tau_y W_d),\\
       (\mathcal L h)(x,y)&=\sum_{u,v}
                              (K_{uv} T^{-1}h)(x-u,y-v),
                       \qquad D=I-\mathcal L .
 \end{aligned}
$$
非整数长度的 $a_L$ 用下取整。$\mathcal L h$ 的支撑只加厚 $r$。对 $0\le m\le5$ 有
$$
      \|Dh\|_{\mathcal W_m}\le C_m\|h\|_{\mathcal W_m},\qquad
      \|Dh\|_{\mathcal W_m}\le C_m (r/L)\|h\|_{\mathcal W_{m+1}} .    \tag{3}
$$
为见此，令 $\omega$ 为输出频率，直接作 Fourier 变换得到
$$
                  \widehat{D h}(\omega)=
          \mathcal F_{x,y}[(T-K^\omega)T^{-1}h](\omega).
$$
可以给矩阵乘固定尺度 $L$ 的光滑截断，在 $h$ 的支撑上为一，保持正间隔。由 (2) 及分部差分，右边作为 $\widehat h(\xi)$ 的积分算子，核的模至多
$$
        C_N L^6(1+L|\omega-\xi|)^{-N}\min(1,r|\omega|).
$$
取足够大 $N$，对 $\omega$ 先积分即得 (3)。此处未把带频率的和换成 $\sum_{u,v}\|K_{uv}\|$。

置 $V_z=\sum_{j=0}^3 V(D^j h)$。按[提取公式](moment.md)，对原格任意中心化二次词 $F(g)$，
$$
      E[F(g)V_z]=a_L^2\sum g\cdot (h-D^4 h),\qquad
           \|D^4 h\|_{\mathcal W_2}\le C(r/L)^4 .                 \tag{4}
$$
$V_z$ 的均值零，且 $\|V_z\|_2\le C(L/r)^2$。确实由 (3) 各次表的一致范数有界，而[逐块正交计数 (5)](moment.md#逐次消去响应误差)只用测试的固定阶矩，给出的指数 $3-p_-$ 小于二。各 $V_z$ 的支撑在 $Rz$ 的 $O(L)$ 邻域，中心相隔较大倍数 $L$ 时内积为零，因为其中每个乘积都含在给定块外后均值零的因子。故 (4) 左端按 $z$ 的二阶和开方至多 $C(L/r)^2\|F(g)\|_2$。

## 余量按独立二腿范数计费

在单面或六面上，对任意支在上述小盒内的表 $q_z$，只要 $\|q_z\|_{\mathcal W_2}\le t$，便有
$$
              \left(\sum_z |a_L^2\sum g\cdot q_z|^2\right)^{1/2}
                                                    \le C t N(g).
                                                                    \tag{5}
$$
先用[分面比较](face.md)。在任意给定的两张整平面上，取 $\sum_z|c_z|^2=1$，将 $q=\sum_z c_z q_z$ 在两张面上取值。$\mathcal W_2$ 控制物理二阶格差，且小盒有界重叠，因而对两枚位置各至多取一次单位格差，有
$$
                       \|\nabla^\alpha q\|_{\ell^2}
                                            \le C t L^{2-|\alpha|}.
$$
在每张面用[单腿谱下界 (7)](slot.md#逐个尺度的算子估计)
$a(\xi)\gtrsim L^2a_L^2/(1+L|\xi|)$，再用 Parseval 即控制 $a_L^2 q$ 的独立二腿对偶范数，证明 (5)。

最后把连续系数表在格点上实现为 $g(x,y)=f(x/R,y/R)/(R^4 a_R^2)$。可在各面使用局部坐标并将法向坐标舍入。重合位置去掉颜色迹或整项，范数误差趋零，由 $G^2$ 在面上可和或直接用 Wick 及平面可积性得到。由[磁迹收敛](../normalization.md#由格点直接取低维磁迹)，$N(g)$ 和 $\|F(g)\|_2$ 分别趋于其连续版本。也可先用有限个光滑乘积逼近阶梯表，误差用[二次上界](contraction.md)及 $p_+<2$ 的行和界控制，该上界无需 H。固定每个 $h_z$，在 (4)、(5) 取格距极限，用 $a_L^2/a_R^2\to l^{-p}$。与 $f$ 支撑相交的小格在固定 $l$ 上只有有限个，可以在各自支撑上任取测试再取上确界，即得 (1)。
