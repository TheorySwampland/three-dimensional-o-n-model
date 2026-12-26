# 用远处两排普通磁窗控制容量中的对数权

**条件推导，待复核。** 采用[两份磁场对接](couple.md)的假设与宏观单位，$U$ 是有界开集。这里不需要 $F$ 与 $U$ 分离。令
$$
         a=e^{v+u},\qquad b=e^{v-u},
$$
$u,v$ 是任意实有限阶梯函数。设 $L\ge2$ 且
$$
              \log\big(R_F(a,b)R_0(a^{-1},b^{-1})\big)
                         \le C_0 L^3 .                              \tag{1}
$$
求下确界时由[小正场上盖](couple.md#宏观单位)只需考虑这种情形。设 $K\Subset U$ 是连通紧集，取 $\rho>0$ 小于 $\operatorname{dist}(K,U^c)/20$。有光滑偶概率密度 $\psi_L$，支于半径 $\rho$，与 $u,v,F$ 无关，使
$$
 \boxed{\begin{aligned}
          &\|v\|_{L^1(U)}\le C\log L,\\
          &\|\psi_L*|v|\|_\infty\le C_\rho\log L,\\
          &\sup_{x\in K+B_\rho}
                    |\nabla(\psi_L*u)(x)|\le C_\rho L .
 \end{aligned}}                                                     \tag{2}
$$
在 $U$ 外作零延拓。常数可依赖固定 $U,K,C_0$。以下只需充分大 $L$。于是对支撑在 $K$ 的有号测度族 $\eta_L$，若总质量为零、全变差一致有界且弱收敛到零，就有
$$
      \sup_{(1)} L^{-1}\left|\int(\psi_L*u)\,d\eta_L\right|
                    \longrightarrow 0 .                            \tag{3}
$$
若只知道 $\|\eta_L\|_{\mathrm{BL}^*}\le\epsilon$，以有界 Lipschitz 球的对偶范数计，左边至多 $C_\rho\epsilon$。确实在 $K$ 上减去一个常数，$L^{-1}\psi_L*u$ 的上确界和 Lipschitz 常数有界。用有限个半径 $\rho/4$ 的球覆盖连通紧集，上下界沿重叠链传递，距离小于 $\rho$ 时直接在直线上积分。

## 同向权的代价

两份级数各自至少一。翻转所有方向并交换正负腿，故第一份是把 $v$ 保留，对流偏置和 $u$ 同时取正反号的平均。由 $\cosh\ge1$ 有
$$
            R_F(a,b)\ge R_0(e^v,e^v).
$$
同理第二份至少为 $R_0(e^{-v},e^{-v})$。对 $f=e^{\pm v}$，用磁场本身的概率律和 Jensen，
$$
   R_0(f,f)=\sum_{k\ge0}\frac{\mathbb E|Z(f)|^{2k}}{(k!)^2}
       \ge\sum_{k\ge0}\frac{(c_U\int f)^{2k}}{(k!)^2}
       \ge c\exp(c_U\int f).
$$
这里 $\mathbb E|Z(f)|^2\ge c_U^2(\int f)^2$ 只用 $U$ 有界。末步可取圆周平均。由 (1) 得 $\int e^{|v|}\le C L^3$，再取对数平均，得首项。

## 一枚可以转动的有向概率差

在 $B_{\rho/2}(0)$ 内取两颗互为中心反射的小球 $B_+,B_-$，中心为 $\pm(\rho/4)e_1$，半径 $\rho/16$。记 $S\in B_+^k,T\in B_-^k$。有 $k\asymp_\rho L^2$，使
$$
             J=\frac1{(k!)^2}\int Z_0(S-T)\,dS\,dT
                            \ge e^{-C_\rho L^3}.                    \tag{4}
$$
在物理单位，用[磁窗阵列 (5)](../thermal/array.md#从短柱读数到长柱读数)。固定其中的短程 $t>0$ 和探针，再把横距固定得充分大。两排的横向正方形可取边长 $c\rho L$，内切口相距 $\rho L/2$，窗的厚度及峰值固定。于是 $k\asymp_\rho L^2$，每对下界为 $e^{-C_\rho L}$。每腿换回宏观积分只损失固定常数及 $L^{\Delta-3}$，阶乘也只损失 $e^{-O_\rho(L^2\log L)}$。这里无需取任何柱内真荷谱底。

以 (4) 的被积式归一取概率，令 $\alpha_L,\beta_L$ 为各一枚正负腿的边缘，$\nu_L=\alpha_L-\beta_L$，$\tau_L=\alpha_L+\beta_L$。取 $x\in K+B_{2\rho}$ 和 $O\in SO(3)$。因零偏置的旋转和平移不变，可把这些球同时移为 $x+OB_\pm$。在 (1) 第二份中只取对应的 $k$ 阶积分，权重是 $e^{-v-u}$ 和 $e^{-v+u}$。用 Jensen 并再取互换两球的词，得
$$
  \left|\int u(x+Oy)\,d\nu_L(y)\right|
      \le C_\rho L+\int |v(x+Oy)|\,d\tau_L(y).                       \tag{5}
$$
先对 $x$ 卷一份支于 $B_{\rho/4}$ 的固定光滑偶概率 $\omega$，右端第二项至多 $C_\rho\log L$。因此 (5) 对 $\omega*u$ 的左端至多 $C_\rho L$，对所有旋转一致。

令 $D=\int y_1d\nu_L(y)$，则 $D\ge 3\rho/8$。以 $\sigma_r$ 表半径 $r$ 的实心球均匀概率密度，置
$$
                  \psi_L=\omega *\left(
                       D^{-1}\int y_1\sigma_{|y|}\,d\nu_L(y)\right).
$$
因为 $y_1d\nu_L\ge0$，括号内也是概率。对任意光滑函数 $f$，
$$
        \int_{SO(3)} Oe_1 \int f(x+Oy)\,d\nu_L(y)\,dO
               = \frac13\int y_1\nabla(\sigma_{|y|}*f)(x)
                                                         \,d\nu_L(y).
$$
左边用 Haar 概率。条件于 $Oy=r n$，$Oe_1$ 的均值为 $(y_1/r)n$。再用球面散度公式即得等号。取 $f=\omega*u$ 用 (5)，得 (2) 的末项。第二项由 $\|\psi_L\|_\infty\le\|\omega\|_\infty$ 直接得到。这个共同平移律依赖于 $L$，不必让两排上的边缘概率先有极限。
