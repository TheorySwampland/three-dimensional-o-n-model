# 横磁窗保留在远处时的接入位置

**研究推导，待复核。** 采用[近处磁探针](near.md)的三维最近邻球面、零场偶周期磁化率端点和周期热力学极限，固定有限 $N\ge3$，W 与可积二荷纪录。磁谱总质量及 $g_R/b_R$ 均可无界。加场 $tX_f$ 后抽一条普通源桥，$Y$ 轴无场，极限次序同该页。本页在磁核的局部幂次充分接近一时给出一项支撑结论。

## 正接入测度

以 $c_D$ 表 $Y$ 的各枚真实簇的正磁量，$b_D(dx)$ 表所选桥在 $X$ 外点簇中引起的与该簇的同点交量增加，$L$ 是所选桥时间。固定非负光滑紧支 $h$。取正测度
$$
       \nu_{t,h}(dx,dL)=
            \mathbb E_{\rm mark}\sum_D t\,b_D(dx)c_D(h)\,
                                           \delta_{L_{\rm 桥}}(dL).
$$
$\mathbb E_{\rm mark}$ 是未归一的[选桥实验](ghost.md#按一对源腿选出桥)。在位置紧区和占用的局部弱拓扑上，任取先格距、后大场的共同聚点 $\nu_h$。其位置边缘为 $\alpha p(x)(G*h)(x)\,dx$，由[端点加权 (1)](aggregate.md#全部源桥中每一条的增量)取常数即得。紧性也可由[单桥平方和](thin.md#结论)、磁窗高矩和参考占用边缘直接得到，注意 $Y$ 的磁量不使用被选路径，其平方和是给定开边后的符号二阶矩。

固定 $1<\rho_0<3/2$，以 $\beta=\beta(\rho_0,N)>0$ 表[局部小簇 (2)](local.md#结论)的幂。假设有一列 $r\downarrow0$ 满足
$$
    G(2^{-l}r)\le 2^{\rho_0 l}G(r)\quad(l\ge0),\qquad
              G(r)\le C r^{-1-\kappa},\qquad
    0\le\kappa<\min(1/4,\beta/4).
                                                                    \tag{1}
$$
则
$$
           \boxed{\qquad
              \nu_h\{(x,L):x\notin\operatorname{supp}L\}=0 .
                \qquad}                                            \tag{2}
$$
例如 $rG(r)=r^{-o(1)}$ 时可用任意固定 $\rho_0$ 的尾纪录。更一般对所有充分小的正常数 $\kappa$，若 $G(r)\lesssim r^{-1-\kappa}$ 于零附近，取 $\rho_0$ 固定并要求 $\kappa<\rho_0-1$ 即有合格列。这里不假设二荷余核已经消失。

## 一枚小磁簇留在远端的代价

先取 $w,h$ 为支撑有正距的非负光滑紧支窗，位置限在 $w$ 的支撑附近。以边长 $r$ 的立方胞覆盖，中心记为 $z$。每个胞取[局部单位](local.md#结论)，
$$
         g=G(r),\qquad
          v_{r,z}(x)=r^{-3}v((x-z)/r),
$$
沿用那里固定的 $Q,v$。把 $c_D(v_{r,z})\le\delta\sqrt g$ 称为在本胞偏小。对 $\nu_{t,h}$ 在每个胞中只数偏小的簇，再按 $w$ 积分，则有
$$
    \limsup_{t\to\infty}\limsup_R
     \mathbb E_{\rm mark}\sum_{\rm 胞}\sum_{D\ {\rm 偏小}}
      t\, b_D(w\mathbf1_{\rm 胞}) c_D(h)
                               \ \lesssim\ \delta^{\beta/2}\sqrt{r g}.
                                                                    \tag{3}
$$
为证，每胞将 $w\mathbf1_{\rm 胞}$ 用固定倍数的非负母窗 $u((x-z)/r)$ 放大，$u$ 光滑支在 $(-1,1)^3$。在未重权的整图记第 $i$ 条 $X$ 源桥的交量增量为 $b_D^i$。按选桥公式，计数因子为 $2/t$ 乘 $\sum_i b_D^i$。由[整张簇表的端点式](aggregate.md#全部源桥中每一条的增量)取 $a=1$，这份向量可换成 $\alpha c_D(p\,u((\cdot-z)/r))$，误差在二阶均值的 $\ell^2$ 范数下趋零。尽管在配对以前看了簇表选偏小的簇，代价仍至多为 $\sum_D c_D(h)^2$ 的均值开根。这里固定 $r,\delta$，总共只有有限个胞。

每枚偏小的全簇中，所有局部簇在该局部单位下都有 $c_C(v_{r,z})/\sqrt g\le\delta$。于是上式及正性给出的单胞上界，是常数乘
$$
         r^3\sqrt g\ \mathbb E_t\big[U_{r,z}Y(h)\big]+o(1),
   \qquad
         U_{r,z}=\frac1{\sqrt g}
              \sum_{C:\,c_C(v_{r,z})\le\delta\sqrt g}
                   \sigma_C c_C(r^{-3}u((\cdot-z)/r)).
$$
局部簇的号 $\sigma_C$ 取所属全簇的实际号。确实按全簇号平均，得到所有这些局部小簇与远端的同簇磁量乘积之和。由[同一全簇内先加后平方](local.md#结论)，$\mathbb E_t U_{r,z}^2\lesssim \delta^\beta$ 按格距上极限成立。

另一方面，$U_{r,z}$ 只需小盒 $z+rQ$ 内的真自旋和独立随机数。确实在给定自旋后重取盒内 FK 边只用这批自旋及逐边独立开边，局部簇号直接用真实自旋号。对该盒真自旋的 $Y(h)$ 预测有
$$
    \limsup_R
        \|\mathbb E_t[Y(h)\mid s_{z+rQ}]\|_2\lesssim_h \sqrt r .      \tag{4}
$$
这是[逐质量能量](energy.md#从六个外半空间得到同一族函数)的单盒结论，具体的截断见[整盒预测 (4)](weighted.md#用加权范数作六次反射)。这里六个外半空间上只须有相应的镜像平方上界，在 $tX_f$ 场中 $\bar Y$ 的镜像平方仍是原核，由[带场真面的说明](local.md#两份基础估计)得到。可全程用支在外半空间内的光滑窗，取极限后由跨面连续性在外半空间中恢复点端，再作六份表示的粘合。到根处的距离有正下界，Green 公式中 $G_q$ 及其梯度的平方积分一致有界，故也可对 $h$ 积分。常数与 $t$ 无关。结合 Cauchy，再按至多 $C_w r^{-3}$ 个胞求和，即证 (3)。

## 其余各簇在接入点附近有磁量

其余簇取 $c_D(h)\le M$，超出部分对 $\nu_{t,h}(w)$ 的贡献在两次上极限后至多 $C_{h,w}/M$。确实用[单桥交量平方和](thin.md#结论)及
$$
     \sum_{c_D(h)>M}c_D(h)^2\le M^{-2}
                                  \big(\sum_D c_D(h)^2\big)^2
$$
即可，右式的固定阶上界由磁矩给出。

取 $0\le H(L)\le1$ 连续。令 $\eta$ 为非负光滑紧支母窗，在半径十的球上至少为 $\|v\|_\infty$。对一枚非偏小簇和胞中任一点 $x$，
$$
              c_D\big(r^{-3}\eta((\cdot-x)/r)\big)>\delta\sqrt g .
$$
于是对其余各簇按 $H(L)$ 加权的 $\nu_{t,h}(w)$，由非负性，其贡献至多为
$$
                         \frac M{\delta\sqrt g}\, I_t(H,P_r),
              \qquad P_r(x,y)=w(x)r^{-3}\eta((y-x)/r)
$$
其中 $I_t$ 是[近处磁探针](near.md#两位置的测试)。取非负光滑紧支窗 $l$，在 $\operatorname{supp}w$ 的邻域严格正。取 $H(L)=e^{-a L(l)}$，则 (3) 及[近处误差 (4)](near.md#磁探针缩向接入点)给
$$
 \begin{aligned}
    \int w(x)e^{-aL(l)}\,d\nu_h
       \le C\left(\delta^{\beta/2}\sqrt{rg}+M^{-1}\right)
            +\frac M{\delta\sqrt g}
                    \left[I_*(H,P_r)+C(rg)^{3/2}\sqrt{\log(2/r)}\right].
 \end{aligned}
$$
固定 $r$ 后送 $a\to\infty$，$I_*$ 项趋零，因为其积分自带一枚 $dL(x)$。取 $\delta=r^{1/4}$，由 (1)，右边第一项中的幂次为 $O(r^{\beta/8-\kappa/2})$，末项至多为 $C M r^{1/4-\kappa}\sqrt{\log(2/r)}$。沿给定半径送 $r\to0$，再送 $M\to\infty$，即得 $\nu_h$ 在 $\{w(x)>0,\ L(l)=0\}$ 上为零。

最后可先把 $(x,y)$ 两坐标限制在任意两份闭包有正距的有理开盒，对各自的非负罩窗用上述论证。位置与远端联合的无占用筛选前边缘为 $\alpha p(x)G(x-y)\,dxdy$，由开头的乘积窗计算即得。此边缘在对角没有质量，故任意 $h$ 也有 (2)。这里只得到闭支撑，未把 $\nu_h$ 本身替换成参考桥时间的显式乘积。
