# 同号的削弱块交量也只见活跃区间的两端

**研究推导，待复核。** 采用[活跃区间](span.md#结论)与[两秩端点](interval.md#结论)的全部假设和记号，特别为三维最近邻球面、固定有限 $N\ge3$、W、纯牛顿可积二荷纪录。只对一枚均匀截点秩 $t$ 补抽[步列与削弱 FK](../arrival/attachment.md#逐块补开)，保留原来的中间态符号。此处不用实际同号开边 $O$。

## 结论

$F$ 表削弱 FK，$\omega$ 为选中原块 $C$ 的表。两者采用先从 $F$ 出发接入步列、在其余边以参数 $1-e^{-\delta_e}$ 另补开得到 $\omega$ 的耦合。给定所有开边表、步列、削弱量及绝对值，$F$ 各块的符号独立公平。可在这之后按[截点符号](../plateau/permutation.md#一个次序的每个截点)补抽全序，或反过来先取全序、截点和截点符号，按条件律补入其余资料。前一种抽样**没有**在取公平号以前给出秩 $t$。

对 $F$ 块 $D\subset C$，以完整绝对值记其空间和秩磁测度为 $M_D(dy,da)$，符号为 $\sigma_D$。平滑母窗 $\eta$ 可取对称、光滑、非负、积分为一，支在半径二的球，在单位球有正下界。设
$$
 \begin{aligned}
    m_{D,l}(z,da)&=\int\eta_l(z-y)M_D(dy,da),\\
    J_l^{pq}(dz,da,db)&=\tfrac12
        \sum_{\substack{D\ne E,\ D,E\subset C\\
                        \sigma_D=p,\ \sigma_E=q}}
                     m_{D,l}(z,da)m_{E,l}(z,db)\,dz
                       \qquad(p,q\in\{+,-\}).
 \end{aligned}
$$
先在格点如此定义，取所有二进 $l$ 的共同极限。固定 $l$ 下有总块磁测度的平滑平方上界，故可保留这些局部紧支读数。截点所在单格的质量在极限为零。记 $a_+(z)=A(z),\,a_-(z)=B(z)$。有
$$
  \boxed{\qquad
       \frac1n\sum_{j=1}^n J_{2^{-j}}^{pq}(dz,da,db)
          \longrightarrow
       \frac14 L_t(dz)\,\delta_{a_p(z)}(da)\,\delta_{a_q(z)}(db).
         \qquad}                                                    \tag{1}
$$
收敛对 $U\times[0,1]^2$ 上每个连续紧支测试于 $L^1$ 成立。特别对 $p=q$，交量所见的两枚秩相同，且位于活跃区间的相应一端。此结论限于两枚**不同**的削弱块。

## 空间边缘与局部逼近

记 $J_l=\sum_{p,q}J_l^{pq}$ 并在不涉及秩时只写空间投影。它正是[行平方和 (1)](../arrival/row.md#结论)的 $J^\omega$，因为全部新接入只发生在选中块。按该式和条件独立符号，对每个光滑紧支 $h$，
$$
            J_l(h)\longrightarrow L_t(h),\qquad
            J_l^{pq}(h)\longrightarrow \tfrac14 L_t(h)
                                    \qquad\text{于 }L^1 .           \tag{2}
$$
确实给定抽号以前的资料，第二量的条件均值是第一量的四分之一，条件方差由共用一个块的项上控，至多 $4\sum_D J_D^\omega(l,h_0)^2$，$h_0$ 是 $|h|$ 的非负光滑包络。各式先在格点用，再取迭代极限。

以下 $K\Subset U$ 为紧区，$R=2^{-j},\ l=eR$，$e\in(0,1/2)$ 取二进数。记
$$
         d\mathcal W=\mathbf1_{\{z\in K\}}L_t(dz)\,d\Pr,\qquad
         v_{j,z}(y)=R^{-2}v((y-z)/R).
$$
这里 $d\Pr$ 已含均匀截点及所有补抽资料。对于 $Z_l=J_l$ 或 $H_l(t)$，每个固定光滑紧支 $v$ 满足
$$
  \limsup_{n\to\infty}\frac1n\sum_{j=1}^n
      \int |(Z_{eR}-L_t)(v_{j,z})|\,d\mathcal W
                              \le C_{v,K}\sqrt{e\log(2/e)} .         \tag{3}
$$
只从充分晚的 $j$ 开始以免碰到 $U$ 外。

对于 $H$，给定原块磁测度、次序及截点，在块外符号上作条件平均，
$$
        H_l(t)=\mathbb E\!\left[
          \tfrac12(P_l(Y^+)+P_l(Y^-))-P_l(Y_t)\ \middle|\
                      \mu,M,t\right] .
$$
用 $P$ 代替 $P_l$ 时方括号就是 $L_t$，且 $L_t|_U$ 由条件资料给出。见[局部加权替换 (5)](interval.md#用随机带权窗覆盖共同部)。对于 $J$，用 $\omega$ 独立重新抽符号所得场 $\Psi$ 和 $F$ 实际符号所得场 $Y_t$，则
$$
        J_l=\mathbb E[P_l(\Psi)-P_l(Y_t)\mid\mathcal D].
$$
$\mathcal D$ 可取抽取两份符号以前的 $J_l$ 空间读数及[步列可读占用 (3)](../arrival/exposure.md#三维占用)，后者的极限就是 $L_t$。这里也只在 $U$ 上使用。此条件等式先在格点乘这些资料的有界连续测试后取极限，用[局部平方和 (2)](../arrival/row.md#局部平方和)和矩界，再以可数读数延拓。没有给出带秩的 $J_l$ 或 $t$。用 $P$ 代替 $P_l$ 时两场差也为 $L_t$。

于是两种情形都可用条件 Jensen 后对 $z\in K$ 取整个平均的上确界，用 $L_t(K)$ 的二阶矩和[任意中心的平方逼近 (2)](../arrival/germ.md#所有中心的平方逼近)，即得 (3)。确定中心等式可先用可数稠密中心，再按平滑测试的连续性延拓。

## 占用中心附近两种符号都有磁质量

任给 $\epsilon>0$，可取 $D<\infty$ 充分大、$k>0$ 充分小，使下列条件的失败集 $E_j^c$ 满足
$$
 \begin{gathered}
    R^{-2}L_t(B(z,5R))\le D,\qquad
    R^{-5/2}\mu(B(z,5R))\le D,\\
   R^{-5/2}\min\{\mu_{\le t}(B(z,R)),\mu_{>t}(B(z,R))\}\ge k,\\
     \limsup_n\frac1n\sum_{j=1}^n \mathcal W(E_j^c)<\epsilon .
                                                                    \tag{4}
 \end{gathered}
$$
第一项有一致二阶矩，且 $R^{-2}L_t(B(z,R/8))$ 在 $\mathcal W$ 下的下尾随阈值趋零而一致小，见[内部时间的大小球估计](interval.md#撤去覆盖权)。第二项在 $j$ 上平均有二阶矩上界，见[全中心的磁质量界](interval.md#一个按共同部取中心的比较)。因此先取 $D$ 并保证除去小量后 $R^{-2}L_t(B(z,R/8))\ge\rho>0$。

取 $0\le v\le1$ 支于半径 $1/4$ 球而在半径 $1/8$ 球为一，用 (3) 取固定充分小 $e_0$，除去小量后有
$$
 \frac{\rho}2\le H_{e_0R}(t)(v_{j,z})
       \le C e_0^{-3}R^{-5}
                 \mu_{\le t}(B(z,R))\mu_{>t}(B(z,R)).
$$
第二个不等式只用一份核的高度及另一份核的积分。结合第二项上界得 (4)。

## 覆盖交量

取光滑 $0\le\chi\le1$ 支在单位球，在半径一半的球上为一。以下 $h\ge0$ 光滑，支撑在 $K$ 内部。给 $\delta>0$，定义
$$
 \begin{aligned}
      W_R(y)&=R^{-2}\int\chi((y-z)/R)L_t(dz),\\
      b_R(y)&=\frac{R^{-2}\int_{E_j}\chi((y-z)/R)L_t(dz)}
                              {\delta+W_R(y)} .
 \end{aligned}
$$
分子只用 $K$ 中的好中心。对任意 $\zeta>0$，可选择固定 $\delta,D,k,e$ 使
$$
    0\le b_R\le1,\qquad
    \limsup_n\frac1n\sum_{j=1}^n
                  \mathbb E J_{eR}(h(1-b_R))\le\zeta .               \tag{5}
$$

先在 $L_t$ 下用 $W_R/(\delta+W_R)$。令 $\delta$ 足够小，按上述下尾估计只损失任意小的量。再删去坏中心，损失至多
$$
   \frac{\|h\|_\infty}{\delta}\int_{E_j^c}
             R^{-2}L_t(B(z,5R))\,d\mathcal W
$$
的平均，先用 Cauchy 和 (4) 取 $D,k$ 即可。最后用 (3) 把 $L_t(h b_R)$ 换成 $J_{eR}(h b_R)$。具体将中心积分置于外层后，单位窗为
$$
                \frac{\chi(v)h(z+Rv)}{\delta+W_R(z+Rv)} .
$$
在 $E_j$ 上它有一致的一阶界，因而能用有限份固定光滑窗上下夹住，间隙不超过任意小常数乘支在半径二球的固定包络。上下测试的差只须在 $L_t$ 上支付，单位下由 $D$ 控制。有限份固定测试的误差用 (3) 的绝对值界，令 $e$ 充分小即可。这里好中心可依赖全部符号。再由 (2) 的总量收敛得 (5)。

## 用异号交量上控一枚秩

把 $q$ 加和并略去第二枚秩，记所得边缘为 $J_l^{p\bullet}(dy,da)$。写 $M^+(dy,da)=\mathbf1_{\{a\le t\}}M(dy,da)$，$M^-(dy,da)=\mathbf1_{\{a>t\}}M(dy,da)$，用下标 $l$ 表空间卷积。有限图不等式给
$$
       J_l^{+\bullet}(dy,da)
                           \le\tfrac12 M_l^+(y,da)\mu_l(y)\,dy .
$$
在极限中两段在紧区没有秩原子，故可直接保留此界。若 $b_R(y)>0$，在距 $y$ 不超过 $R$ 处有一个好中心。因此
$$
   \mu_{eR}(y)\le C e^{-3}D R^{-1/2},\qquad
   (\eta_{4R}*\mu_{>t})(y)\ge c k R^{-1/2},\qquad
   M_{eR}^+(y,da)\le C e^{-3}M_{4R}^+(y,da).
$$
后两式用母窗在单位球有正下界。于是
$$
  b_R(y) J_{eR}^{+\bullet}(dy,da)
     \le C e^{-6}D k^{-1}
              M_{4R}^+(y,da)(\eta_{4R}*\mu_{>t})(y)\,dy .            \tag{6}
$$
负号时以相反的两段互换。

为说明如何对极限保留此式，把不含补抽资料的基本样本 $\xi$、均匀秩 $t$、位置 $y$ 和第一枚秩 $a$ 一起取期望测度，乘 $h(y)$。$\xi$ 只须包含 $\mu,M$ 和占用曲线的可数读数，在相应的可分完备测度或函数空间中编码。均匀秩在基本样本给出后仍均匀。左侧去掉 $b_R$ 后的期望测度有紧性，因总量有统一二阶矩。任一其 Cesàro 聚点 $\pi$，由 (5)、(6) 有
$$
      \pi\le C_\zeta\,h(y)L_t(dy)
                        \delta_{A(y)}(da)\,dt\,d\Pr(\xi)+\pi_\zeta,
                   \qquad \|\pi_\zeta\|\le\zeta .                    \tag{7}
$$
确实右侧的乘积只涉及 $\xi,t$。在 $dt$ 下它就是[两秩交量 (2)](interval.md#结论)中 $Q_{4R}$ 的第一秩边缘的一半。对基本样本乘任意有界连续函数后仍收敛，由该式的 $L^1$ 结论和紧性可取联合测试。固定 $e$ 时，把 $eR$ 换回 $R$ 不改变 Cesàro 聚点。漏出的误差测度由 (5) 和紧性沿同一子列再取弱极限即可。

让 $\zeta\downarrow0$，得 $\pi$ 集中在 $a=A(y)$ 的可测图上。负号边缘同理集中在 $a=B(y)$。第二枚秩也一样。故对每种符号的联合期望测度，极限由空间边缘 (2) 唯一确定。最后在 (2) 的极限测度下以有界连续函数在 $L^1$ 中逼近 $A(y),B(y)$，函数可依赖 $\xi,y$。对任一固定逼近，联合期望测度收敛控制相应两秩的绝对误差。将两秩都换成逼近后，只余 (2) 和依赖样本的连续位置测试，由可分性、总量一致可积性及 (2) 先对可数稠密窗取子列即可。撤去逼近得 (1)。
