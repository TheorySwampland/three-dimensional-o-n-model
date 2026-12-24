# 两色开边运动的累计速度

**研究推导，待复核。** 三维最近邻单位球面、零场、固定有限 $N\ge3$，取[偶周期磁化率阈值](../../continuity/endpoint.md)，W 和[可积牛顿纪录](../plateau/selector.md)。在[开边过程](rotation.md)中选两个非零非负光滑紧支磁窗 $f,g$，格点系数分别为 $f(i/R)/(R^3\sqrt{g_R}),g(i/R)/(R^3\sqrt{g_R})$。$X,Y$ 两轴的绝对值及开边随该过程变化。保留一根第三色 $Z$ 的**真实有号自旋**，始终不改。记 $m_R=R^3 b_R$，用原律启动。

## 正量的交换

采用[两轴的团簇质量和交量](sign.md#两轴的独立符号)，设
$$
      \Gamma_{R,t}(h)
         =\sum_{C,D} u_C(f)v_D(g)L_{CD}(h)
         =\frac1{m_R}\sum_i h(i/R)x_i y_i b_i .
$$
后一式的 $b_i=u_{C_i}(f)v_{D_i}(g)$ 是角速度。任一充分小的固定 $T>0$，在 $[0,T]$ 上取热力学和格距共同极限，$dt\,\Gamma_{R,t}$ 紧，每个极限可以写成 $dt\,\Gamma_t(dx)$，$\Gamma_t$ 为正 Radon 测度。每个 $0\le s\le t\le T$ 记
$$
                      M_{s,t}=\int_s^t\Gamma_a\,da.
$$
有连续版本的单轴平方场 $P_X(t),P_Y(t)$，使几乎处处同时有
$$
      \boxed{\quad M_{s,t}=\alpha(P_X(t)-P_X(s))
                         =\alpha(P_Y(s)-P_Y(t)).\quad}               \tag{1}
$$

每个时刻的两份场的联合律，关于独立牛顿场的 $\tfrac12{:X^2:},\tfrac12{:Y^2:}$ 的联合律有一致四次密度矩。对固定非零非负光滑紧支 $h$ 有
$$
                   c_h(t-s)\le\mathbb E M_{s,t}(h)\le C_h(t-s).
                                                                    \tag{2}
$$
取非负光滑紧支对称近似单位 $\eta_l$，母窗在原点附近严格正。则对任一紧盒 $K$，
$$
 \boxed{\quad
    \lim_{n\to\infty}\frac1n\sum_{j=1}^n
             2^{-j}\mathbb E\int_K (\eta_{2^{-j}}*M_{0,T})^2=0 .
       \quad}                                                       \tag{3}
$$
这是一条排除交量长时保留的必要条件。目前未从有限图的开边运动取得相反结论。

## 固定第三色

在原图时刻零，给定过程状态后补上两色独立块符号，令
$$
      T_R(h)=\frac1{m_R}\sum_i h(i/R) X_iY_i,\qquad H=X(f)Y(g).
$$
则 $\Gamma_{R,0}(h)=\widehat{T_R(h)H}$，帽号表示只平均块符号。磁窗和张量的所有固定阶矩有界。由 Jensen 及[密度上界](rotation.md#密度及能量)，$\Gamma_{R,t}(h)$ 也有一致固定阶矩。其零时刻均值趋于
$\alpha\int h(G*f)(G*g)>0$。由[反密度界 (7)](rotation.md#密度及能量)，零时刻一份概率有正下界的事件在所有 $t$ 仍有正概率下界，故均值下界保留。联合测度的紧性和时间分解照[振幅流的取极限](../skew/flow.md#测度取极限)，并给出 (2)。

在格点上记
$$
     D_{XZ,R}(t;h)=\frac1{2m_R}\sum_i h(i/R)(X_i(t)^2-Z_i^2).
$$
$D_{XZ,R}$ 的增量恰是 $\Gamma_{R,t}$ 的积分，$D_{YZ,R}$ 的增量恰为相反数。时刻零有[无余项的张量极限](../frequency/residual.md#等式)，
$$
     D_{XZ}(0)=\alpha(P_X(0)-P_Z),\qquad
     D_{YZ}(0)=\alpha(P_Y(0)-P_Z).
$$
把 $Z$ 的全部固定磁窗一起取极限，$P_Z$ 是该磁场的 Wick 平方除以二。只凭 $D_{XZ}$ 和 $D_{YZ}$ 本身是两个差，但是第三色固定，故在全过程定义
$$
       P_X(t)=P_Z+D_{XZ}(t)/\alpha,\qquad
       P_Y(t)=P_Z+D_{YZ}(t)/\alpha .
$$
这给出 (1)。对每个固定时刻，两个差和第三色磁场的联合律由 (2) 所引的密度界控制，四次密度矩用连续柱测试的对偶形式传至极限。再作上述可测恢复，得到两份平方的边缘控制。该论证不要求额外确定一个随时间变化的标量场。

## 速度的空间矩

任意固定整数 $p\ge2$，$0<l\le1$，有
$$
        \mathbb E\int_s^t\int_K (\eta_l*\Gamma_a)^p\,dx\,da
                       \lesssim_{K,p}(t-s)l^{1-p}.                  \tag{4}
$$

照[奇数枚张量 (8)](../skew/flow.md#正性与奇数枚张量)，只改条件和两份磁窗。固定中心，写 $D=T_R(\eta_{l,x})$。条件于状态，任意块符号的单项式期望为零或一，两个单项式的协方差非负。故实际自旋的非负系数多项式在这两色上也有该性质。由条件 Hölder，
$$
          (\widehat{DH})^p\le \widehat{DH}
                          \sqrt{\widehat{D^{2p-2}}\ \widehat{H^{2p-2}}}.
$$
令 $U=X(f+g)$，有 $J\le\widehat{U^2}$。将 $\exp(T\widehat{U^2})$ 展开，合并条件矩，得
$$
      \mathbb E_\mu[L_a(\widehat{DH})^p]
      \le\big(\mathbb E_\mu[D^{2p-1}H e^{TU^2}]
                 \ \mathbb E_\mu[DH^{2p-1} e^{TU^2}]\big)^{1/2}.
$$
先对固定 $l$ 代入联合极限。在第一项，$2p-1$ 枚张量的每个颜色至少有一根腿必须接外窗。内部最多 $2p-2$ 根牛顿核，同色组成匹配，故为 $O_{K,p}(l^{2-2p})$。倾斜只加有界秩一核。第二项为 $O_{K,p}(1)$。先取固定 $l$ 积分，按弱收敛的下半连续性即得 (4)。

用 $p=2$ 和时间 Cauchy 得[临界二阶能量 (7)](../plateau/energy.md#磁-wick-平方只需二次界)。对 (1) 的 $P_X(t)$ 使用该文结论，在略大盒放入光滑正截断，即给 (3)。
