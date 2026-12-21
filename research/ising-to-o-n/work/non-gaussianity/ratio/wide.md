# 宽二荷合格列的停止后体积界

**研究稿，待复核。** 沿用[普通单臂的相对损失](arm.md)的三维临界自由 XY。取一列二进半径 $R\to\infty$ 满足
$$
          b_r\le C_0(R/r)^\rho b_R\quad (1\le r\le R),\qquad
                            3/2<\rho<3 .
                                                                    \tag{1}
$$
另设对某个 $0<\chi<1$ 有
$$
          \min_{1\le h\le s} t_h\le C_1 q_R (R/s)^\chi
                              \qquad (1\le s\le R).                  \tag{2}
$$
在 W 下，若 $\rho<14/5$，则 (2) 由[本地腿 (6)](arm.md#寻找一条可用的本地腿)自动成立。不要求其余半径合格，不要求排除纯接触子列。

## 结论

在 (1)–(2) 下，[任意停时的体积界 (2)](volume.md#结论)成立，允许另选更小的固定 $\gamma>0$。若另有 W，且归一的磁极限在零点附近有 $G(t)\lesssim t^{-\sigma}$，某个 $\sigma<2$，则[普通两端无起点快离 (1)](../clock/start.md)成立。特别包括单一有质量或无质量核。这里磁极限的条件只在最后的起点推论才使用。

## 变更本地腿

固定 $cR\le |a-t|\le CR$ 及观测区域 $a+Q_{\lfloor C'R\rfloor}$。给定整数 $s,l$，有 $1\le s\ll l\le cR/2$，$l$ 也不超过 $R$。记 $D=R/l$，用 (2) 选择 $1\le h\le s$。在[多偶极的证明](dipole.md)中改用
$$
   v_i=x_i+he_1,\qquad M=g_h,\qquad
   Q=q_R(R/s)^\chi,\qquad A=g_R D^{2\rho}.
$$
取 $s/R$ 充分小，并要求
$$
                      (s/R)D^{2\rho}\le c_m                         \tag{3}
$$
其中 $c_m$ 充分小。由[逐点尺度比较](../../continuity/prediction.md#逐点的尺度比较)即有 $A/M\lesssim c_m$。原结论仍要求点集距前缀和盒外至少 $C_2s$，故未削弱小盒给 $F_{x_i v_i}\gtrsim M$。

下列跨中心上界在全格使用。若 $l/100\le|z|\le C''R$，由[宽合格壳比较和普通臂上界](../../embedding/association/residence-power.md#结论)，
$$
             g_R\lesssim G(z)\lesssim g_R D^\rho,\qquad
          P(z)+\sqrt{K(z)}\lesssim b_R D^\rho .
$$
对两根跨中心腿的三点，用[单臂三角式 (3)](../../embedding/association/three-shell.md#不同根的一次损失)，到二荷位置的位移分别为 $z,w$ 时
$$
              H\le P(z)G(w)+P(w)G(z)\lesssim Q A^2.
$$
一根本地腿的情形该上界变为
$$
        C\big(t_h M g_R+M b_R\big)D^\rho\lesssim Q M g_R D^\rho .
$$
在[多偶极 (2)](dipole.md#近腿及跨中心的界)的六点反射中，反射中心距 $d\asymp |x_i-x_j|/2$。关于一侧的反射范数平方至多
$$
    \frac{b_d^2}{g_d}(g_d g_{d-2h}+M^2)
                   +\frac{H_{v_i,\vartheta x_i}(x_i)^2}{g_d}
            \lesssim Q^2 M^2 g_R D^{2\rho}= Q^2 M^2 A .
$$
这里用 $g_d\gtrsim g_R$ 及刚才的一本地腿界，允许固定几何常数。这避免了对宽指数直接引用短移。另一端相同。因此[背景归纳与活动端求和](dipole.md#交换时让活动端始终留在主表)的全部输入成立，只要 (3) 充分小。得到同一结论
$$
 \int\sum_{x_1,\ldots,x_m\in\mathcal D}'
       C\left(t-u+\sum_i2\epsilon_i x_i\right)d\nu_a
       \lesssim_m Q^m A^{m+1}N^2 n^{m-2} .                          \tag{4}
$$
不要求点集远离前缀时可改用 $Q=1$。由 (2) 在 $s=1$ 给出 $1/q_R\lesssim R^\chi$。

## 先去掉端点邻域再分层

固定大偶数 $m$。照[时间分格](volume.md#格点准备)，奇阶 $p>m$ 选至 $\sigma_*=(3-\rho)p-3-\rho>0$。那一步在全部 $\rho<3$ 使用[行和 (1)](../../embedding/association/harmonic-row.md#结论)。故在 $m$ 阶时间矩中丢掉标记间距或与端点的距离小于 $l$ 的部分，代价至多 $C_m (l/R)^{\sigma_*/p}$。余下只须估计距端点均至少 $l$ 的集合。

取 $1/R\le d\ll1$，$l=\lfloor R d^\theta\rfloor$，$0<\theta<1$ 固定且充分小。对距前缀至多 $2dR$ 且距两端均至少 $l$ 的点，按[小盒命中 (1)](../transport/box.md)有
$$
       \mathbb E\,\#\{\text{这些点}\}\lesssim R^3 d D^{1+\rho}.
$$
对每个中心用距离下界 $l$ 即可。若另给随机集 $B$ 满足 $\mathbb E|B|\lesssim R^3 d$，同样的上界也足够。取
$$
        \zeta=(1+\chi)/2,\qquad
        \theta<\min\{(1-\zeta)/(1+\rho),\,(\zeta-\chi)/(4\rho),\,
                      1/(4\rho)\}.
$$
舍去这些集合大小超过 $R^3 d^\zeta$ 的样本，按总时间矩，一阶代价为 $O(d^{(1-\zeta-\theta(1+\rho))/2})$。

对于距前缀至少 $dR$ 的余点，取 $s=\lfloor c_*d R\rfloor$，$c_*$ 足够小。当 $dR$ 足够大时有 $s\ge1$，$d$ 充分小时有 (3)。在[全部切口留在链上的上界](volume.md#体积与空隙的付费)中用 (4)，除以 $G(a-t)m_R^m$，其中 $m_R=R^3b_R$。分离项至多
$$
      C_m d^{\zeta(m-2)-\chi m-2\rho\theta(m+1)} .
$$
当 $dR$ 有界时无需前缀距离，$Q=1$ 及 $1/q_R\lesssim R^\chi$ 保持此界。选 $m$ 充分大使指数为正。加回碰撞和近端点误差再取 $m$ 次根，一阶代价为 $O(d^\gamma)$，某个 $\gamma>0$。

按 $[dR,2dR)$ 求和时，每层可各自用其 $l$ 去掉端点附近的时间。幂次误差均可和，故不必有整个邻域体积的 $O(d)$ 估计。这给出距前缀至多 $r$ 的结论，再以 $d=\max\{1/R,\mathbb E|B|/R^3\}$ 分内外两部分即得任意随机集合的版本。

## 起点推论

若磁极限满足文首的附加条件，由[宽指数的磁链](../branch/range.md)仍有 $H=G$ 的完整时间矩公式。于[起点换窗](../clock/exit.md)中选小窗时，将其格点指数 $\rho$ 换成**极限**的 $\sigma$，选 $\sigma<\rho'<2$，允许先将 $\sigma$ 提到 $3/2$ 以上。该处只在连续核取此幂。对固定的分离位置，全部格点输入仍是宽合格性下的分离核收敛、普通桥删链后磁二点的损失趋零及格点时钟高矩，分别见[分离解析图](../../embedding/association/harmonic-array.md#解析图)、[删链](../branch/erasure.md)及上节。由本页的体积界去掉低响应点，再用[端点的连续移动](../clock/start.md#端点的连续移动)，得到无起点快离。

这仍要求在**同一列**完成 (1) 及磁极限检验。即使每次选出的核都是单一正质量，单凭上述无快离还没有排除该谱。
