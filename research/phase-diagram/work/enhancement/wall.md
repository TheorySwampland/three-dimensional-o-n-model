# 等比例自由盒中活动磁腿的端点分解

研究推导，待复核。取[四分量真实无序带 (A)](interior.md#结论)，固定几乎处处的 $q$。记 $G=G_q,\ g=g_q,\lambda=\lambda_q,\ u_R=R^{-3}\sum_{Q_R}G$。以下每份几何均为**预给的确定序列**，可同时取可数族，每一档的所有平移使用相同常数。$R$ 取二进。

给定两只格点窗 $U,V$，各含 $\asymp R^3$ 个格点，均在 $Q_{C_0R}$ 内，彼此距离至少 $c_0R$。令 $D=Q_{\lceil M R\rceil}$，$M$ 为足够大的固定数。写 $A_D^a$ 为给定表后、在 $D$ 上取自由图的活动点积，含两端半径。$A^a$ 表示全格，$L_x$ 是[端点分解](factor.md#结论)中的同一递增函数。位置下标换成点集时取均匀平均。

## 结论

存在确定系数 $v_x$ 使
$$
 \boxed{\qquad
   \operatorname{Av}_{x\in U}\lambda
      |A_D^a(x,V)-v_x L_x|\lesssim R^{-c}u_R,\qquad
      c' g(4C_0R+R)\le v_x\le C u_R .
    \qquad}                                                        \tag{1}
$$
$c>0$ 可取绝对小常数，$c',C$ 可读几何、$q$。在 $g(R)\gtrsim u_R$ 的半径上由轴向对数凸有 $v_x\asymp u_R$。不取 $M\to\infty$，没有把 $v_x$ 换成全格读数。关键是先在自由盒内部选取一枚距离 $R^{1/2}$ 的腿作辅助。

## 对删图读数的平均导数

取 $U_*=Q_{\lceil(C_0+1)R\rceil}$，只对 $z\in U_*, y\in V,\ |z-y|\ge c_0R/2$ 求和，下标记为 $\mathcal P$。对一条内部边 $e=ij$ 写
$$
 H_{e;zy}(a)
    =\operatorname{Cov}_{D,a}(P_i\cdot P_j,P_z\cdot P_y),
          \qquad P_i=r_i e^{\mathrm i\theta_i}.
$$
有
$$
 R^{-6}\sum_{\mathcal P}
   \left(\sum_{i\in D}\operatorname{Cov}_\lambda(A_D^a(z,y),a_i)
                               +\sum_{e\subset D}\lambda H_{e;zy}\right)
                   \lesssim u_R\log^4 R .                           \tag{2}
$$
所有项非负。在任意内闭区间上，[近面误差与方向比较](mirror.md#放大固定倍数)给统一 $c R^{-2}\le\lambda A_D^a(z,y)\le C u_R$。若需先固定 $M$，可取一列有理内闭区间并各自使用充分大的 $M$。按[全表上倾斜 (3)](upper.md#全表上倾斜)对每一项均值的对数作增量预算，在区间上积分，故第一和除以对应的 $\lambda A_D^a(z,y)$ 的积分为 $O(\log R)$。二进 Markov 给几乎每个 $q$ 上第一项平均为 $O(u_R\log^3 R)$。

第二项由[单星 Taylor 比较 (2)](real.md#一条真边只损失一次截断次数)的固定表版本。具体固定 $a_i=t$ 以外全部表，写 $F(t)=A_D^a(z,y)$，则 $t F'(t)\ge\beta H_{e;zy}/2$。给定其余各点时 $a_i$ 条件密度与均匀先验可比，故
$$
 \int_0^1(1-t)t F'(t)\,dt
       \lesssim \operatorname{Cov}_{a_i\mid a_{\ne i}}(F(t),t).
$$
用 $H_{e;zy}$ 乘固定表角配分的平方，只展开 $i$ 星边至 $\lceil C\log R\rceil$ 次。留下非负系数的 $\sqrt t$ 幂组合，配分比至多固定常数，余项任意幂小。去掉 $1-t$ 只损 $C\log R$，积分其余位置并用格条件可把上式右侧平均用第一项对应的协方差上估。即得 (2)。

## 在中间距离作辅助

写 $s=\lceil\sqrt R\rceil,\ \ell=\lceil R^{1/1000}\rceil$。均匀取 $x\in U,\ y\in V$，再均匀取 $z$ 满足 $s\le |x-z|\le 2s$，总平均记为 $\mathbb A$。给 $x$ 附近的 $i$ 记
$$
            B_i=A_D^a(i,y),\qquad
           K_{iz}^D=A_D^a(i,z)/G(i-z),\qquad
                      K_{iz}=A^a(i,z)/G(i-z).
$$
若 $i=x+w,j=i+e,\ |w|_\infty\le2\ell$，$e$ 是任一单位格向量，则
$$
     \mathbb A\lambda |B_i K_{jz}^D-B_j K_{iz}^D|
                                   \le s^{-1/2+o(1)}u_R .            \tag{3}
$$
确实，$\mathbb A\lambda H_{ij;zy}\lesssim s^{-3}\log^4 R\,u_R$，因为每个 $i$ 确定 $x$，分母中的位置数为 $\asymp R^6 s^3$，可用 (2)。[固定角图行列式](../../../ising-to-o-n/work/infrared/sharpness/charge.md#有限图的行列式界)先不除 $G$，右边开方后有一份 $H_{ij;zy}$ 和一份 $E_{D,a}P_iP_j\bar P_y\bar P_z$。后者由普通配对及[全格正矩](unit.md#结论)，除以 $G(i-z)^2$ 后的表平均至多 $C u_R/G(i-z)\lesssim s^2u_R$。Cauchy 即给 (3)，更换近移分母再使用[方向比较 (2)、(4)](interior.md#空间位置)。

据[放大自由盒误差 (3)](mirror.md#放大固定倍数)，$\lambda|K_{iz}^D-K_{iz}|\lesssim s/R$。两核均有一致固定阶正矩，$B_j$ 的固定阶矩范数至多 $C u_R$。故 (3) 中换回 $K$ 后仍有 $s^{-1/2+o(1)}u_R$ 上界，可用 $|K^D-K|\le K$ 与 Hölder。

对每个 $w'\in Q_\ell$，在 $x$ 至 $x'=x+w'$ 的固定坐标路上相加 $B_i/K_{iz}$ 的差。由[单位负矩 (1)](unit.md#结论)，除去 $O(\ell R^{-1/64})$ 概率，各分母均至少 $R^{-1/32}$ 且首尾分母至多 $R^{1/32}$。好部分给 (3) 付 $C\ell R^{1/8}$，坏部分用一致二阶矩。因此
$$
                \mathbb A\lambda |B_x K_{x'z}-B_{x'} K_{xz}|
                                  \lesssim R^{-1/200} u_R .
$$
接着用[两端分解 (1)](factor.md#结论)将两个 $K$ 换成相应的 $L_{x'} L_z,L_x L_z$。按 $\lambda L_z^{-1/2}<\infty$ 去掉公因子 $L_z$，保留较小正幂。对 $w'$ 平均，$\ell$ 盒内 $L$ 的均值在二阶与一只差负幂量，来自同一结论中的协方差。再平均 $y$，得
$$
       \operatorname{Av}_{x\in U}
               \lambda|A_D^a(x,V)-L_x T_x|
                            \lesssim R^{-c}u_R,
           \qquad T_x=A_D^a(x+Q_\ell,V).
                                                                    \tag{4}
$$

## 消去小窗的剩余波动

取 $v_x=\lambda T_x$，上下界由 $M$ 的选择及[放大自由盒误差 (3)](mirror.md#放大固定倍数)。对 $T_x\lambda/v_x$ 与 $\lambda$ 使用[有序最大耦合](upper.md#全表上倾斜)，$v_x$ 乘 $D$ 内改点数期望，按 $x$ 平均后至多 $C u_R\log^4 R$。这正是 (2) 第一项，因为 $x+Q_\ell$ 内一点的总权重至多 $C R^{-3}$。

在 $D$ 内所有单位角二点至多为 $R^\eta$ 乘对应真实二点的好表上，逐次下降每点使 $T_x$ 至多损失 $C R^{2\eta}u_R/\ell$。具体由星边切换的两项乘积，一个因子到小窗或 $V$ 至少 $cR$，另一因子按对应的平均至多为 $C R^\eta/\ell$，由[一次改动](leg.md#全部端点都已平均)。显式半径项多用 $\ell^{-3}$ 或 $R^{-3}$ 即可。普通表坏概率由全矩可取任意幂小，高表坏事件在乘回 $v_x$ 后也如此。因此
$$
      \operatorname{Av}_{x\in U}\operatorname{Var}_\lambda T_x
                           \le R^{-1/1000+o(1)}u_R^2 .
$$
与 (4) 及 $L_x$ 二阶有界合用，证得 (1)。
