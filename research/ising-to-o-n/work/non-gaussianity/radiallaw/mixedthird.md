# 一枚真二荷加同号近腿向三枚远窗的三次幂上界

**研究推导，待复核。** 采用[接触](touch.md)的全部条件。特别是三维最近邻零场球面，$N=3$，周期磁化率端点、W，二进两端 $r\ll t$ 为可积二荷牛顿纪录，$tg_t/(rg_r)\to1$，内端另有[三荷的两个内向条件](../replica/majorization.md#假设与结论)。记
$$
        c_l=b_l/(\sqrt2 g_l),\qquad
                  c_t/c_r\to x\in[0,1].
$$
固定非负光滑 $p$ 紧支于 $(2,3)^3$，$p_r(i)=r^{-3}p(i/r)$。固定非负光滑 $\phi$ 紧支在离开原点的固定比例环带，$(G*\phi)(0)=1$，写 $h_t(j)=\phi(j/t)/(t^3g_t)$。

## 结论

对任意 $\epsilon>0$，
$$
 \boxed{\quad
       \limsup_r
           \frac{\langle z_0^2 z_{p_r}\bar z_{h_t}^3\rangle}{6c_r}
                            \le C_\epsilon x^{3-\epsilon} .
       \quad}                                                       \tag{1}
$$
这里取 $0<\epsilon<3$ 即足够，常数可依赖母窗及共同纪录常数，与 $x$ 无关。先取热力学及格距极限，再改变 $x$。特别该上极限随 $x\downarrow0$ 为 $o(x^2)$。未给在同一列 $c_t/c_r\to0$ 时的相对误差。

## 选中同一块的代价

取[抽腿页](sine.md#两种测度和结论)中 $W=\sqrt{g_r}h_t$，有 $V(0,W)/\sqrt{g_r}\to1$。用其 $\xi,\nu$ 及三枚局部窗 $v,p,h$。
令 $E$ 为两条 $Z$ 臂 $\delta,\omega$ 所属开块不同的事件。另令 $\Theta$ 为保持 $\gamma:W\to W$ 上同一 $v_i/(r^3\sqrt{k_r})$ 时间切口，再将 $\omega$ 和 $\delta$ 换成一条 $Z$ 臂 $i\to W$。令 $c$ 是在读完 $\gamma$ 的余图中补回该单臂选出的 $Z$ 块。则
$$
       \xi(E^c)\le \int u_c(p)u_c(h)\,d\Theta .
                                                                    \tag{2}
$$
给定 $\gamma$ 和切口后，在该余图按 $Z$ 真实开边展开左边，先只保留四枚 $Z$ 端在同块的限制，舍去配对限制。按[开边与配对](../reconnect/local.md#两个不同局部块通过盒外连通)，四端绝对值乘这一限制的期望正是用 $i,W$ 选块再乘另外两端的块质量。此处 $P_0=[p],H_0=[h]$ 已含内磁单位。

由[三荷三次方传递 (1)](../replica/cube.md#结论)及固定尺度三荷的分离普通腿公式，
$$
         \|\Theta\|=\sum_i\frac{v_i}{6r^3\sqrt{k_r}}\,
                      \langle z_i^3\bar z_W^3\rangle
                   \longrightarrow
                            \frac{x^3}{\sqrt6}\int v .
                                                                    \tag{3}
$$
在 $t$ 的母窗坐标下位置移动 $O(r/t)$，可由光滑包络和三荷分离读数控制。

对 $F=[p+h]$ 及任一固定 $j\ge1$，
$$
               \limsup_r\int u_c(p+h)^{2j}d\Theta\le C_j .
                                                                    \tag{4}
$$
确实用 $X,Y$ 两色把 $\gamma$ 的两半接回，用 $Z$ 色读其余全部标签。左边格上量至多
$$
       \sum_i \frac{v_i}{r^3\sqrt{k_r}}\,
                   \langle X_iY_i Z_i\,X_W Y_W Z_W\, Z_F^{2j}\rangle .
$$
这是因为在 $\gamma$ 的余图，$Z$ 的同块项被其全磁矩覆盖，另两轴和切口用指定配对重拼。将两端 $Z_i,Z_W$ 先抽路，只有两种情形。

* 彼此配对时，余下的 $2j$ 枚 $F$ 在三臂末图读实磁矩。三臂都从 $i$ 到 $W$，可在平面读成 $z_i^3\bar z_W^3/6$，其余实磁矩用垂直色。因两块 FKG，该矩至多付原图同阶实磁矩乘三臂质量，见[整体末图磁矩](prefix.md#整体末图磁矩)中的反向比较。故有界。
* 两枚各接一枚 $F$ 时，还余 $2j-2$ 枚普通磁腿。四臂是 $i\to W$ 两条、$i\to F$ 和 $F\to W$ 各一条。放开为 $i,i,i,F$ 对 $W,W,W,F$ 的全部编号接法后，仍可用同一被动实色比较。因此只须四臂本身在 $\sqrt{k_r}$ 单位有界。用[四臂支配](sine.md#给四臂的支配)在一座固定足够大的盒子取常数测试即可。
  该支配允许两枚近窗同为 $F$。反射平方中普通窗与高荷仍可在横向坐标上分开，同窗普通腿用固定高阶磁矩；参考端去筛选的正底可缩到两个互离子窗，再用真三荷磁投影。并不要求这两枚近窗的支撑不交。

因而由 Hölder 对任意固定 $j>1$，
$$
                   \limsup_r\xi(E^c)\le C_j x^{3-3/j}.
                                                                    \tag{5}
$$

## 给定远臂前缀的局部相交下界

取一列使 $\|\nu\|\to m$。若 $m=0$ 则不需下界，下面设 $m>0$。固定 $A$ 大于全部近窗支撑所在的盒半径，取 $\delta:P_0\to W$ 至初离 $rQ_A$ 的真实前缀，记其缩放路径及占用为 $\Lambda$。在 $\nu$ 下其联合极限由[前缀比较 (2)](prefix.md#前缀的比较)受固定参考端支配。因此 $\Lambda$ 的极限测度 $\rho$ 由固定常数倍的布朗运动从 $p(y)dy$ 出发、至初离 $Q_A$ 的律上控。确实固定一座大于 $Q_A$ 的比较盒，参考布朗臂在初离处只付有界终点势。其余两臂按 $v$ 取过切口，总质量亦有界。初离规则在布朗律下几乎处处连续。记 $\lambda(dz,d\Lambda)$ 为 $i/r$ 和前缀在 $\nu$ 下的联合极限，因此 $\rho$ 是其第二边缘。

在 $\xi$ 下取 $\Lambda,L^\omega$ 和事件 $E$ 的联合极限。其存在性来自[抽腿式 (1)](sine.md#两种测度和结论)，零阶给 $\Lambda$ 的边缘，局部正测度的紧性只需每个固定紧盒有一枚控制其质量的非负窗。具体地，零阶可对任意随格距改变的筛选使用，所以也把前缀的紧性传至 $\xi$。给定 $\Lambda$，用 $\rho$ 作底测度，记余下变量的**未归一**条件测度为 $\pi_\Lambda$。则几乎处处，
$$
     \int L^\omega(a)^j\,d\pi_\Lambda
          =\frac1{\sqrt3}\int\lambda(dz\mid\Lambda)\,
                           \mathcal B_{zh}[L(a)^j],
                               \qquad j=0,1,2 .
                                                                    \tag{6}
$$
这里 $\lambda(dz\mid\Lambda)$ 是概率。对确定性窗和任意有界连续前缀测试先用抽腿式，再用可数稠密窗和极化，得到几乎处处的局部一、二阶测度等式，故也可在给定 $\Lambda$ 后选窗。

选 $\ell>0$ 使 $\operatorname{supp}p$ 的 $3\ell$ 邻域仍在 $Q_A$，且与 $\operatorname{supp}h,B_0$ 有正距。从前缀初点走到初离其 $\ell$ 球，记此段占用为 $\mu$，时长为 $T$。在 $\rho$ 下有
$$
                    0<T<\infty,\qquad
          \mathcal E(\mu)=\iint G(j-k)\,\mu(dj)\mu(dk)<\infty .
$$
且对每个固定 $q\ge1$，
$$
          \int [\mathcal E(\mu)/T^2]^q\,d\rho\le C_q .
                                                                    \tag{7}
$$
确实布朗初离的短时概率至多 $C e^{-c/T_0}$ 于 $T\le T_0$，由各坐标反射即得。$T$ 有各阶正矩，且 $\sup G*\mu$ 有各阶正矩，由[布朗小球上界](touch.md#布朗占用的上界和局部绕行)即可，配合前缀支配和 Cauchy 得 (7)。

在[开块接触 (1)](touch.md#结论)中取 $b$ 在 $\operatorname{supp}p$ 的 $2\ell$ 邻域等于一，$\eta$ 支在单位球。对 $l<\ell$，令 $a_l=\eta_l*\eta_l*\mu$，有 $I_l\ge L^\omega(a_l)$。给定 $\Lambda$，由 (6) 和布朗占用的时间排序，
$$
  \int L^\omega(a_l)\,d\pi_\Lambda\ge c T,\qquad
  \int L^\omega(a_l)^2\,d\pi_\Lambda\le C\mathcal E(\mu).
$$
确实首式的积分核为 $\alpha_0 G(z-y)(G*h)(y)$，在所需紧区有正底。第二式的时间排序核为
$2\alpha_0^2 G(z-y)G(y-y')(G*h)(y')$，由间隙上界只剩 $C G(y-y')$，卷积概率核不增牛顿能量。又 $\pi_\Lambda$ 总质量有共同上界。由 Cauchy，有一个固定 $c'>0$ 使
$$
                \pi_\Lambda\{I_l>c'T\}
                         \ge c'\frac{T^2}{\mathcal E(\mu)} .
$$
在所取共同极限中，$\int\mathbf1_E(I_l\wedge1)\to0$，因为固定 $l$ 的截断乘积可按占用测度取限，随后用[开块接触 (1)](touch.md#结论)。故 $\int\pi_\Lambda(E,\ I_l>c'T)d\rho\to0$，先限 $T$ 离零再放开即可。
于是由 (7) 和 Hölder，
$$
       \liminf_r \xi(E^c)
                \ge c'\int \frac{T^2}{\mathcal E(\mu)}\,d\rho
                \ge c_q m^{1+1/q}.
                                                                    \tag{8}
$$
这里可先在任何达到下极限的进一步子列上进行上述论证。结合 (5)，任取 $j,q$ 足够大得
$$
                  \limsup_r\|\nu\|\lesssim_\epsilon x^{3-\epsilon}.
                                                                    \tag{9}
$$

## 回到真点

欲读给定的 $p,\phi$，在 (9) 取稍大的非负光滑包络 $p^+,\phi^+$，前者仍在 $(2,3)^3$，后者仍支于固定比例环带。取 $v$ 支撑充分小、积分一，使对 $v_i>0$，共同平移 $i$ 后 $p^+$ 覆盖原 $p$，$\phi^+$ 也覆盖原 $\phi$。后者只需 $r/t\to0$；可在使用 (9) 时先将 $\phi^+$ 归一化，外乘固定正常数。因各配对权非负且原图平移不变，使用上述包络的 $\nu$ 总质量至少为
$$
       (1+o(1))\frac{g_r}{6 b_r}
                          \langle z_0^2 z_{p_r}\bar z_{h_t}^3\rangle .
$$
用 $b_r=\sqrt2\,c_r g_r$，这就证明 (1)。
