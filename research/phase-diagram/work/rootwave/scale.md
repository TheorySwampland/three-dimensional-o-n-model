# 周期磁化率发散时首根必须逼近的速度

研究推导，待复核。三维最近邻，$N\ge2$，偶周期边长 $L\ge4$，$\beta$ 在固定正紧区间。零场点积核为 $G_L(x)$，$\chi_L=\sum_x G_L(x)$，$|x|$ 为环面最短代表的欧氏长度。写
$$
     B_L=\sum_x |x|^2 G_L(x),\qquad
     r_L=\min\left\{r>0:\ \mu_0\exp\left(\mathrm i r\sum_i T_i\right)=0\right\},
$$
$T_i$ 为第一分量。$r_L$ 是实际场的虚根模长，相关的[平方变量首根](../../../ising-to-o-n/work/phase-diagram/first.md)是 $r_L^2/2$。另定义
$$
        d_L=\begin{cases}
           L,&N=2,\\
           L/\log(2+L),&N\ge3 .
        \end{cases}
$$
$g_\beta(\mu)$ 表示零场在一个内部平面上加化学势 $\mu$ 时的每点增压。

## 结论

对所有正温度参数，有
$$
 \boxed{\quad
          r_L^2 B_L\le C,\qquad
          r_L^2 B_L\le C\left[
          \frac{g_\beta(\mu)+r_L+L^{-1}}{\mu^2}\right]
                    \quad (0<\mu\le1).
        \quad}                                                       \tag{1}
$$
若 $\beta\in\mathcal D_N$，则
$$
 \boxed{\qquad
              B_L\ge c d_L^3,\qquad
              r_L\le C d_L^{-3/2}.
       \qquad}                                                       \tag{2}
$$
这对所有充分大偶边长成立，不要求 $\beta$ 为有序点。若同时 $m_*(\beta)=0$，则 $r_L=o(d_L^{-3/2})$。两项一起也允许 $\beta=\beta_L\in\mathcal D_N$ 变化且趋于零磁化点。特别在 $\beta_*$、$\beta_c$ 和每个有序分支的有限端点都可用。**这些点仍未由此识别为同一个点。**

例如若另有 $g_\beta(\mu)\le C\mu^{2+\alpha}$，$\alpha>0$，则在周期发散点取 $\mu=L^{-1/(2+\alpha)}$ 得
$$
                r_L\le C d_L^{-3/2} L^{-\alpha/(4+2\alpha)}.
$$
这里没有假定化学势具有统一的幂次上界。

## 用最小格频读零场二次矩

对一根横轴 $Y$，记 $K_h(x)=\mu_h(Y_0Y_x)$，指数场取 $h\sum_iT_i$。对非零格频 $k$，
$$
       F_k(h^2)=\widehat K_h(0)-\widehat K_h(k).
$$
由[任意实列的联合谱](../../../ising-to-o-n/work/infrared/sharpness/ray-spectrum.md#结论)取余弦、正弦表并求和，有
$$
              F_k(t)=\int_{[r_L^2,\infty)}(t+s)^{-2}\,d\omega_k(s),
                    \qquad d\omega_k\ge0 .
$$
下端可用实际首根的平方。确实该文[传极限](../../../ising-to-o-n/work/infrared/sharpness/ray-spectrum.md#通过极限)中测度支在各逼近的首根平方以上，归一化配分在任一不含实际零点的闭圆盘上紧收敛，所以可先用任意小于 $r_L^2$ 的正下端，得到的下式再送到 $r_L^2$。特别
$$
                    F_k(0)\le4 F_k(r_L^2).
$$

取时间方向 $e_1$，在每张时间切面 $j$ 上给全部穿面键加相同实转角 $\varphi_j$，只转 $TY$ 平面。写 $\mathcal K_{L,h}(q)$ 为负对数配分的这一 Hessian 除以切面面积后，在一维格频 $q$ 的特征值。由[角流及场转动](../../../ising-to-o-n/work/continuity/density-energy.md)，
$$
            h^2 F_{q e_1}(h^2)= 4\sin^2(q/2)\mathcal K_{L,h}(q),
              \qquad 0<|q|\le\pi .
$$
确实把每个顶点的场按所在层旋转指定角度，改变变量后只在穿面键上留下层角的相邻差。直接对数微分所得另一边是 $h M_L-h^2\widehat K_h(q e_1)$，用横向 Ward 等式即得。

还有
$$
              0\le\mathcal K_{L,h}(q)
                        \le\mathcal K_{L,h}(0)\le\beta .              \tag{3}
$$
前后界可用条件圆周图的整数流及直接二阶导数。说明中间比较。相隔 $j$ 层的两份总角流协方差为零场偏移转移上插入两份导核的迹除以正配分。这里纵向场 $h$ 任意，零场偏移指键角取零。转移 $T$ 正且对称，导核 $D$ 实反对称，所以在 $1\le j<L$ 时，
$$
          \operatorname{Tr}(D T^{j-1} D T^{L-j-1})
                            =-\|T^{(j-1)/2}D T^{(L-j-1)/2}\|_{\rm HS}^2\le0 .
$$
负对数 Hessian 在非对角位置取此量的相反数，故其零频最大。现在取 $q=2\pi/L$，以 $1-\cos(qx_1)\ge c x_1^2/L^2$ 及立方对称性，
$$
     B_L\le C L^2 F_{q e_1}(0)
             \le C r_L^{-2}\mathcal K_{L,r_L}(0).
                                                                    \tag{4}
$$
已得 (1) 的第一项。

## 化学势上界保留有限盒

给所有穿面键同一纯虚偏移 $\mathrm i\mu$，记配分为 $Z_L(\mu,h)$。用[联合增压 (6) 的有限图下界](../../../ising-to-o-n/work/continuity/density-energy.md)，
$$
     \tfrac12\mu^2\mathcal K_{L,h}(0)
            \le V^{-1}\log \frac{Z_L(\mu,h)}{Z_L(0,h)} .
$$
这里只用给定其余坐标后，同向场圆周图的加倍不等式，再按零偏移环境平均。对右边，$Z_L(0,h)\ge Z_L(0,0)$，且
$$
                         Z_L(\mu,h)\le e^{h V}Z_L(\mu,0).
$$
确实无场转移 $T_\mu$ 在每个整数荷上是 $T_0$ 乘正数 $e^{\pm \mu q}$，仍为正算子。加场即用层乘子 $D=\exp(h\sum_{x\in\text{层}} T_x/2)$ 把转移改成 $D T_\mu D$。其第 $L$ 次幂的迹与 $T_\mu^{1/2}D^2T_\mu^{1/2}$ 的相同，后者的本征值逐个至多 $e^{hL^2}$ 倍的原值。

最后，按[扇区和横截面的拼接](../../../ising-to-o-n/work/continuity/density-energy.md)，
$$
       \left|V^{-1}\log \frac{Z_L(\mu,0)}{Z_L(0,0)}-g_\beta(\mu)\right|
                                                        \le C/L .
$$
该处的拼接给 $L^{-2}\log(\|T_\mu\|/\|T_0\|)$ 的此精度，横截面改用周期只多 $O(L)$ 条边。把范数的 $L$ 次幂换成迹时，$\|T_\mu\|^L\le\operatorname{Tr}(T_\mu^L)\le\|T_\mu\|^{L-1}\operatorname{Tr}T_\mu$。对角核给 $\operatorname{Tr}T_\mu\le e^{C L^2}$，零荷给 $\|T_\mu\|\ge\|T_0\|\ge e^{-C L^2}$。这些估计在 $\mu\le1$ 一致。合并 (4) 得 (1) 第二项。

## 切面不收缩

若 $\beta\in\mathcal D_N$，有充分小的 $c_0,c_1>0$ 使 $1\le u\le c_0 d_L$ 时
$$
                      \sum_{|x|_\infty=u}G_L(x)\ge c_1 .             \tag{5}
$$
在 $N\ge3$，这是[周期切面倍增](../../../ising-to-o-n/work/periodic-threshold/doubling.md)证明中的中间步骤。若该和足够小，已有一个半径 $u$ 使该文 (5) 左侧至多 $1/4$。对这个半径直接作该文的逐轴倍增，跨带误差由 $C n^6 e^{-c n/(u+1)}$ 的级数控制。取小 $c_0$ 后，可将同一切面系数的不超过 $1/2$ 传到无限体积，得到可和性，矛盾。不需要先假设 $\chi_L$ 小。

在 $N=2$，[周期与自由阈值](../../input/README.md#阈值与重入)及自由态的温度单调性给原温度自由二点不可和。若 $u\le L/4$，自由 $Q_u$ 的二点由 Ginibre 不超过周期二点。自由盒的小切面系数会由 [XY 自由内图的 Simon 比较](../../../ising-to-o-n/work/sector/fold.md)推出自由二点可和，所以 (5) 成立。

将 (5) 乘 $u^2$ 求和得 (2) 第一项，代入 (1) 即得第二项。若 $\beta_L\to\beta$ 且 $m_*(\beta)=0$，用 (1) 第二项先固定 $\mu>0$，再令 $\mu\downarrow0$。由[化学势零点的二次项](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#结论)，$2g_\beta(\mu)/\mu^2\to0$，且固定 $\mu$ 时由切盒极限知 $g_{\beta_L}(\mu)\to g_\beta(\mu)$。于是 $r_L^2 B_L\to0$，得到所述小量。

## 和有序点的区别

任一固定有序点也有 $r_L^2 B_L\to0$，但速率由全盒方向决定，
$$
              L r_L^2 B_L\longrightarrow j_1^2/4 ,
$$
其中 $j_1$ 是单点第一分量特征函数的首个正根。事实上[全盒首根](../../../ising-to-o-n/work/phase-diagram/first.md)给 $V r_L\to j_1/m$，且 $B_L/L^5\to m^2/4$。为见后式，缩放位移的测度 $V^{-1}\sum_x G_L(x)\delta_{x/L}$ 的总质量趋于 $m^2$，每个固定非零整数频率的 Fourier 系数由[周期红外界](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)至多 $O(1/L)$，故弱收敛到 $m^2$ 倍的单位环面 Haar 测度。最短代表的平方长度是环面的连续函数，其平均为 $1/4$。这一步没有断言该速率反向保证有序。
