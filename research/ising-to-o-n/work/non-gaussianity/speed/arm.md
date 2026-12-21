# 在普通桥进入内盒以前保留一臂的任意步列权

**研究稿，待复核。** 三维最近邻铁磁 XY，零场临界点 $\beta_\chi$，记 $z_x=e^{i\theta_x}$，
$$
 G(x)=\langle z_x\bar z_0\rangle,\quad
 K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 g(r)=G(re_1),\quad X_r=\sum_{Q_r}G,\quad Q_r=[-r,r]^3\cap\mathbb Z^3 .
$$
无上标的自旋矩取全格自由极限。用最大范数。为便于与[完整浅层估计](../../large-charge/fulldepth.md)比较，写
$$
 A_j=2^{-3j/2}X_{2^j},\quad v_j=2^{3j/2}\sqrt{K(2^j e_1)},\qquad
 L_i=\max_{0\le j\le i}2^{-(i-j)/4} A_j,\quad
 V_i=\max_{0\le j\le i}2^{-(i-j)/4} v_j,\quad q_i^*=V_i/L_i .
$$
在有限自由图上容许逐边削弱 $0\le J_e\le\beta_\chi$。记 $G^J,H^J_{uv}(y)=\langle z_y^2\bar z_u\bar z_v\rangle_J$ 为相应二点、三点，$\mu^J_{ab}$ 为从 $a$ 到 $b$ 的[普通开链](../../switch/visit/ordinary.md)测度，质量 $G^J_{ab}$。

取 $r=2^j$ 满足 $A_j=L_j$，取同心格盒 $E=c+Q_r$、$U=c+Q_h$，$h\ge C_0r$，$C_0$ 为充分大的模型常数。假设 $U$ 内所有边都保留原临界耦合，$a,b$ 在 $U$ 外。设 $0\le F\le1$ 是从 $a$ 到首次进入 $U$ 为止的步列的函数，允许依赖入步。无入步时取零。令
$$
 M=\sup_{0\le J'\le J,\ x\in E}\int F\,d\mu^{J'}_{a x},
 \qquad B=\max_{x\in E}G^J_{bx}.
$$
则
$$
 \boxed{\qquad
 \sum_{y\in E}\int F\mathbf1_{\{\gamma\ni y\}}\,d\mu^J_{ab}
       \le C |E|\,q_j^*\, M B .
 \qquad}                                                            \tag{1}
$$
若 $F$ 用独立随机资料定义，可直接把它换成逐步列取期望后的函数，因此 $M$ 中的上确界在取期望以后。这个次序允许使用镜面折叠的平均界。

## 在入盒后作三角

先说明局部比较。由[普通迹披露 (4)](../../embedding/association/probe-mirror.md)及[六面求和](residence.md#未走到的终点小盒)，对 $x,y\in E$，
$$
 G(x-y)-G^U_{xy}\le C g(h),\qquad G^U_{xy}\ge G(x-y)/2 .
                                                                    \tag{2}
$$
这里 $G^U$ 为 $U$ 的自由二点。确实，第一项至多为全格普通迹出盒的未归一化质量，给每个面付反射二点的上界即可。在有限盒不对称时，先用[任意固定面的预测](../../continuity/predict-ward.md)，再在自由极限给整面预测的两个二阶矩各付 $g(2h-2r)$。第二式用 $G(x-y)\ge g(6r)$ 与[轴值尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)给出的 $g(h)\le C(r/h)g(6r)$。另由[纪录处的轴值比较 (8)](../../large-charge/kernelgain.md#选择辅助腿及两个截断距离)有
$$
                       g(6r)\gtrsim A_j r^{-3/2}.
                                                                    \tag{3}
$$

在首次到 $y$ 切开普通链，反读后段，指定两个负标签 $y$ 分别接 $a,b$。由[首次切开 (6)](../../large-charge/kernelgain.md#首次切开不损失平方根)的同一证明，(1) 左边每项至多为指定两臂的权乘 $F$ 后求和的常数倍。切开的阶乘代价仅需第二臂在 $y$ 的次数加一，给定第一臂的全部删除标记后以削弱图上的普通链重数界吸收。$F$ 只看第一臂的步列，放松第一臂的首次到 $y$ 限制时保持不变。

用[生存三角的外段读法](../../large-charge/shallowtriangle.md#保留第一臂的生存权)，从两个外端各读到首次进入同一个 $U$，停在 $w,z$，尚未抽这次到达的新标记。写外段为 $\alpha,\xi$，第一次抽走 $\alpha$ 后余图为 $J^\alpha$，两段都抽走后为 $D$。两个读取次序的外段步列和最终削弱的联合测度相同，因为标记按各点的实际读取顺序编号，$F$ 不依赖标记。两个余段可任意离开 $U$，其总质量至多为 $H^D_{wz}(y)$。取固定辅助点 $t\in E$，在 $y\ne t$ 时由[同号三角 (3)](../../large-charge/collisionlimit.md)和 (2) 得
$$
 H^D_{wz}(y)\le
 \frac{2}{g(6r)}
 \left(H^D_{wt}(y)G^D_{yz}+G^D_{yw}H^D_{zt}(y)\right).
                                                                    \tag{4}
$$
两段出发点均在 $U$ 外，故 $D$ 保留 $U$ 内所有边。换用两个不同的固定 $t$ 各做一次，可覆盖全部 $y$。

## 在两个输出中分别读外段

写 $d\lambda_J(\alpha)$ 为从 $a$ 读至首次入盒的系数，包括入步及真空配分比，未乘另一外端的削弱因子。每个 $x\in E$ 在读段中从未出现，故
$$
 \int F(\alpha) G^{J^\alpha}_{wx}\,d\lambda_J(\alpha)
                          =\int F\,d\mu^J_{ax}\le M .
                                                                    \tag{5}
$$
对从 $b$ 出发的第二段有类似等式。

* 第一项先读 $\alpha$，另一外端因子至多一。按 Ginibre 将 $H^D_{wt}$ 放大为 $H^{J^\alpha}_{wt}$，把 $\xi$ 与 $G^D_{yz}$ 拼回，得 $G^{J^\alpha}_{by}\le B$。留下的第一段按 $F(\alpha)d\lambda_J(\alpha)$ 积分。在 $J^\alpha$ 上对这份测度用[局部质量 (2)](../../large-charge/localmass.md)，由 (2)、(5)，
$$
 \sum_{y\in E}\int H^{J^\alpha}_{wt}(y) F(\alpha)d\lambda_J(\alpha)
                   \lesssim M r^{3/2}V_j .
$$
  所引估计容许外端 $w$ 随图变动。其证明中 $w$ 始终在 $E$ 外，含 $w$ 的项只用每个样本的交换以及 $\max_{x\in E}\int G^{J^\alpha}_{wx} F\,d\lambda_J$，无需固定 $w$ 的位置。测度总质量由齐次性消去，且确实有限，因为按各入点 $w$ 分开，入步系数之和至多为 $C G^J_{aw}$，由[立即停止项](../../large-charge/deletion.md)即得。
* 第二项先读 $\xi$，把 $H^D_{zt}$ 放大为 $H^{J^\xi}_{zt}$。第一段连同 $G^D_{yw}$ 拼回，按 (5) 的等式在 $J^\xi$ 上得到 $\int F\,d\mu^{J^\xi}_{ay}\le M$。这是需要对削弱图取上确界的地方。再对 $d\lambda_J(\xi)$ 用同一局部质量估计，由 $\int G^{J^\xi}_{zx}d\lambda_J(\xi)=G^J_{bx}\le B$，剩下的三点求和至多为 $C B r^{3/2} V_j$。

将两项代回 (4)，由 (3) 即得 (1)。证明没有要求 $F$ 的单调性，也无需在入盒后继续支付生存率。如何估计带生存前缀的 $M$ 见[浅层](layer.md)。
