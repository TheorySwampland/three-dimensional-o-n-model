# 四次对数中两项可按实际轴值计费

**研究推导，待复核。** 在[四次对数下界](loss.md)的全部适用范围内，记
$$
       g_j=\mathbb E[z_0\bar z_{je_1}],\qquad
          J_R=1+\sum_{j=1}^R g_j,\qquad
          H_R=1+\sum_{j=1}^R j b_j^2 .
$$
则对同样的磁窗
$$
      \boxed{\qquad
         1-\mathbb E X_f^4/3
             \ \gtrsim\ \frac{(R b_R)^3}
                     {J_R H_R\log^2(2R)} .
          \qquad}                                                    \tag{1}
$$
常数同该页。$J_R,H_R$ 各至多 $C\log(2R)$。例如若 $R b_R\to0$ 在全列成立，则 $H_R=o(\log R)$。以下保留普通预测的实际轴值，并在倾斜下仍只按零场二荷核支付面内行和。

## 单点预测的求和

记 $U_l$ 为[单点界](point.md)的真实过去预测，$U_0=q_0$。对 $m\ge1$ 令
$$
                 B(m)=1+\sum_{j=1}^{m} j^2 g_j^2 .
$$
对任意 $p\ge2$ 有
$$
           \sum_{l=0}^R\|U_l\|_p\le C p^2 J_R .                    \tag{2}
$$

先证 $l\ge C_0 p$ 时有
$$
        \|U_l\|_p\le C p\sqrt{B(m)/m^3},\qquad m=\lfloor l/p\rfloor .
$$
使用[消矩权](point.md#每一份平均)的相同构造，令 $d=\lceil4p\rceil,\ v=\lfloor h/d\rfloor$。对 $h\ge2d$，普通二点平方核在半径 $v$ 内的行和至多 $CB(v)$，在其外的二范数至多 $C v^{3/2}g_v^2\le C v^{-3/2} B(v)$，由[轴值远处幂次和](../../../continuity/prediction.md#逐点的尺度比较)。后一个不等式还用 $g$ 不增。以这两项代替原 Young 估计里的 $C v,C v^{-1/2}$，得到
$$
         \|T_h\|_{2p}\le C p\sqrt{B(v)/v^3}
              \le C p(l/h)^{3/2}\sqrt{B(m)/m^3}.
$$
$h<2d$ 时用点质量，同一上界成立。二阶消矩误差中的轴值 $g_{\lfloor l/16\rfloor}$ 至多 $C\sqrt{B(m)/m^3}$，因为 $\lfloor l/16\rfloor\gtrsim m$。故[同一二进插值](point.md#从平均到中心)仍然可和，给出上式。

$l<C_0 p$ 时只用有界性。按二进的 $v\le R$ 分组 $v\le l/p<2v$，每组 $O(pv)$ 个位置，$B(2v)\le C B(v)$。又
$$
   \sum_{v\le R\ \text{二进}}\sqrt{B(v)/v}
       \lesssim 1+\sum_{v\le R\ \text{二进}}
                  \sum_{u\le v\ \text{二进}}
                       (u/v)^{1/2}u g_u
       \lesssim J_R ,
$$
在 $B(v)$ 中逐壳用轴值单调再对平方根用三角不等式即可。这就证明 (2)。

## 倾斜后的面内行和

对[倾斜](bounded.md)中的 $C_{ij}(0)$，在距磁窗至少 $cR$ 的同一格面中，有
$$
                \sum_j C_{ij}(0)\lesssim H_R ,
                                                                    \tag{3}
$$
只在观测盒内求和。倾斜保持 $\mathbb E_\nu q_i=0$，因此只需控制
$\operatorname{Cov}_\mu(q_iq_j,AB/Z)$。若 $r=|i-j|\ge1$，此项的模至多
$$
                     C(r/R)^{1/2}r^{-2}.                            \tag{4}
$$
在 $r\ll R$ 时，对 $q_i q_j-\mathbb E q_i q_j$ 的六个距离 $4r$ 的反射范数，均可用 $C/r^2$。反射平方含四个互距至少 $r$ 的无迹张量，按[混色四圈的比较](pair.md#点对选择)归到同平面实二荷。用[分离多点 (1)](../../twoplane/envelope.md#分离多点)，这里包络指数取二，因 $b_s\le C/s$，每个标签付 $C/r$。再按[跨空带的预测](../../../continuity/prediction.md#结论)传到相隔 $c'R$ 的中分面得到 $(r/R)^{1/2}$ 的增益，另一侧用 $AB/Z$ 的二阶矩。$r\asymp R$ 时直接在中分面用相同四点上界即可。这个证明没有使用 $1+\eta$ 纪录。

将 (4) 按二维壳求和只付常数。原图 $\mathbb E_\mu q_iq_j$ 按二荷轴值求和至多 $CH_R$，同点直接有界，即得 (3)。

## 代回逐面读取

沿用[原实验](loss.md#只读一侧)，$a\asymp b_R,\ \Lambda=\log(2/a)$。对正密度取 $p=3+\Lambda$，按倾斜的 Cauchy 与 $|P-P'|\le1$，其 $p$ 阶范数至多 $C\|U_l\|_{2p}$。与一次均值 $c_i^P(0)$ 插值，因 $c_i^P(0)\ge c a$ 且 $\|U_l\|_{2p}$ 有绝对上界，二阶矩至多 $C c_i^P(0)\|U_l\|_{2p}$。故鞅二次矩至多 $C T c_i^P(0)\Lambda^2 J_R$。逆速率均值的总费用由 (3) 改成 $C T R^3 H_R$，漂移不变。选 $T=c a/(\Lambda^2 J_R)$ 得 (1) 于[同侧两端的盒磁窗](../front.md#逐面测量)，转到原测试时只需 $J,H$ 单调且固定倍数下增大至多固定倍。此证明仍允许 $J_R,H_R$ 同时发散。
