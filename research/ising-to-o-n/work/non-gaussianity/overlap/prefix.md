# 用真首达前缀和一枚真实终点联合筛选

**研究推导，待复核。** 在[真面换终点](../replica/faceprobe.md)中允许筛选再看见一枚真实终点的格点位置。比较对象用另一条跨面桥的完整余图。先把这条桥的首达前缀交给筛选，再从余图读一条新桥的一端。这个比较对任意固定有限分量成立，用的是两根不同实轴。

## 有限图的标记比较

取零场铁磁球面图，$N\ge2$，关于分界点集 $P$ 反射对称，两开侧之间没有直接边。三维偶周期最近邻图中取过格点的镜面时，$P$ 包含周期对面。反射记为 $\theta$。写 $X=\sqrt2s^1$、$Y=\sqrt2s^2$，普通桥 $\mu_{w,h}$ 按 $V(w,h)=\langle X_w X_h\rangle$ 计质量，端窗权各自已含磁单位。余图上的 $V_q$ 含实际半径。

非负起窗 $w$ 在负开侧，非负终窗 $h$ 在负闭侧，允许整个 $h$ 在 $P$ 上。从 $w$ 读到首次踏上 $P$ 的入步，留出该点的停留。记 $\omega$ 为这份报告，含路径、时间、活动点及原起点。若未达，筛选值为零。另记 $j$ 为实际终点。令 $H(\omega,j)$ 为任意有界实函数。仅停法不得预读终点。取在正开侧的非负速率 $v$，写
$$
   Q_v=\sum_i v_i X_iY_i,\qquad K_\theta(v)=\langle Q_v\,\theta Q_v\rangle,
   \qquad L_v=\sum_i v_i T_i
$$
其中 $T_i$ 为该桥的实际时间。

定义未归一参考测度
$$
  \mathcal P(H)=\int d\mu_{w,\theta w}(\gamma)
        \sum_j h_j H(\omega_L,j)V_{q_*}(j,\theta h) .                 \tag{1}
$$
$\omega_L$ 是从 $w$ 这端得到的报告，$q_*$ 是**整条** $\gamma$ 的末图。于是
$$
 \boxed{\qquad
    \left|\int H(\omega,j)L_v\,d\mu_{w,h}\right|^2
                   \le K_\theta(v)\,\mathcal P(H^2) .
       \qquad}                                                       \tag{2}
$$
这是一份联合密度的二阶矩界。它与[只读旧路](density.md#任意有限图的一访问法)不同，新桥真正的前缀参与了筛选。若 $\theta h=h$，参考测度中给定 $\gamma$ 的 $j$ 条件律恰为 $h\to h$ 余图桥自己的端点边缘。$\gamma$ 的质量还乘 $V_{q_*}(h,h)$。

按[首达的局部表示](../continuation/predict/mirror.md#向量值的首达端)，对每份报告在原图上放入相应的裸前缀权、已用平方半径的径向因子和改边的 Boltzmann 权之比。在活动点 $y$ 留出 $X_y$，再乘
$$
                       \sum_j h_j H(\omega,j)\sqrt{q_j}\,Y_j,
$$
$q$ 是这份前缀的余表。对报告求和积分得负闭侧函数 $A_H$。活动点未动，$q_y=1$。第二根磁腿即使落在前缀上也已乘当前半径。由[一次切口 (2)](../tensor/cut.md#原格点恒等式)，第一色只能经 $Q_v$ 转去第二色，标记只能在余段上，故
$$
            \langle A_H Q_v\rangle
                     =\int H(\omega,j)L_v\,d\mu_{w,h}.
$$
与镜像相拼时，两份已扣时间在不交开侧，改边因子精确相乘。活动端只能相连，两根第二色腿也只能相连。先接完第一色并把第二色留在末图，有
$$
  \langle A_H\,\theta A_H\rangle
    =\int d\mu_{w,\theta w}(\gamma)
         \sum_{j,k} h_j h_k H(\omega_L,j)H(\omega_R,k)
                                      V_{q_*}(j,\theta k).
$$
$\omega_R$ 是自另一端逆读再反射的报告。两次首达都在入步停下，容许同一次停留。每条完整跨面桥从两端都唯一恢复这两个前缀。由二点系数非负、两因子平方和及反射逆读，对上式的上界正是 $\mathcal P(H^2)$。反射 Cauchy 证明 (2)。对前缀长度可先截断，由同一拼接的非负展开取限。

另有
$$
 \begin{aligned}
    \mathcal P(1)
     &=\langle X_w X_{\theta w}Y_hY_{\theta h}\rangle\\
     &\le 2\big[V(w,\theta w)V(h,\theta h)+ V(w,\theta h)^2\big].
 \end{aligned}                                                       \tag{3}
$$
确实取 $Z=(X+\mathrm iY)/\sqrt2$，$\langle Z_wZ_h\bar Z_{\theta w}\bar Z_{\theta h}\rangle$ 包含所需接法及另一非负接法。用[空背景标签交换](../../large-charge/labelexchange.md#三角不等式)即得。

## 单层终窗撤销标记

取三维最近邻铁磁单位球面，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 先取偶周期热力学极限。假设 W，沿[宽纪录上的共同子列](../tensor/apply.md#结论)，取 $3/2<\rho<2$，也可由可积二荷纪录放宽指数。$P$ 取真面 $x_1=0$ 及周期对面，$h$ 为真面上非零非负光滑紧支面窗，格点权为 $R^{-2}h(j/R)/\sqrt{g_R}$。起窗 $w$ 为任意非负格点权，支在定标负开侧的一座固定紧集 $D_-$，包括一枚格点及任意正乘子。

写 $W_0=V(w,h)>0$，$\mathcal B=\mu_{w,h}/W_0$，$\mathcal C=\mathcal P/\mathcal P(1)$。二者均只观察 $(\omega,j)$。则
$$
   \mathcal P(1)\asymp W_0^2,\qquad
   \boxed{\quad \lim_{\delta\downarrow0}\limsup_R
               \sup_{E: \mathcal C(E)\le\delta}\mathcal B(E)=0.\quad} \tag{4}
$$
上极限含先在充分大偶周期图上取上极限。常数及趋零对 $w$ 一致，不依赖 $W_0$ 的下界。未先对某个小概率前缀群作条件化。

由紧集分离、[磁核收敛](../tensor/apply.md#结论)和[面窗能量](../replica/roughend.md#无时间标记的输入)，有
$$
   W_0\asymp \sqrt{g_R}\|w\|_1,\qquad
   V(w,\theta w)\lesssim g_R\|w\|_1^2,\qquad V(h,h)\lesssim 1.
$$
故 (3) 给上界。以下只需在 $\mathcal B$ 下构造一批正开侧钟，每枚固定钟的 $K_\theta$ 有界，且小时间尾任意小。

先取起端为负侧一张平行面上给定的光滑密度，允许面高随格距收敛，离真面有固定间隙。终窗先用光滑面窗 $h_+\ge0$。写 $p=G*h_+$，积分按面元，$G$ 是磁极限核。用 $h_+/p$ 作真面钟，速率为其面密度除以 $R^2 b_R$。按[薄窗极限 (2)](../replica/roughend.md#结论)，整桥时间积分除以 $\alpha$ 后趋于均值一的指数律。确实参考链每次从末端向前把 $p$ 与 $h_+/p$ 相消，规范化的 $m$ 次矩恰为 $m!$。按同一极限，将这枚钟向开正侧平滑，厚度为 $\epsilon$，支在高度 $[\epsilon,2\epsilon]$，得到速率
$$
              v_i^\epsilon=\phi_\epsilon(i/R)/(R^3 b_R).
$$
可以先格距极限再送 $\epsilon\downarrow0$。例如直接在参考链上用 $\rho<2$ 和球质量上界舍去相邻近对，或用该文的薄窗逼近。$\phi_\epsilon$ 可取连续，因 $p$ 在支撑上连续且严格正。

为覆盖任意起端，只须考虑单点，按 $1/\sqrt{g_R}$ 加权。把该点连同整条路沿面平移至多一个定标单位，再作光滑平面平均，原图质量不变。取 $h_+$ 固定光滑紧支，支配 $h$ 的全部这些平移。对上段给 $h_+$ 的 $\phi_\epsilon$，取光滑非负 $\widetilde\phi_\epsilon$，使其任何上述平移都支配 $\phi_\epsilon$，仍紧支于正开侧。原点端桥上 $\widetilde\phi_\epsilon$ 的短时间事件经平移后包含于 $\phi_\epsilon$ 的同一短时间事件，终点权可放大到 $h_+$。平面平均后的起端及 $h_+$ 正是上段的两枚面窗，质量有统一上界。任取位置列可先抽收敛子列，所得指数律不依赖极限起端。再对任意起端混合。写 $\tilde v^\epsilon$ 为对应的格点速率，便得
$$
    \lim_{\ell\downarrow0}\limsup_{\epsilon\downarrow0}
           \limsup_R\sup_w \mathcal B\{L_{\tilde v^\epsilon}\le\ell\}=0 .
                                                                    \tag{5}
$$
这里每个 $\epsilon$ 先取格距上极限。平移平均中的面窗中心或高度取整，可用支配的固定母窗和弱收敛处理。

每个固定 $\epsilon$ 有 $\limsup_R K_\theta(\tilde v^\epsilon)<\infty$，因为两份标记隔开定标正距，按二荷纪录及轴向比较即可。没有在宽纪录上使用 $Q_{\tilde v^\epsilon}$ 的普通二阶矩。由 (2) 得
$$
       \mathcal B(E)
        \le \mathcal B\{L_{\tilde v^\epsilon}\le\ell\}
          +\ell^{-1}\sqrt{K_\theta(\tilde v^\epsilon)
                                 \mathcal P(E)/W_0^2}.
$$
取全事件及 (5) 给 $\mathcal P(1)$ 的下界。先按 (5) 选 $\ell,\epsilon$，再取小的 $\delta$，给出 (4)。

## 对弱起端的适用范围

(2) 对任意非负起端成立。$h$ 在真面时，推广 (4) 到其它起端列，只须 (5) 和 $V(w,\theta w)V(h,h)\lesssim V(w,h)^2$。在 $D_-$ 内这两项已统一支付。若起端在远于本尺度任意多倍处，(3) 仍会留下 $\sqrt{V(w,\theta w)V(h,h)}/V(w,h)$。此外 (4) 的比较中 $\mathcal C$ 包含完整余表与其端点边缘，不能把 $j$ 独立抽成原图的端点边缘。对任意前缀也还没有得到首达近窗相对远窗的势核增益。
