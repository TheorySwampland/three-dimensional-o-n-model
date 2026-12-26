# 两枚近二荷对远二荷、远三荷的联合幂降

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，取[有荷比历史的非高斯纪录 (1)](../virial/slope.md) $s=2^j,\ j\in\mathcal E$。沿用[平移稳定性](shift.md)的记号，$C(P)$ 是整数荷矩，
$$
      a=a_s=X_s/s^3,\qquad b=b_s=\sqrt{K(se_1)},\qquad d=b/a.
$$
存在固定 $L,\gamma>0$ 使下式成立。给出 $x,y,z,i,j'$ 和可选的一枚 $k$。假设
$$
        h=1+|x-y|\le s,\qquad
        \operatorname{dist}(\{x,y,k\},\{z,i,j'\})\ge Ls .
$$
省去 $k$ 时也从假设删去。组内其余距离任意，允许重合。则
$$
 \boxed{\begin{aligned}
        C(2x+2y-2z-i-j')&\lesssim a b^3(h/s)^\gamma,\\
        C(2x+2y+k-3z-i-j')&\lesssim a b^4(h/s)^\gamma .
 \end{aligned}}                                                    \tag{1}
$$
第二行把[两次有序相遇 (2)](../first.md#分离的三荷和四荷)中的一点四荷换成相距可接近宏观级的两枚二荷。在 $x=y$ 时该文的上界可以更强。这里的共同背景只有一枚偶极，取混合源偏导以后再用同号 Rayleigh 不等式。

## 一侧裂腿的点态版

记 $G_{uv}=G(u-v),\ H_{uv}(p)=C(2p-u-v)$。在本尺度，距离至少 $s/4$ 时 $G_{uv}\lesssim a,\ K_{uv}\lesssim b^2$，固定倍率间隔上下可比，见[两向传递 (1)](../winding/record.md#两方向的纪录传递)。
另有[逐腿反射 (1)、(9)](../../large-charge/pointmirror.md)
$$
  H_{uv}(p)\lesssim b\sqrt{G_{pu}G_{pv}},\qquad
  K_{pu}/G_{pu}\lesssim b^2/a\qquad(|p-u|,|p-v|\ge s/4).             \tag{2}
$$
以下设 $|v-p|,|w-p|\ge s/2$ 对 $p=x,y$ 均成立。取 $\tau>0$ 充分小，
$\lambda=(h/s)^\tau,\ \varepsilon=\lambda^{1/4}$。则
$$
       C(x+y-v-w)\lesssim a^2\varepsilon,\qquad
       C(x+y-2v)\lesssim ab\varepsilon .                            \tag{3}
$$
若 $\max(G_{xv},G_{yv})\ge\varepsilon a$，两式均可将 $\varepsilon$ 换成 $\lambda$。

只证 $h/s$ 足够小。按[中间纪录 (4)](shift.md#取一枚中间纪录)取 $h\le r\le s(h/s)^\theta$，$d/d_r\lesssim (r/s)^\delta$，普通及二荷历史上包络均与末值可比，$\theta,\delta>0$ 固定。取 $\tau<\min(\theta,\theta\delta)$。若所述最大值达标，则[分离点的一阶差分](../../ward/flux/chart.md#结论)给
$$
     G(v-u)\asymp G_{xv}\qquad (|u-x|\le 8r),
$$
因为改变量至多 $C(r/s)a$。又 $P$ 为[普通无限臂一访](../virial/charge.md#所有尺度)时有 $P(v-p)\lesssim b$ 对 $p=x,y$ 成立，故
$$
                   P(v-p)/G_{vp}\lesssim d/\varepsilon=o(d_r)
                           \qquad(h/s\to0).
$$
在[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)用锚点 $v$、辅助端 $w$，再用 (2)，上界是 $C ab/d_r\lesssim a^2\lambda$。辅助端也取 $v$ 则为 $C b^2/d_r\lesssim ab\lambda$。最大值不达标时用复 Wick 和 (2) 即得 (3)。

## 只加一个偶极

取 $z'$ 在距 $z$ 为 $s$ 至 $20s$ 的壳中，保证距 $i,j'$ 各至少 $s$。取 $t$ 在距 $x$ 为 $3s$ 至 $10s$ 的壳中，保证距 $k$ 至少 $s$。可用候选点间距 $3s$ 的数个轴点。置
$$
  D=z'-z,\qquad C_D(U)=C(D+U)/C(D),\qquad
       u=d^{-1}\delta_z + a\delta_{z'}+\delta_i+\delta_{j'}+\delta_t .
$$
设 $L$ 充分大，$C(D)\asymp a$。对 $p=x,y$，
$$
   C_D(p-t)\gtrsim a .                                              \tag{4}
$$
确实 Ginibre 和反方向复 Wick 给
$C(D+p-t)\ge G_{z'z}G_{pt}-G_{z'p}G_{zt}$，
最后一项由滑动红外至多 $C L^{-2}a^2$。

写 $P_n^D(p)=C_D(np-u^n)$，$u^n$ 表示各按 $u$ 求和的 $n$ 枚负腿。又写 $M_{mn}^D(x,y)=C_D(mx+ny-u^{m+n})$。将证明
$$
 \begin{gathered}
    P_1^D(p)\asymp a,\qquad P_1^D(k)\lesssim a,\qquad
    P_2^D(p)\lesssim ab,\\
                 M_{11}^D(x,y)\lesssim a^2\varepsilon^{1/2}.         \tag{5}
 \end{gathered}
$$
一腿下界见 (4)。上界中 $i,j',t$ 称普通腿，由 Wick；选到 $z'$ 时直接消去，选到 $z$ 时由 (2)。

两腿先取 $p,q$ 为 $x,y$ 或同一点 $x,x$、$y,y$。若两负腿均不选 $z$，则当有一腿在 $z'$ 时直接消去该标签。没有 $z'$ 时用[开迹交换](../../large-charge/dipole.md#输入和交换)与真空换出 $p,q$ 的两位伙伴，留 $z'$ 到其余一位伙伴的普通二点。由 (3) 和 (2) 分别给 $M_{11}^D$ 和 $P_2^D$ 所需上界。当刚好选 $z,z'$ 时，消去 $z'$，用 (3) 的第二项或 $K_{pz}\lesssim b^2$ 即可。

## 一枚或两枚新增的 $z$ 标签

对一枚新增 $z$ 和一枚普通腿 $v$，分子为 $C(p+q+z'-2z-v)$。与 $p-z$ 作差向交换，有
$$
 \begin{aligned}
 G_{pz} C(p+q+z'-2z-v)
 \le {}&C(p+q-2z) C(p+z'-z-v)\\
       &+C(p+q-z-v) C(p+z'-2z).                                  \tag{6}
 \end{aligned}
$$
这是从差向 $q+z'-z-v$ 的 $z'$ 出发，终端只能是 $v$ 或 $z$。

当 $p=q$，首项除回 $G_{pz}$ 后至多 $C b^2 a$，用 (2) 的第二项及 Wick。次项由 (2) 的第一项两次，每次都留下 $\sqrt{G_{pz}}$，故仍付 $C b^2 a$。乘 $d^{-1}/C(D)$ 后至多 $C ab$。

对于 $M_{11}^D$ 令 $G_{pz}=\max\{G_{xz},G_{yz}\}$，另一个点为 $q$。若 $G_{pz}\ge\varepsilon a$，在 (6) 两项用 (3) 的加强版和 (2) 或 Wick，得到
$$
       C(p+q+z'-2z-v)\lesssim \lambda a^2 b/\varepsilon .
$$
若 $G_{pz}<\varepsilon a$，与真空交换取 $2z$ 的两枚伙伴，其中至少一个是 $p,q$ 之一，故由 (2) 及剩余二点上界，分子至多 $C\sqrt{\varepsilon}a^2 b$。乘 $d^{-1}/C(D)$ 即得 (5) 所需。

最后两枚都选 $z$。由[钉点同号源 (2)](../../non-gaussianity/reconnect/pin.md#钉点后的同号源)，
$$
      C(p+q+z'-3z)
          \le C(p+q-2z) H_{pz'}(z)/G_{pz}.
$$
当 $p=q$，取 (2) 得 $C b^3$。在 $M_{11}^D$ 上，若 $G_{pz}\ge\varepsilon a$，由 (3) 加强版，至多 $C\lambda a b^2/\varepsilon$。否则在两项均用 (2)，得 $C b^2\sqrt{G_{qz} a}\lesssim \sqrt{\varepsilon} ab^2$。乘 $d^{-2}/C(D)$ 后仍得 (5)。

## 同号稳定性与系数

固定 $D$ 后，$C_D$ 的同号比较与[反号源固定的情形 (3)](shift.md#反号源固定后的同号比)相同。实际上在有限图先对正源 $z'$ 和负源 $z$ 分别微分一次，再固定全部负源为 $u$，正源取非负窗口的线性组合。得到的函数除以 $C(D)$，按旋转和特化仍是实稳定多项式的局部一致极限。
所以由 (5)
$$
 \begin{aligned}
    M_{22}^D(x,y)
       &\le 3 P_2^D(x) P_2^D(y)
                  \frac{M_{11}^D(x,y)}{P_1^D(x)P_1^D(y)}
          \lesssim a^2 b^2\sqrt{\varepsilon},\\
    C_D(2x+2y+k-u^5)
       &\le 5 M_{22}^D(x,y) P_1^D(k)
          \lesssim a^3 b^2\sqrt{\varepsilon}.
 \end{aligned}
$$
此处阶乘来自正负荷数相等。第一行取负腿 $z,z',i,j'$，再乘 $C(D)d/a\lesssim d$；第二行取 $z,z,z',i,j'$，乘 $C(D)d^2/a\lesssim d^2$。因所有位置系数非负，标签重合也可直接保留所写的一项。得到 (1)，可取 $\gamma=\tau/8$。
