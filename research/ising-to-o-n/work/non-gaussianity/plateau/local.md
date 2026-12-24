# 二荷盒缝外的局部 Harnack 比较

**研究推导，待复核。** 三维最近邻零场单位球面铁磁，固定有限 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态。[盒缝通量](../arrival/weight.md#结论)中的内盒缝记录记为 $\lambda$，置 $A_\lambda=A_\lambda(P,Q)$，其中 $P,Q$ 为内盒的任意两个格点概率，允许都是真点。$B_\lambda(f,g)$ 是外侧加 $\bar z_f\bar z_g$ 两枚反端的积分。不要求 W 或振幅下界。

## 同一外侧半空间的小窗

令 $R$ 为充分大的二进半径，取固定 $0<c<C$。以第一轴为例，取两个非负窗 $u,v$，高度至多 $C R^{-2}$，都支在
$$
                  cR\le x_1,\qquad |x|\le CR .
$$
$v$ 在其中某个半径 $c' R$ 的球上至少为 $c'R^{-2}$，$c'>0$ 固定。内盒连同邻点限制在 $|x|\le c_0 R$，$c_0$ 只须按上述几何取得充分小。记
$$
             \eta_R^2=R^{-2}+e_R^2+d_R
$$
同[反射平滑](spread.md#结论)，高度、间隙等常数可按几何放宽。该列沿二进尺度可和。有常数 $C_1,C_2$ 使
$$
       \boxed{\quad
      \int A_\lambda\big(B_\lambda(u,u)-C_1 B_\lambda(v,v)\big)_+
                              \,d\omega(\lambda)\le C_2\eta_R^2 .
           \quad}                                                    \tag{1}
$$
同一坐标方向只要求两窗都在指定的半空间，可以有固定倍率的径向和横向间隔。其余五个带号方向亦然。

## 另割一张反射面

先在距原点 $aR$ 的半整面上作反射 $\theta$，$a$ 在固定正区间内。取非负光滑窗 $F=R^{-2} f(\cdot/R)$，支在面外侧的 $O(R)$ 盒内，留固定正比例间隙，并在 $(2aR,0,0)$ 附近一固定正比例球上至少为 $c_*R^{-2}$。任取 $|g|,|D|\le C F$，并假设
$$
            D=L\phi+E,\qquad L=-\Delta_{\rm lat},\qquad
               \|\phi\|_1\lesssim R^3,\quad \|E\|_\infty\lesssim R^{-4}.
$$
两项支在同侧同样有间隙的盒内，势 $\phi$ 也一样。则
$$
      \boxed{\quad
       \int A_\lambda
             \frac{B_\lambda(D,g)^2}{B_\lambda(F,F)}
                           \,d\omega(\lambda)\lesssim\eta_R^2 .
         \quad}                                                      \tag{2}
$$
零除零取零。为证，再用[实横场割缝](seamfield.md#平面副本与实高斯变量)在上述半整面分开两侧，记录记为 $\xi$。在有限偶周期盒取相对的两张半整面，内盒在同一侧。给定 $\xi$，将外半侧两窗积分记作 $M_\xi(f,g)$，反面反射回来的积分是同一个型。

两缝间的积分核非负。这是先固定横向坐标、展开平面角所得，净荷均为二。因而对每个 $\lambda$，$B_\lambda(D,g)$ 与 $B_\lambda(F,F)$ 是 $M_\xi(D,g)$ 与 $M_\xi(F,F)$ 对同一非负核的积分。用加权 Cauchy，再乘 $A_\lambda$ 积掉内盒缝，(2) 左端至多
$$
          \int M_\xi(\theta P,\theta Q)
                    \frac{M_\xi(D,g)^2}{M_\xi(F,F)}\,d\omega'(\xi).
                                                                    \tag{3}
$$
这里 $\omega'$ 包含一次全图配分的倒数。不等式可先在有限图作，按[盒缝热力学极限](../arrival/weight.md#测度及热力学极限)以及 Fatou 引理送极限；右侧稍后只用有限个物理矩的上极限。

省下标，置 $\widetilde P=R\theta P,\ \widetilde Q=R\theta Q$。在每个 $\theta P,\theta Q$ 的支持点作[正的调和平滑](edgeplane.md#正的格点平滑)，乘同一 $R$ 后得 $\widetilde P',\widetilde Q'$。取 $c_0$ 和平滑半径的比例常数充分小，使两枚平滑窗都逐点受 $C F$ 支配。令
$$
       E_P=M(\widetilde P-\widetilde P',F),\qquad
       E_Q=M(\widetilde Q-\widetilde Q',F).
$$
[单点与光滑窗的反射界](spread.md#结论)给
$$
                 \int(E_P^2+E_Q^2)\,d\omega'\lesssim R^2\eta_R^2 .
$$
[二荷锥](seamfield.md#每张缝的二荷锥)在 $M(\cdot,F)=0$ 的子空间半负定。将 $\widetilde P,\widetilde Q$ 各沿 $F$ 分解，再对剩下的负型用 Cauchy，并用 $M(\widetilde P,\widetilde P),M(\widetilde Q,\widetilde Q)\ge0$，得
$$
 R^2 M(\theta P,\theta Q)
    \le 2\frac{M(\widetilde P,F)M(\widetilde Q,F)}{M(F,F)}
    \lesssim M(F,F)+\frac{E_P^2+E_Q^2}{M(F,F)} .
$$
因 $|M(D,g)|\le C^2 M(F,F)$，(3) 只需再证
$$
                    \int M(D,g)^2\,d\omega'\lesssim R^2\eta_R^2 .
$$
这是两枚 $D/\sqrt R,g/\sqrt R$ 的反射平方乘 $R^2$。按[体积窗反射](../arrival/side.md#单枚点腿与体积腿的混合反射)的 (3)，四阶累积量付 $d_R$，纯二点项跨面，两枚 $L\phi/\sqrt R$ 付 $e_R^2$。误差 $E/\sqrt R$ 是普通窗另乘 $O(R^{-2})$。故得 (2)。

## 从大窗扫到内部小窗

取上述 $F$ 的定标支撑为任意固定开椭球
$$
           \mathcal B=\{x:y=T(x-o),\ |y|<1\},
$$
$T$ 为实可逆矩阵，椭球闭包与面有正间隙且 $(2a,0,0)$ 在其内部。可先固定定标面再在格点取最邻近的半整面。令 $d=1-|y|^2$，在椭球内取
$$
               f(x)=d^{-4} e^{-1/d},
$$
在外面延为零。若 $v$ 在椭球内定标小球 $B(b,\rho)$ 上至少为 $c' R^{-2}$，取非负光滑小窗 $g\le v$，支在此球内且在半球上至少为 $c'' R^{-2}$。

存在支在椭球闭包的光滑势使
$$
         D=R^{-2}\Delta_{\mathbb R^3}\psi(\cdot/R),\qquad
              |D|\le C F,\qquad  D\ge c_1 F-C_3 g .               \tag{4}
$$
具体取
$$
            \psi(x)=\exp(-1/d-\gamma|T(x-b)|^2)
$$
在外面延零。设 $y_b=T(b-o)$，$A_0=T T^{\mathsf T}$。在椭球内
$$
 \frac{\Delta\psi}{\psi}
    =4\left|A_0^{1/2}\left(\frac y{d^2}+\gamma(y-y_b)\right)\right|^2
               -\frac{2\operatorname{tr} A_0}{d^2}
               -\frac{8y^{\mathsf T} A_0 y}{d^3}
               -2\gamma\operatorname{tr} A_0 .
$$
在 $B(b,\rho/2)$ 之外取 $\gamma$ 充分大，右侧至少为 $c_2 d^{-4}$。确实在 $|y|>(1+|y_b|)/2$ 时可先用最小特征值下界去掉 $A_0^{1/2}$，内积 $y\cdot(y-y_b)>0$，平方项分别有 $d^{-4}$ 与 $\gamma^2$ 的正下界，足以吸收负项。余下紧集上 $d$ 有正下界且 $|y-y_b|$ 离零，$\gamma^2$ 项占优。全体椭球上模至多 $C d^{-4}$，即可取 (4) 的常数。由 Taylor 公式，$D$ 满足 (2) 的条件，取 $\phi=-\psi(\cdot/R)$ 即可。

对 (4) 的下界先与 $F$ 再与 $g$ 配对，有
$$
      c_1^2 B(F,F)\le C_3^2 B(g,g)
                           +c_1 B(D,F)+C_3 B(D,g) .
$$
在 $C_3^2 B(g,g)\le c_1^2 B(F,F)/2$ 上将两边平方再除以 $B(F,F)$。用 (2) 得到该事件上的 $\int A B(F,F)\lesssim\eta_R^2$。特别 (1) 对 $\operatorname{supp}u$ 的定标像在椭球内固定紧集的情形成立。

## 半空间内的覆盖

可以用一个椭球容纳结论中的整块紧集。先把 $C$ 放大到至少 $2c$，取 $a=3c/4$。让椭球的第一轴投影为 $(7c/8,2C)$，其余两根半轴取得充分大，中心在第一轴上。于是定标区域 $c\le x_1,\ |x|\le C$ 连同 $(2a,0,0)$ 都在椭球的固定内区，且整个椭球距反射面至少 $c/8$。这时 $u\le C_5 F$，$v$ 给出上一段所需的小窗。由逐项非负和 (4) 之后的事件估计即得 (1)。

若只比较各小窗自身与自己的配对，(1) 还允许经固定有限次改变轴方向。相邻带号方向不同且不相反时，在两半空间的交集取一枚正小窗作中介；相反时再经一条垂直轴。每一步都只需一个 (1)，由正部的次可加性即可合并。这个推论不直接控制分别支在相反方向的两枚腿的混配。
