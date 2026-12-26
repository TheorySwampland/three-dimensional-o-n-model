# 一访与二荷在任意位移保留普通二点

**研究推导，待复核。** 借助[有限格距的定量旋转](../../../../phase-diagram/work/neutrality/rotation.md)，可以对[异常行的估计](exception.md)给出较短证明。另有不需要 W 或可积纪录的结论，比较时远端二点放在**原位移**。以下距离无下标时取最大范数。

## 同一组轴距

取三维最近邻铁磁单位球面，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。记
$$
 \begin{aligned}
  z_i&=s_i^1+\mathrm i s_i^2,\quad
  G_{ij}=\langle z_i\bar z_j\rangle,\quad
  K_{ij}=\langle z_i^2\bar z_j^2\rangle,\quad
  H_{uv}(i)=\langle z_i^2\bar z_u\bar z_v\rangle,\\
  g_a&=G_{0,ae_1},\qquad b_a^2=K_{0,ae_1},\qquad
  X_r=\sum_{j\in Q_r}G_{0j},\qquad Y_r=\sum_{j\in Q_r}K_{0j}.
 \end{aligned}
$$
若 $|i-j|\ge r$，有
$$
     \boxed{\qquad
            \frac{K_{ij}}{G_{ij}}\lesssim \frac{Y_r}{X_r}.
              \qquad}                                               \tag{1}
$$
而 $|u-i|,|v-i|\ge r$ 时有
$$
     \boxed{\qquad H_{uv}(i)\lesssim
                \sqrt{G_{iu}G_{iv}(G_{iu}+G_{iv})}\sqrt{Y_r/X_r} .\qquad}           \tag{2}
$$

另取二进 $R\ge r$，在 $|j-i|\ge r$ 的基础上，取与 $i,j$ 均相距至多 $C R$ 的非负磁窗 $f$，满足 $\|f\|_\infty\le C/\sqrt{R^3 X_R}$。则
$$
    \boxed{\qquad
         \frac{H_{jf}(i)^2}{G_{ij}}\lesssim
                         \frac{X_R}{R^3}\frac{Y_r}{X_r}.
              \qquad}                                               \tag{3}
$$
三式中的 $\sqrt{Y_r/X_r}$ 或其平方，还可以分别换为
$$
           \frac1{X_r}
             \sum_{\substack{a\le r\\a\text{ 二进}}}
                a^3\sqrt{g_a}\, B(a)
          \quad\text{或该量的平方},\qquad
     B(a)=\max_{1\le l\le a}(l/a)^\sigma b_l,\quad 3/2<\sigma<3 .
                                                                    \tag{4}
$$
常数允许依赖 $\sigma$。当 $N=2$ 时，以下所用的分离标签可以直接改用[两种同号标签](../twoplane/envelope.md)，证明同样适用。

## 最大坐标上的反射

[端点输入](../../continuity/endpoint.md)给出混合、格点对称、坐标及面对角反射正性和 $g_n\lesssim n^{-1}$。由[切面](../../continuity/cut.md#切面)及该处的临界条件还有 $g_n\gtrsim n^{-2}$。因此[定量旋转 (2)](../../../../phase-diagram/work/neutrality/rotation.md#结论)取 $q=1$ 可用，不必另加对其它选态的假设。
取小常数 $c_0$ 和二进 $a\le c_0 r$，要求 $g_{\lfloor a/128\rfloor}\le C_*g_a$，$C_*$ 固定充分大。先设 $a\ge128$。对 $|u-i|\ge r$，由 $2|u-i|-a\ge |u-i|_2$ 及轴向不增有
$$
                     g_{2|u-i|-a}\lesssim G_{iu}.                  \tag{5}
$$
确实旋转误差为 $O(r'^{-5/2}\log^7(2r'))$，$r'=|u-i|_2$，用 $g(r')\gtrsim r'^{-2}$ 吸收。余下的固定距离用正下界。

取 $e$ 为 $u-i$ 的某根带号最大坐标轴，$p=i+a e$。在距 $i$ 为 $a/2$ 的该坐标面反射，对 $z_i^2$ 与 $z_u z_p$ 用反射 Cauchy。不带号的反射平方根分别至多为 $b_a$ 和 $C\sqrt{g_{2|u-i|-a}g_a}$，第二项由[轴点转向链](../../large-charge/tensorhardy.md#一个双荷与两个普通端)中四标签估计得到。故有
$$
                  H_{up}(i)\lesssim B(a)\sqrt{G_{iu}g_a}.          \tag{6}
$$
由 $v$ 作同样的轴点 $q$。若 $p,q$ 在不同轴向，则 $H_{pq}(i)\lesssim B(a)g_a$，可直接由[分离标签](../twoplane/envelope.md#分离多点)在距离 $a$ 得到。若 $p=q$，用 $b_a^2\lesssim b_a g_a$。

用[标签三角](../../large-charge/labelexchange.md#三角不等式)经中间点 $p$，再对第二项经 $q$，得
$$
 \begin{aligned}
 H_{uv}(i)&\le 2(G_{iv}/g_a) H_{up}(i)
              +2(G_{iu}/g_a)H_{pv}(i)\\
 &\lesssim B(a)\left[
  \frac{G_{iv}\sqrt{G_{iu}}+G_{iu}\sqrt{G_{iv}}}{\sqrt{g_a}}
                         +\frac{G_{iu}G_{iv}}{g_a}\right].
 \end{aligned}
$$
两根普通二点都不超过 $g_a$，故得 (2) 的单项形式，即用 $B(a)/\sqrt{g_a}$ 替换 $\sqrt{Y_r/X_r}$。

为证 (1)，在 $i,j$ 间选择同一最大坐标轴，在两端分别向内走 $a$ 得 $p,q$。因 $a\le c_0 r$，按[轴向单点尺度比较](../../continuity/prediction.md#逐点的尺度比较)，$G_{ij},G_{pq}\le g_a/4$，只需预先减小 $c_0$。用 $C$ 记带号标签矩，[四、六点交换](../../large-charge/labelexchange.md#三角不等式)给
$$
 \begin{aligned}
 C(i-p+q-j)&\gtrsim g_a^2,\\
 K_{ij} C(i-p+q-j)&\le
          2G_{ij} C(2i-p-2j+q)+2H_{jp}(i)H_{iq}(j)
          \lesssim G_{ij} B(a)^2 g_a .
 \end{aligned}
$$
这里直接使用分离标签与 (6)。这给 (1) 的单项形式。

## 保留一根体窗

取 $u=j$。允许 $p$ 在 $i+ae$ 周围一座半径 $c a$ 的小盒中移动，$e$ 仍指向 $j$。此时 $G_{ip}\asymp g_a$，因 $g_{\lfloor a/128\rfloor}\lesssim g_a$、轴向对数凸及定量旋转。对 $H_{jp}(i)$ 在同一面反射，$p$ 的镜像距在 $[a/2,2a]$，故 (6) 仍成立。以横线表示按这座小盒平均。我们有
$$
                   \overline{H_{pf}(i)}
                       \lesssim B(a)\sqrt{X_R/R^3}.                 \tag{7}
$$
确实，令 $l$ 为 $f$ 的点标签，$D=1\vee|l-i|$ 按二进分档。先去掉 $\|f\|_\infty$。当 $D\gg a$ 时固定 $p$，按[远端壳平均](../twoplane/average.md#结论)合计至多
$C B(a)\sum_{D\le C'R}D^3g_{\lfloor D/8\rfloor}\lesssim B(a) X_R$。
当 $D\ll a$ 时固定 $l$，改对 $p$ 作远端壳平均，合计至多
$C g_a\sum_{D\le a}D^3 B(D)\lesssim g_a a^3B(a)$。
这里 $B(D)\le(a/D)^\sigma B(a)$，$\sigma<3$。当 $D\asymp a$，若普通两点互近，只把它们的距离下截一记作 $d$。由分离标签，单项至多
$C B(a) g_{\lfloor c d\rfloor}$，重合时两根普通腿费用为常数。求和后至多 $C B(a) X_{Ca}$。由盒和倍增得 (7)。

由 $G(i,f)\lesssim\sqrt{X_R/R^3}$、(6)、(7)，
$$
     H_{jf}(i)\lesssim
          \frac{G(i,f)}{g_a}\overline{H_{jp}(i)}
             +\frac{G_{ij}}{g_a}\overline{H_{pf}(i)}
         \lesssim \sqrt{\frac{X_R}{R^3}}\,
                              B(a)\sqrt{G_{ij}/g_a}.
$$
这给出 (3) 的单项形式。

## 对轴距求平均

取足够大的 $C_*$，则在所有二进 $a\le c_0 r$ 中，满足 $g_{\lfloor a/128\rfloor}\le C_*g_a$ 的项有
$$
                    \sum_{\rm 保留} a^3g_a\gtrsim X_r .
$$
这正是[好轴距求和](../../large-charge/tensorhardy.md#轴值和与盒内和)的选法。对 $a<128$ 可将单项形式由空背景四腿式直接给出，常数放大到覆盖这有限多项。取 $r$ 有界时也一样。对三个单项形式先开方至 $B(a)/\sqrt{g_a}$ 为一次幂，再用此权作平均，得到 (4)。由 Cauchy 及
$$
     \sum_{a\le r,\ {\rm 二进}} a^3 B(a)^2
       \lesssim_\sigma\sum_{l\le r,\ {\rm 二进}} l^3 b_l^2
       \lesssim Y_r ,
$$
即得 (1)–(3)。首步将包络最大值改为和，利用 $2\sigma>3$。

## 强场异常行的短证

在[强场异常点对](exception.md#结论)的假设下，取距离档 $|i-j|\asymp r$。由 (1)、(3) 可直接将[该文 (2)](exception.md#把分母留在零场)的第二行改成
$$
                       |P_{ij}|\lesssim \tau K_{ij}
                                   +\frac{X_R}{R^3}\frac{Y_r}{X_r}.
                                                                    \tag{8}
$$
同点亦成立，取 $r=1$。对面积 $\pi_i\pi_j$ 的异常集合 $E_\delta$，按[行体积](exception.md#异常行的体积)每档至多付 $C_\delta\tau X_r/X_R$。于是该档 $\tau^{-1}|P_{ij}|$ 的异常积分至多为 $C_\delta Y_r/R^3$，第一项直接用全档求和。在可积纪录上这不超过 $C_\delta b_R^2(r/R)^{3-2\rho}$。余下同该文最后一段即得结论。此证明省去了分离差分和离散插值，代价是调用格点定量旋转。
