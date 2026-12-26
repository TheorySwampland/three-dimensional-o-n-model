# 由局部实向量和单位换荷固定真磁通

**条件定理，研究推导待复核。** 用[一次热迹比较](trace.md)的 S12、P38 及两份连续真空空间。允许齐次 GG 质量随观察长度 $R$ 改变。以下 $Q_R(f)$ 是在观察单位用 $f$ 涂抹的**实时间法向真磁通**。它使本地单位点单极升一荷，即[局部旋转](../lattice/ward.md#结论)的符号。$K_R=R H_R^{\rm phys}$。每个 $R$ 都先送体积再去格距，时间单位和空间单位相同。设
$$
          F_R(u)=\int_{[0,\infty)}
                          \frac{u^2}{u^2+m^2}\,d\sigma_R(m)
$$
是[真空的横向乘子](../critical/crossing.md#只看一枚正动量)，含完整原 Maxwell 项，单位 $*F_{\rm gauge}/(2\pi)$，质量按观察单位计。

## 可变的附加因子

取 $l_R>0$，$l_R\to l\ge0$。要求
$$
             l_R^2 F_R(u)\le C(1+u)\qquad(u>0) .                    \tag{1}
$$
局部只要求如下恢复。对趋零的一列 $r>0$，每一实光滑紧支测试 $f$ 支在 $O_r$ 时，向量
$$
             l_R Q_R(f)\Omega_R
$$
在[点词对应的强意义](packet.md#输入和强收敛的含义)下相对紧，任一极限都属于 $E(r)$。

则对所有固定实光滑紧支 $f$ 及 $u>0$，
$$
 \boxed{\begin{aligned}
            l_R Q_R(f)\Omega_R &\longrightarrow l J^0_{\rm X}(f)\Omega
                                         &&\text{强收敛},\\
            l_R^2 F_R(u) &\longrightarrow l^2 c_J u,
              & c_J&=\frac1{32 B_J}.
 \end{aligned}}                                                      \tag{2}
$$
第二条在正紧段上一致。两条均允许 $l=0$。没有假定带磁腿的 GG 欧氏流矩有界。

## 恢复磁空间中的真空向量

由 (1)，$\Sigma_R=l_R^2\sigma_R$ 满足 $\Sigma_R([0,M])\le C'(1+M)$。可以取局部弱极限为 $\sigma$，且
$$
       \lim_R l_R^2 F_R(u)=
                     \int \frac{u^2}{u^2+m^2}\,d\sigma(m)
$$
沿该子列成立，因为 $M\ge1$ 以上的尾部至多 $C'u^2/M$。在任何正紧段里，核及其速度都有共同可积上界。每份 $\Sigma_R$ 给出[法向 Gram (1)](vertical.md#待识别向量)，由[谱公式](../gauge/spectrum.md)在实时间使用即可。特别在任意固定测试上真空向量有共同任意阶能量矩，且各阶范数由固定 Schwartz 半范数控制。于是[实热迹条件 (1)](trace.md#一个双锥和一段时间)在上述半径列成立就足以得到所要求的局部恢复。

对可数稠密组测试抽列。由强收敛对时空平移的相容性及共同半范数界，每个紧支光滑测试都有强极限 $v(f)$，只需用小双锥分片。空间平移相容直接在对应点词上使用。时间平移相容由能量半群得到，见[公共核心](packet.md#先用远侧点词作公共核心)。空间镜射也相容。在 GG 对一次空间反射同时作内部荷共轭，使点荷标号不变、法向磁通不变。这就是 XY 磁点的普通空间反射，在两边都由保时间的 Gram 等距实施。因而 $v$ 满足[法向径向识别 (1)](vertical.md#待识别向量)，得到
$$
             v(f)=z J_{\rm X}^0(f)\Omega,\qquad
                       \sigma=z^2\pi C_J\,dm .
$$

## 两只开区定标

在一个小双锥取有界荷一操作 $B$，$B\Omega\ne0$。例如由实磁场指数取荷一 Fourier 投影，参数在零处的向量导数为非零的单位荷磁场涂抹。选一枚法向实时间紧支测试 $f(s,x)=u(s)\chi(x)$，$\int u=1$，按[局部酉实现](../insertion/strong.md#电荷的局部酉实现)在整个双锥上实现旋转。在与之及测试支撑严格类空的另一小双锥取有界荷负一操作 $A$，使
$$
                           \omega(BA)\ne0 .
$$
确实 $B^*\Omega\ne0$ 由局部分离，另一双锥循环，取内部荷投影后配对不变。

将 $B,A$ 在各自双锥传为保持荷的 $B_R,A_R$，按[局部双向强收敛 (1)](packet.md#输入和强收敛的含义)连同伴随一起传递。局部旋转对 $B_RA_R$ 的共轭只乘 $e^{is}$。在真空配对中对参数 $s$ 求导，只让两端真空向量受生成元作用，给出
$$
 \begin{split}
       &\langle l_R Q_R(f)\Omega_R,B_RA_R\Omega_R\rangle
        -\langle (B_RA_R)^*\Omega_R,l_R Q_R(f)\Omega_R\rangle\\
       &\hspace{40mm}=l_R\,\omega_R(B_RA_R).
 \end{split}                                                        \tag{3}
$$
这里 $f$ 可取 Gevrey，严格余量容许使用 [GG 局部荷作用](../lattice/ward.md)。左边沿所取子列趋于 $z$ 乘同一 XY 真空差，右边趋于 $l\,\omega(BA)$。故 $z=l$，包括 $l=0$。最后
$\int_0^\infty u^2(u^2+m^2)^{-1}\pi C_J\,dm=c_J u$。极限唯一，得到 (2) 的全列结论。
