# 有限套累加总共只需一个二阶最大值界

**研究推导，待复核。** 采用[有限套稀疏累加](finite.md)的一切假设和系数表，但将该页的 (3) 弱化为
$$
       \boxed{\qquad
          \sup_{t\in D_0}
             \left\|\max_h |V_h(t)|\right\|_2\le C v^\xi .
                \qquad}                                             \tag{1}
$$
上确界在范数外，只用每个确定时刻的二阶最大值。此时同样排除 $D/\tau\to0,\ \tau\to0$。核心是在漂移里对两枚浅点整体求和，分别使用末值的无序对、[第二个累加量的向量八阶矩](vector.md)和两枚浅点合在一起的薄层估计。本页只证明 (1) 的充分性。

## 整段和子段

在[一列的记号](vector.md#固定时间块中的一列)下，$j,l\in\mathcal J$ 遍历一个对齐块 $D_0$ 的目标，$Q_j=A_{c(j)}$，$\overline Q_j$ 为绝对权平均，$\overline H=\sum_j\overline Q_j$。以 $N_0=n v$ 表目标数的上界单位。记
$$
   m=b v^{-1-3\eta},\quad M=n b v^{1-\eta},\quad
     u=C_0\tau v^\gamma,\quad g=v^{\xi/4-\eta},\qquad
                         M/(N_0m)=v^{1+2\eta}.
$$
固定开关 $T$。令 $W_{jl,s}$ 是[连续有号系数 (4)](finite.md#小立方体代表和连续权)中相应的正套减负套在 $D_0$ 上的逐时振幅累加。对任一确定子段 $L$ 用 $W_{jl,L}$ 表只累加该段的量，$r=|L|/(vR)$。上标 $\circ$ 为减去该段末的后验均值。则
$$
       \left\|\max_{j,l}|W_{jl,L}^{\circ}|\right\|_4
                                    \lesssim_\eta M g r^{2/3}.      \tag{2}
$$
对二阶先由 (1) 在子段两端的值及条件 Jensen，得 $C M v^\xi$。对八阶用[整层的中心化高矩 (3)](response.md#一段内的平方积分)，每套固定阶上界为 $C_p M r^{1-\eta}$。用充分高固定阶再对 $O(v^{-6A})$ 套取最大值，八阶最多多付 $C_\eta v^{-\eta}$。在二阶、八阶间插值，取二阶权重四分之一，所得阶数大于四，且 $3(1-\eta)/4>2/3$。这就给出 (2)。到任一更晚时刻再用后验独立副本取差或两份中心化之和，(2) 的右侧至多再乘常数。

记 $C_{jl}^*=\operatorname{Cov}_0(\overline Q_j,\overline Q_l)$，则
$$
   \sum_{j,l} C_{jl}^*\lesssim M^2,\qquad
   \sum_{j,l}\mathbb E\int_{D_0}\sum_k \lambda_k
                        c_{\overline Q_j k}c_{\overline Q_l k}\,ds
                                         \lesssim u M^2 .            \tag{3}
$$
这是[薄层和 (3)](scatter.md#一段内的目标)取切向宽度一，代表点的重复已计入。

## 含一枚浅点和已累加读数的三阶量

以下 $K_{ABk}=\operatorname{cum}_s(A,B,q_k)$。需要
$$
   \boxed{\quad
     \sum_{j,l}\mathbb E\int_{D_0}\sum_k\lambda_k
                          K_{W_{jl,s}\,Q_l k}^2 ds
                 \lesssim_\eta N_0^2 u M^2 m^2\,g v^{1-4\eta}.
          \quad}                                                    \tag{4}
$$
换成 $Q_j$ 也一样。取一对左右兄弟段 $L,B$，长度各为 $r vR$。只在 $B$ 积分，以 $W_{jl,L}$ 为已知左段累加，先减去左段末后验均值。用[整段的对偶证明](../discovery/tilt/adjoint.md#段末的对偶性)中还未截断 $Z$ 的式子，
$$
 \begin{aligned}
   \mathbb E\int_B\sum_k\lambda_k K_{W_{jl,L}\,Q_l k}^2 ds
      &\lesssim u r^\gamma \mathbb E |Z_{W_{jl,L},Q_l}|^2\\
      &\quad+u^2 r^{2\gamma}
                      \|W_{jl,L}^{\circ}\|_4^2\|Q_l\|_4^2 .
 \end{aligned}                                                      \tag{5}
$$
这里 $Z_{W,Q}=\tfrac12\mathbb E_{\mathrm{end}(B)}[\Delta W\,\Delta Q\mid\mathcal U]$ 可带号。因为所引证明在 $\|Z\|_2^2$ 换为截断上界以前不用其符号，条件于起点使用后以 Cauchy 处理两个条件四阶矩即得。给出的无序对 $\mathcal U$ 可以包括所有未报告的目标振幅。

以 $H_L$ 为左段所有活跃信号按启用时长的正和。对 (5) 首项，乘积的第一个因子用 $|Z_{W_{jl,L},Q_l}|\le Z_{H_L,\overline Q_l}$，第二个因子用未取符号的条件 Jensen。因此
$$
 \begin{aligned}
   \sum_{j,l}\mathbb E |Z_{W_{jl,L},Q_l}|^2
     &\le C N_0\mathbb E\left[
            Z_{H_L,\overline H}\,
                   \max_{j,l}|\Delta W_{jl,L}|\,\max_l|\Delta Q_l|
                                       \right]\\
     &\lesssim_\eta N_0 M^3 m\,g v^{-\eta} r^{1-\eta+2/3}.
 \end{aligned}
$$
首行中给出无序对后 $Z_{H_L,\overline Q_l}$ 已知，故可把另一个条件绝对均值还原。次行用 $\|Z_{H_L,\overline H}\|_2\lesssim M^2 r^{1-\eta}$，由两枚整层和及条件 Jensen 得到。另两项用 (2) 和 $\|\max_l|\Delta Q_l|\|_4\lesssim_\eta m v^{-\eta}$，后者仍只取多项式套数的最大值。

代回 (5)，首项用 $M/(N_0 m)=v^{1+2\eta}$，次项用 (2) 及 $u\lesssim v^{1-3\eta}$。合计至多 (4) 的右侧乘 $C r^2$，因为 $r$ 的两个实际指数为 $\gamma+1-\eta+2/3$ 和 $2\gamma+4/3$，都大于二。每一级先把 $O(1/r)$ 对右段上的积分加起来，再开根并沿级求和，即得 (4)。

## 四阶量的费用

对每一对 $j,l$，在 $D_0$ 上微分
$$
                    \mathcal T_s(T,W_{jl,s};Q_j,Q_l).
$$
记 $J$ 为系数微分项的积分均值对 $j,l$ 之和，即[连续符号](finite.md#子段符号和绝对权)所给的近似绝对值。我们证明
$$
                      J\lesssim_\eta M^3 v^{-40\eta}(\sqrt g+u).
                                                                    \tag{6}
$$
所有冻结读数后的漂移使用[四阶量的九项式 (3)](drift.md#一对浅点上的漂移)。先说末值。由无序对交换和 $|T^+|\le2$，末值绝对均值之和至多
$$
               2\mathbb E\left[
                    Z_{\overline H,\overline H}
                              \max_{j,l}|W_{jl,D_0}^+|\right]
                                  \lesssim_\eta M^3 g .
$$
后一步用 (2)、整层的四阶矩及 Cauchy。对漂移各项说明如下。

### 不含第二次累加的项

* $2 C_{Q_j Q_l}c_T c_W$、$2 C_{TW} c_{Q_j} c_{Q_l}$、$c_W\mathcal T(Q_j,Q_l;T,q_k)$ 按[保留下降积分 (4)](scatter.md#单对的漂移保留下降积分)的证明，合计至多 $C_\eta M^3 v^{-40\eta}u$。这里第一、二项中的高阶尾部可预先取 $C_\eta M b^2 v^{10}$，合计另加 $C_\eta M^3 v^{10}$。第二项用的是 (3) 次式，第三项中 $\lambda_k|c_{W k}|\le u$ 后付整面绝对和。
* $K_{TWk}K_{Q_j Q_l k}$ 的第一个平方积分根的二阶范数至多 $C\sqrt u\,M g$。逐个左段用 (2) 的四阶及有界开关分解三阶累积量，按[一段内的平方积分](response.md#一段内的平方积分)对协方差和后验均值分别估计，再用 $r^{2/3}$ 沿级求和。第二个用[按初值支付 (1)](weight.md#只按初值支付)。故所需合计至多
$$
            C_\eta u M g\,m v^{-2\eta}
                         \sum_{j,l}(\sqrt{C_{jl}^*}+m v^5)
                  \lesssim_\eta M^3 g v^{-7\eta},
$$
这里用 (3) 和 $u N_0m/M\lesssim v^{-5\eta}$。
* $K_{T Q_j k}K_{W Q_l k}$ 及其交换项，第一因子仍按初值支付，$\operatorname{Cov}_0(T,\overline Q_j)\lesssim b\le mv$。第二因子用 (4)，在全部 $j,l$ 和时空上一并 Cauchy。合计至多
$$
          C_\eta N_0^2 u M m^2 v^{1-4\eta}\sqrt g
                                \lesssim_\eta M^3 v^{-11\eta}\sqrt g .
$$

### 再作一次可预测累加

剩下三项取每一对左右兄弟段 $L,B$，比例各为 $r$，$W=W_{jl,L}$。在 $B$ 上对 $c_{Q_j k}$ 的一项使用[第二个读数](vector.md#固定时间块中的一列)的 $V_j$，从 $\mathcal T_s(T,W;Q_l,V_{j,s})$ 的系数微分得到所求积分。该项按积分以后才取绝对值。

* 冻结读数后的漂移，在[向量漂移 (3)](vector.md#四阶漂移中的两份累加量)取 $A=C_\eta M g r^{2/3}$，对 $l$ 再求和，至多
$$
         C_\eta N_0^2 u^2 M m^2\,g r^{\gamma+1-\eta+2/3}
                           \lesssim_\eta M^3 v^{-10\eta}g r^2 .
$$
* 末值用 $Z_{\overline Q_l,\overline V_j}$，其中 $\overline V_j$ 是 $V_j$ 的系数逐时按 $\lambda_k c_{\overline Q_j k}$ 放大所得的正权累加。全部 $Z$ 的和是 $Z_{\overline H,\sum_j\overline V_j}$。因 $\lambda_k c_{\overline H k}\lesssim u$，后者的二阶范数至多 $C u M^2 r^{1-\eta}$，由有号和凸比较、整层高矩及条件 Jensen 得到。乘 $2\max_{j,l}|W^+_{jl,L}|$ 再用 (2)，末值合计至多 $C_\eta u M^3 g r^{1-\eta+2/3}$。

带 $c_{Q_l k}$ 的一项交换两列即可。带 $c_{Tk}$ 的一项用 $V^T$，逐时系数至多 $\tau b/Y$。末值以 $Z_{\overline Q_j,\overline Q_l}$ 支付，合计可用 $Z_{\overline H,\overline H}$ 的二阶、$\max_{j,l}|W^+_{jl,L}|$ 和 $(V^T)^+$ 的四阶，所得上界为 $C_\eta M^3 g u r^{2/3+1-\eta}$，因 $(\tau b/Y) M\le C u$。漂移在[第二个读数的证明](weight.md#第二个读数进入漂移时)中保留 (2) 的小因子。具体在该次漂移中 $V^T$ 的固定高阶界是 $C_p u r^{1-\eta}$，对其逐级的左子段也有额外比例幂 $1-\eta$。因此可在同一证明中对 $W$ 改用 (2) 的四阶，其余 $Q_j,Q_l,V^T$ 均取十六阶。即使全落入同一乘积读数，倒数之和也只有 $7/16$，[向量时钟 (4)](vector.md#四阶漂移中的两份累加量) 的标量论证适用。所得每对上界改为
$$
                  C_\eta u^2 r^{\gamma+1-\eta+2/3} M g m^2 .
$$
这和上面的向量漂移具有相同的求和费用。上述各项在一级有 $O(1/r)$ 份，所有 $r$ 的幂都严格大于一，故证得 (6)。

## 对全部档求和

按[有限套代回](finite.md#子段符号和绝对权)，$J$ 换回带权绝对值只添加 $O(M^3v^{10})$。在每个 $k$ 的交换 Cauchy 中以 $L_{c(j)k}$ 乘浅点槽，得到
$$
        \mathbb E\int_{D_0}\sum_{j\in\mathcal J,k}\omega_k^{7/8}
               L_{c(j)k}|K_{T Q_j k}|\,ds
           \lesssim (M J+M^4v^{10})^{1/2}
           \lesssim_\eta M^2 v^{\xi/16-21\eta}.
$$
乘上截断上界，单档除以 $Y$ 后至多为 $C_\eta\tau v^{\xi/16-30\eta}$，与[必须保留的平方费用 (5)](finite.md#缩到这张表仍需支付的费用)矛盾。因而只要在同一份速率下能同时取得[逆速率分位控制 (1)](finite.md#速率和矩条件)和本页的 (1)，就已排除亏损趋零。
