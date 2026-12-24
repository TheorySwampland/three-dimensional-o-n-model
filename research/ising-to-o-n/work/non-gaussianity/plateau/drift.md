# 磁红外振幅不消失时二荷对数的相邻差

**研究推导，待复核。** 取[二荷轴值](../summable/charge.md)的三维最近邻零场铁磁单位球面、固定有限 $N\ge3$、偶周期磁化率阈值 $\beta_*$ 及其平移不变态。先取热力学极限。记 $z=s^1+\mathrm i s^2$，$G(x)=\langle z_0\bar z_x\rangle$，$g_R=G(R e_1)$，$b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle$。本页假设
$$
                         \limsup_R R g_R>0 .
$$
不另假设 W。按[紧支 Laplace 插入](border.md#结论)取 $e_R,d_R$，可将 $e_R$ 的二点换成这里的 $G$。它们的固定间隙、高度和大盒常数按下文所需选取。令 $\eta_R=\sqrt{e_R^2+d_R}$，则 $\sum_{j\ge1}\eta_{2^j}^2<\infty$。

## 结论

令 $R=2^j$，$L=-\Delta_{\rm lat}$，$\chi$ 为固定实光滑径向函数，在单位球为一，在半径二以外为零。用带号磁窗
$$
      w_R=L[\chi(\cdot/R)],\qquad
      u_R=G(0,w_R),\qquad
      c_R=\frac{\langle z_0^2\bar z_{w_R}^2\rangle}{2u_R^2}.
$$
这里 $L$ 作用于取到格点后的函数。存在 $a>0$ 使
$$
        Rg_R\longrightarrow a,\qquad u_R\longrightarrow4\pi a,\qquad
               c_R\sim\frac{b_R}{\sqrt2\,g_R}>0 .
$$
相邻差满足
$$
    \boxed{\quad
       |\log c_{2R}-\log c_R|\le C\eta_R^2+o(1)\eta_R,
       \qquad
       \sum_{j\ {\rm 充分大}}
               |\log c_{2^{j+1}}-\log c_{2^j}|^2<\infty .
    \quad}                                                         \tag{1}
$$
特别地，若磁红外振幅不消失，则沿全部大整数 $r$
$$
                        r b_r=\exp\{-o(\sqrt{\log r})\}.
                                                                    \tag{2}
$$
已知 $r b_r\to0$，故 (1) 还没有把该情形排除。这里对数的平方和是对平滑响应 $c_R$ 的结论，不直接给轴值对数同样的平方和。

## 全部充分大的半径可用

由[逐点尺度比较](../../continuity/prediction.md#逐点的尺度比较)有 $g_r\asymp r^{-1}$。盒磁化方差按红外单位有正下界，例如用[跨空带微分](../../continuity/prediction.md#跨空带的微分)在一个轴向分离点附近的两个正比例小盒求和。具体在轴距 $r$ 留出正比间隙，用转移谱锥的一阶乘子及两侧各 $O(r^{-1/2})$ 的范数，一阶格差为 $O(r^{-2})$。由[端点的遍历性](../../continuity/endpoint.md#定理)及[遍历分量的红外极限](../../continuity/ergodic.md#结论)，红外单位磁场有非退化高斯极限，特别 W 成立，协方差为常数乘牛顿核。用同一分离差分界在轴向位置平滑再撤去平滑，得到 $rg_r\to a>0$。

先固定 $2<\rho<3$，按二进尺度记 $r^\rho b_r$ 的历史纪录。由[角流下界 (1)](../twoplane/current.md#结论)其高度趋于无穷。每个纪录在所有整数内距上也满足
$$
                B_\rho(r)=\max_{1\le l\le r}(l/r)^\rho b_l
                          \le 2^\rho b_r ,
$$
因为 $b_l$ 沿轴不增。对任一固定二进倍率 $M$，在这些纪录上有
$$
                   \liminf_{r\to\infty} b_{Mr}/b_r
                                      \ge \frac1{\sqrt2 M}.
$$
事实上[宽纪录分离核 (3)](../tensor/apply.md#结论)给任一进一步极限 $K(Me_1)\ge 2\alpha^2/M^2$，$\alpha\ge1/2$。选 $M$ 足够大，充分大的纪录后至迟在 $Mr$ 必有新纪录。这给全部充分大二进 $R$ 的 $B_\rho(R)\lesssim b_R$。确实其前后两个纪录都是固定倍率范围内的，$b_R$ 至少为后者的轴值，后者的纪录高度至少为前者的高度。

于是上面的固定倍率下界对**全部**二进 $r$ 成立。给定任一 $\rho'>1$，再取足够大的固定二进 $M$，有 $b_{Mr}\ge M^{-\rho'}b_r$ 于一切充分大的二进 $r$。逐档迭代并用单调性即得 $B_{\rho'}(R)\lesssim b_R$。下文可同时使用宽纪录的估计，以及 $1<\rho'<3/2$ 下的[二荷余核消失](selector.md#牛顿平台上的二荷余核消失)。

## 固定平滑的反射替换

令 $\alpha=1/\sqrt2$。采用[分离磁链](../tensor/apply.md#结论)的规范，普通极限核记为 $P(x)=1/|x|$。对任意固定光滑环带窗 $v,w$，格点权为 $R^{-2}v(i/R),R^{-2}w(i/R)$，有
$$
 \frac{1}{b_R/g_R}\left\langle z_0^2\bar z_v\bar z_w\right\rangle
     \ \longrightarrow\ 2\alpha a^2 (P*v)(0)(P*w)(0).
                                                                    \tag{3}
$$
只须两个窗各自离开零，允许彼此重叠。确实[普通增长 (3)](../twoplane/regular.md#结论)给两普通端在固定环带时逐点 $O(b_R/R)$，可略去互相接近的端点。亦可用 $O(R^{-2})$ 一致有界且缩放后趋于给定形状的格窗。$\chi$ 的负格点 Laplace 给形状 $-\Delta\chi$，且 $(P*(-\Delta\chi))(0)=4\pi$。故得 $u_R,c_R$ 的渐近。

取[截断格点 Green 核](border.md#外点写成体积窗和小反射向量)的势 $\psi_R$ 及 $\sigma_R=\delta_0-L\psi_R$，截断选在原点附近充分小的 $\delta R$ 球内。则 $\|\psi_R\|_1\lesssim R^2$，$\|\sigma_R\|_\infty\lesssim R^{-3}$，后者总质量为一，允许有号。置
$$
                     H_R=z_0^2-c_R z_{\sigma_R}^2 .
$$
给距离原点固定正比例的镜面，取 $V=R^{-1/2}\bar z_v$，$v$ 为上面的环带权，要求 $V$ 与原点同侧，距面、距原点都至少为固定正比例，$\delta$ 选在间隙的十分之一以下。关于该面的反射半范数满足
$$
              \|H_R\|_{\rm refl}=o(b_R),\qquad
              \|H_R V\|_{\rm refl}=o(b_R).                         \tag{4}
$$
这里用到的窗形状及镜面可以分别固定成有限多种，面按最近整层取整。

先把 $H_R$ 除以 $b_R$。由[分离磁链 (2)](../tensor/apply.md#结论)和 $K=P^2$，反射平方的展开在极限中可将 $z_0^2/b_R$ 及镜像分别换为 $\alpha$ 倍的普通复高斯场在该处的 Wick 平方。只涉及至多两枚二荷，纯二荷矩仅用二点。每个普通磁窗用 $g_R^{-1/2}$ 的自旋单位，$V$ 另有固定极限倍数。反射平方各项的取限可先去掉普通端之间的近碰撞。两枚 $\sigma_R$ 同侧标签同号，且与其它标签有正距，故在反射平方中相互接近时，按[逐腿分离界 (1)](../twoplane/envelope.md#分离多点)只多付定标相对距离的逆一次幂，格距处截断。这在三维一致可积。其余所需位置都有固定间隙。

对 $\sigma_R$ 的定标有号测度先取任何弱收敛子列，记极限为 $\sigma$。因有一致的密度上界，离开碰撞处的分离收敛及上述去近碰撞都可照用。对任意在 $\delta$ 球邻域调和的函数 $h$，有 $\int h\,d\sigma=h(0)$。确实格点分部后只须对 $h(\cdot/R)$ 作一次 $L$，在势的支撑内是 $O_h(R^{-4})$，误差至多 $O_h(R^{-2})$。在高斯配对中，同一枚平方的两腿不能自接。其它所有位置均在对应 $\delta$ 球以外。因此两腿都可以独立用 $\sigma$ 平滑，**固定** $\delta$ 即给精确等式。因 $c_Rg_R/b_R\to\alpha$，故差的反射平方极限为零，得到 (4)。

## 一枚差窗分成两种几何

令 $w=w_R$，$w'=w_{2R}$，$D=w'-w$，$S=w'+w$。所求的未归一差为
$$
       \left\langle z_0^2\bar z_D\bar z_S\right\rangle .
$$
$D$ 是紧支环带势的格点 Laplace。将势用固定光滑分割分别放在六个坐标方向的 $x_1\ge hR$ 区域，$h>0$ 固定，每片允许置换和换向坐标。分割后再取格点 Laplace。每片的 $R^{-1/2}\bar z_D$ 在与它有正比例间隙的较低镜面上，反射范数至多 $C e_R$，同[外点差的估计](border.md#外点写成体积窗和小反射向量)。对每片把 $S$ 光滑分成 $x_1\ge hR/3$ 和 $x_1\le 2hR/3$ 两类，始终远离原点。

* 第一类两窗都可与零点隔开。关于 $x_1\simeq hR/6$ 的面，$R^{-1}\bar z_D\bar z_S$ 的反射范数至多 $C\eta_R$。确实四阶累积量付 $C d_R$，纯二点收缩只能跨面，含两枚差窗共付 $C e_R^2$。此处要用同号两腿使同侧普通收缩为零。结合 (4) 第一式即可。
* 第二类只隔开 $D$。对 $x_1\simeq5hR/6$ 的面，在另一侧用 (4) 第二式，$\|R^{-1/2}\bar z_D\|_{\rm refl}\lesssim e_R$。

两类相加，得
$$
            \big|\langle H_R\bar z_D\bar z_S\rangle\big|
                          \le o(1)R b_R\eta_R .                    \tag{5}
$$
在平滑项上普通四窗累积量绝对值至多 $C d_R$，故
$$
      2(c_{2R}u_{2R}^2-c_Ru_R^2)
         =2c_R G(\sigma_R,D)G(\sigma_R,S)
                       +O(c_R d_R)+o(1)c_R\eta_R .
$$

最后，
$$
 \begin{aligned}
   G(0,D)&=O(e_R),\\
   G(\sigma_R,S)-G(0,S)&=O(e_R),\\
   G(\sigma_R,D)-G(0,D)&=O(e_R^2).
 \end{aligned}
$$
第一项用差窗的反射范数和原点的 $O(R^{-1/2})$ 反射范数。第二、三项将 $\sigma_R-\delta_0=-L\psi_R$ 的 $L$ 以及 $D$ 的 $L$ 移到分离二点上。一次分部后的核为 $O(e_R R^{-3})$，由反射 Cauchy 将 $L$ 插入那一端的范数取为 $O(e_R R^{-5/2})$ 即得。两次分部后的核为 $O(e_R^2 R^{-5})$。再用 $\psi_R$ 的一次范数 $O(R^2)$、$S$ 的一次范数 $O(R)$ 和 $D$ 的势的一次范数 $O(R^3)$ 即可。

所以主项两二点积可换成 $G(0,D)G(0,S)=u_{2R}^2-u_R^2$，代价 $O(e_R^2)$。扣去后除以 $c_R$ 即得 (1)，取对数只用相邻比趋一。由平方可和及 Cauchy，$\log c_{2^j}=o(\sqrt j)$，先固定下限再令下限趋于无穷即可。用 $c_R$ 的渐近及 $b_r$ 的单调性填入各二进间隔得到 (2)。
