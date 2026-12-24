# 收缩同号磁窗在远处只留下牛顿乘积

**研究推导，待复核。** 取[两头小窗](window.md)的三维最近邻、偶周期磁化率端点、W 与固定有限整数 $N\ge3$。用二进 $r\ll s$，两端都是同常数的可积二荷牛顿纪录，$s g_s/(r g_r)\to1$。$\alpha=1/\sqrt2$，$G(x)=1/|x|$，普通内端 $p_r$ 取固定光滑紧支的概率母窗。写
$$
          O=\frac{b_r}{b_s}z_{p_r}^2,\qquad
          F_s(x,y)=\langle O\bar z_x\bar z_y\rangle/g_s .
$$
位置 $x,y$ 在格点，读连续核时以 $\xi=x/s,\eta=y/s$ 为变量，按格胞延拓。

## 结论

每列均有子列及一个 $0<c<C<\infty$ 内的常数 $a$，使
$$
 \boxed{\begin{aligned}
   F_s(x,y)&\ \overset{*}{\rightharpoonup}\ a G(\xi)G(\eta),\\
   \langle O\bar z_x^2\rangle/b_s
                &\longrightarrow\alpha a\,G(\xi)^2 .
 \end{aligned}}                                                       \tag{1}
$$
第一式在 $\xi,\eta$ 各自离开原点的紧区为有界函数的弱星收敛，允许两者相近。第二式在 $\xi$ 离开原点的紧区一致。没有要求 $c_s/c_r$ 有正下界，$c_j=\alpha b_j/g_j$。

再取二进 $t\gg s$，要求 $t$ 也是可积牛顿纪录且 $t g_t/(s g_s)\to1$。设 $f_s,l_t$ 为固定非零非负光滑环带磁窗，均以原点为中心。若 (1) 成立，则
$$
   \boxed{\qquad
     \sqrt{g_s/g_t}\,\langle O\bar z_{f_s}\bar z_{l_t}\rangle
           \longrightarrow a (G*f)(0)(G*l)(0) .
          \qquad}                                                    \tag{2}
$$
故[一访矩阵](../traceaxis/active.md#一访的矩阵)中的 $T_{p_r}$ 满足
$$
   T_{p_r}(f_s,l_t)
       =(1+o(1))T_{p_r}(f_s,f_s)
       =\left(\frac a2+o(1)\right)c_s/c_r .                         \tag{3}
$$
这里以普通窗 $p_r$ 代替根标签即可；(3) 的误差在所示较小单位下取。

## 反射界

在法向距离 $h s$ 的任一坐标镜面，固定 $h>0$，有
$$
                    \|O\|_{\rm refl}\lesssim 1/h .                 \tag{4}
$$
这里和下文固定连续几何时的上界指上极限，常数独立于 $h$。确实取二进 $s'$ 与 $hs$ 相差至多两倍，$s'$ 仍是可积牛顿纪录，$s'b_{s'}/(sb_s)\to1$，由[共同纪录](bound.md#两个端点已足以保证中间尺度的条件)及固定倍率换窗。用[两头小窗 (2)](window.md#结论)即可。

若 $\xi,\eta$ 的某个同号坐标分别至少为各自最大模的固定正比例，取该法向并使镜面距原点为较小模的充分小固定比例。$\bar z_x\bar z_y/g_s$ 的反射范数至多 $C|\xi|^{-1/2}|\eta|^{-1/2}$，由同号普通配对即可，两个标签都必须跨面。因此令 $d=|\xi|\wedge|\eta|,\ D=|\xi|\vee|\eta|$，
$$
                           F_s(x,y)\lesssim d^{-3/2}D^{-1/2}.        \tag{5}
$$
对任意其它方位，先对 $F_s$ 除以 $V(p_r,x)V(p_r,y)$。这时差一个共同因子就是一访核，满足[三点式](joint.md#内盒三点的统一上界)。在半径 $d$ 的壳上可添有界个中间点，使每对相邻点都有上述共同法向。例如最大坐标方向不同取一枚具有这两个坐标的辅助点；最大坐标反向时经任一垂直方向绕行一次。因 $V(p_r,x)\sim g_s G(\xi)/\sqrt{g_r}$，每步除去两个普通势后只付 $C\sqrt{D/d}$，乘回即得 (5)。

还要对任一 $y$ 距原点有固定正比例间隙且与原点在同一侧的情形估计
$$
                  \left\|O\,\bar z_y/\sqrt{g_s}\right\|_{\rm refl}
                                 \lesssim 1 .                       \tag{6}
$$
常数可依赖固定的有界几何和两点到镜面的正间隙。写 $p=p_r$，镜像用撇号。按[四标签三角](../../large-charge/labelexchange.md#三角不等式)，在背景 $z_p\bar z_{p'}$ 上使用另四根标签 $z_p,\bar z_{p'},\bar z_y,z_{y'}$，
$$
 \begin{aligned}
 V(p,p')\langle z_p^2\bar z_{p'}^2\bar z_y z_{y'}\rangle
       &\le2\langle z_p^2\bar z_{p'}^2\rangle
                        \langle z_p\bar z_{p'}\bar z_y z_{y'}\rangle\\
       &\quad+2\langle z_p^2\bar z_{p'}\bar z_y\rangle
                         \langle z_{p'}^2\bar z_p z_{y'}\rangle .
 \end{aligned}
$$
$V(p,p')\asymp g_s/g_r$，第一行两因子至多为 $C(b_s/b_r)^2$ 和 $C g_s^2/g_r$，分别由 (4) 和普通配对。第二行每一项由 (5) 对一端按 $p'$ 或 $p$ 的位置求和，至多为 $C (b_s/b_r) g_s/\sqrt{g_r}$。代入即得 (6)。若 $y$ 本身改为普通环带磁窗，按三角不等式积分即可。

## 分别调和

(5) 保证可取弱星极限 $F$。若 $x$ 的一小邻域可用一张坐标镜面与原点及 $y$ 的小邻域分开，便有 $\Delta_\xi F=0$。事实上将 $\xi$ 侧测试取为 $\Delta\phi$，其普通磁窗的反射平方趋于 $G(\Delta\phi,\Theta\Delta\phi)=0$，而另一侧由 (6) 有固定上界。交换 $x,y$ 亦然。

给定 $\xi\ne0$ 及 $\eta\notin\{0,\xi\}$，若 $\xi$ 不能按上式分离，则 $\eta$ 可分离。取 $\xi$ 附近小球上的测试 $\phi$，使 $\eta$ 位于包含此球和原点的最小闭直角盒的外部。那么
$$
                 \int(\Delta\phi)(z)F(z,\eta')\,dz
$$
在该盒的外部调和。它在与 $\phi$ 支撑隔着原点的一片开区上为零，由调和函数的唯一延拓，在整个盒外为零。故在所有三个位置互离时都分别调和。再用 (5) 在远离原点、两内端相近处的一致上界消去对角奇性。具体地，切去宽度 $\delta$ 的对角邻域，二阶截断误差至多 $C\delta^{-2}$ 乘体积 $O(\delta^3)$，其余项更小。

对任意一根位置变量，(5) 在零点的增长至多为 $C|\xi|^{-3/2}$，在无穷远衰减至少为 $C|\xi|^{-1/2}$。固定另一位置先对分布取调和版本。由球谐展开，零点只能有单极，减去后由 Liouville 定理得到整份核为 $aG(\xi)G(\eta)$。取两个小盒磁窗都在同一份距原点固定正距的盒内，第一式积分的正下界由[两头小窗 (1)](window.md#结论)保证，故 $a$ 有固定正下界。

## 真二荷测试

在有正间隙的远侧取任意非负光滑窗 $v$。将
$$
    \frac1{s^3 b_s}\sum_x v(x/s)\bar z_x^2
$$
换为 $\alpha\int v(\xi)\bar z_{[\eta_{\delta,\xi}]_s}^{\,2}\,d\xi$，$\eta_\delta$ 为光滑近似单位，先取格距极限再送 $\delta\downarrow0$。由[真空 Wick 投影](../plateau/selector.md)及固定高矩，差的二阶范数趋零。按反射 Cauchy 和 (4)，同一替换可在与 $O$ 的乘积上使用。于是 (1) 的第二式按光滑窗成立。由[空带微分](../../continuity/prediction.md#跨空带的微分)及 (4)，真二荷端的核在离原点的紧区等度连续，故可回到逐位置。

## 一根腿放到更远壳

记 $U=O\bar z_{f_s}$，对 $Q_{Ks}$ 外的单点令 $h(x)=\langle U\bar z_x\rangle$，$K$ 固定足够大。由 (6) 在距原点 $C s$ 的六张面上的估计，按[反射传播](../../continuity/prediction.md#结论)，在距 $D\ge C s$ 的六张坐标面都有 $\|U\|_{\rm refl}\lesssim\sqrt{s/D}$。因此[真实盒预测的两个极限及横向差分](../arrival/flux.md#任意盒内读数的两个极限)适用于该 $U$ 的外部二点。该处要求局部二阶范数至多一用于近侧的反射范数和近侧全空间极限；这里直接用六面反射界及 (1) 已知的近外部极限，不需内盒中的分布极限。

详细地，$h(\lfloor s\xi\rfloor)/\sqrt{g_s}$ 在 $|\xi|\ge K$ 趋于 $a(G*f)(0)G(\xi)$，由 (1) 的弱收敛和空带微分。远尺度 $h(\lfloor t\xi\rfloor)\sqrt{g_s}/g_t$ 的任一极限在穿孔空间调和，由上述传播界和磁窗 $\Delta\phi$ 在分离反射下为零；其模至多 $C/|\xi|$，故等于 $a'G(\xi)$。等度连续性也由同样的传播和空带微分给出。

将 $U$ 作第一轴平面反射的偶化，近远单极系数均不变。同[横向差分 (6)](../arrival/flux.md#横向零动量的差分)，$U$ 的自身通量在 $Ks$ 及 $t$ 均至多 $C s$，与普通点的混合通量横尾在归一到 $\sqrt{s^2g_s}$ 后至多 $C/M$，截断横半径取各层距离的 $M$ 倍。普通点自身通量的两端之差为 $o(sg_s)$，因为两尺度的磁振幅匹配。通量矩阵的差半正定，所以两份混合通量之差为 $o(\sqrt{s^2g_s})$。近远极限依次为 $2\pi a(G*f)(0)$ 和 $2\pi a'$，故 $a'=a(G*f)(0)$。最后对远壳积分即得 (2)。用 $V(p_r,f_s)\sim\sqrt{g_s/g_r}(G*f)(0)$，以及 $l_t$ 的对应式，得到 (3)。
