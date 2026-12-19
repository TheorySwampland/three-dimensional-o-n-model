# 多荷差迹删去后保留余图的双层增压

取[逐边变分界](density.md)的有限柱，亦可取任意有限无自环铁磁图。设端点 $u,v$ 不同，正整数 $p$，无场无偏移。记单层带荷 $k$ 的未归一化积分为 $Z_k$，附加因子是 $z_u^k\bar z_v^k$，假设 $Z_p>0$。取两层原耦合均为 $J$，加
$$
 \sum_{e=xy} v_e J_e
 \left(s_x\cdot s_y'+s_y\cdot s_x'\right),\qquad 0\le v_e\le1 .
$$
写 $\Pi(J,v)$ 为这个有限图上两份**无荷**配分比的对数，不除体积。先按两份独立的 $p,0$ 有向流抽样，再对差方向作均匀入出配对。左右外腿都作配对。开迹恰有 $p$ 条，记它们所用的全部带标号边副本为 $O$，并写
$$
 L_v=\sum_{c\in O}\log(1+v_{e(c)}),\qquad
 k_x=\tfrac12\left(\deg_O(x)+p\mathbf1_{x=u}+p\mathbf1_{x=v}\right).
$$

## 剩余参数

可在此律上再取 $0\le r_x\le1$。令 $J^r_{xy}=r_xr_yJ_{xy}$，则有
$$
 \boxed{\quad
 \log(Z_0/Z_p)+p\log 2
 \ \ge\ \log\mathbb E\exp\{L_v-[\Pi(J,v)-\Pi(J^r,v)]\}
 \ \ge\ \mathbb E L_v-\mathbb E[\Pi(J,v)-\Pi(J^r,v)].
 \quad}                                                               \tag{1}
$$
这里 $r_x=1$ 在全部未被开迹访问的点。右侧代价是**删去开迹时损失的增压**，比直接使用整体 $\Pi(J,v)$ 更小。还可用相同位置的删除代替径向参数，将 $r$ 在访问点全换成零只会增大代价。这由 Ginibre 给 $\Pi(J,v)$ 对 $J$ 逐项递增，因为普通边和跨层边增加时均成立。

**构造和证明。** 采用[多荷标记](../large-charge/trajectory.md#双流和标记)的两方向 $A,D$。以 $A$ 表示原方向，$D$ 为蓝边反向后的方向。给出全部 $D$ 开迹及沿途每个副本的 $A$ 方向。剩下的是无外腿的闭迹，设其在 $x$ 的半度为 $l_x$。在 $x$ 把配对分母写成
$$
 \frac1{(k_x+l_x)!}=\frac1{l_x!}\int_0^1 t^{l_x}d\lambda_{k_x}(t),\qquad
 d\lambda_k(t)=\frac{(1-t)^{k-1}}{(k-1)!}\,dt\ \ (k\ge1),\quad
 \lambda_0=\delta_1 .
$$
给定全部原数据时，独立按归一化的 $t^{l_x}d\lambda_{k_x}(t)$ 取 $r_x^2$。积分掉这些参数即为原律。反过来先保留 $r$ 和开迹，$r_x^{2l_x}$ 恰可沿余图分到各条半边。每条边内把开迹副本与其余副本重新编号，两组标签的选择数消去总阶乘后的二项系数，余图保留自身的指数级数阶乘。

令 $\operatorname{div}A_O$ 只算开迹内部边，不包括外腿。此时
$$
 q=\tfrac12[p(\delta_u-\delta_v)-\operatorname{div}A_O]
$$
是整数荷，因为 $D_O$ 的散度是 $p(\delta_u-\delta_v)$，而两套方向逐边同奇偶。余图 $D$ 无源，$A$ 源为 $2q$。还原两色，余图是两份**同一电荷 $q$** 的配分函数之积，耦合 $J^r$，各点的配对已求和。记此量为 $Z_{q,q}(J^r,0)$，仅对其严格正的保留数据取条件律。

现在按原标记法，在每条 $D$ 开迹上任取偶数个边副本作标记，每两个连续标记之间反向 $D$ 半边。改变后的两套半边正好给出上面跨层相互作用的对应项。允许余图直接使用所有跨层项，即把 $Z_{q,q}(J^r,0)$ 换成 $Z_{q,q}(J^r,v)$。这是新图中的一部分非负项。其无向配对仍区分开迹和闭迹，在开迹上沿原轨道由外腿还原原方向，故不同原像不重复。余图的所有跨层边仍在闭迹上，因没有连接到外腿。各处配对积分和重编号仍按同一规则，保留的开迹几何和 $A$ 方向均不变。

对任意整数荷 $q$，实场零、跨层铁磁条件下，Ginibre 给出
$$
 \frac{Z_{q,q}(J^r,v)}{Z_{q,q}(J^r,0)}
 \ge \exp\Pi(J^r,v).
$$
事实上同时打开所有跨层作用只会增大 $\langle\cos(q\cdot\theta+q\cdot\theta')\rangle$。完整有限图上的带荷新配分不超过无荷新配分，因带荷因子模为一。于是
$$
 e^{\Pi(J,v)} Z_0^2
 \ \ge\ Z_p Z_0\,
       \mathbb E\left[e^{\Pi(J^r,v)}
       \prod_{\gamma\ {\rm 开迹}}
       \frac{\prod_{c\in\gamma}(1+v_{e(c)})+
             \prod_{c\in\gamma}(1-v_{e(c)})}{2}\right].
$$
丢弃每条迹分子中第二项即得 (1)，保留它则在 $v=0$ 时取等号。这个证明在余图中保留了随开迹确定的电荷，没有将删除后的原图误作无荷图。

## 所需加强

在长 $N$ 的柱体取 $v_e=a$。若在目标范围能证明
$$
 \limsup_{N\to\infty}\frac1N
   \mathbb E[\Pi(J,v)-\Pi(J^r,v)]
 \le (1-\epsilon)\log(1+a)
    \liminf_{N\to\infty}\frac1N \mathbb E|O|                                  \tag{2}
$$
且 $\epsilon>0$ 一致，则 $\sum_e \ell_e(p)\le E_p/(\epsilon\log(1+a))$。例如若 $a$ 可取 $c/X_R$，这就去掉[温度窗口](overlap.md)对超额平方泡图的损失。这里需要的是平均代价控制。单独逐点积分普通边导数会看到加入跨层边后的能量变化，它不等于跨层增压密度，不能把两者无条件相互替换。
