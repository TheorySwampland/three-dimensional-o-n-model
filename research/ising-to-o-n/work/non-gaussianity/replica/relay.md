# 以真实时间控制已固定一对标签的余图，宽纪录不再要求荷比

**研究推导，待复核。** 采用[余图上的稀疏乘积](carrier.md)所用的三维最近邻铁磁单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点与平移不变选态。先送热力学极限。保留该页的全部几何和记号，特别是 $3/2<\rho<3$ 的宽二荷纪录 $r$，$H=L/r$，$c=b_r/g_r$。以下不假设 W。

## 结论

**去掉[宽纪录下的余图恢复](carrier.md#结论)中的 $c^{-1}\le H^{1/100000}$ 条件。** 对任一 $x\in Q_r$ 和该页的非负磁窗 $f$，仍有
$$
 \boxed{\qquad
    \int_E\left(
       \frac{|\langle z_x^2\bar z_f^2\rangle_q
                      -\langle z_x^2\bar z_f^2\rangle|}{b_r}
                    -\epsilon\right)_+\,d\Pi
                   \lesssim_{\epsilon,M} H^{-M}. \qquad}             \tag{1}
$$
这里 $E$ 是固定条数、端点为概率的普通桥都留在距内盒 $L$ 的同一开侧，$q$ 是扣除全部这些桥后的平方半径，$\Pi$ 只除一次真空配分。任意固定 $M,\epsilon>0$ 均可。因而在 W 下，[任意非负活动端的一访下界 (8)](../positive/front.md#真实路径与稀少选择)对任何宽纪录，都可传至有幂次间隙和多项式质量筛选的留侧余图。这里只在一张选出的余图上重新开桥，不要求新桥还通过某项特定筛选。

先把 $f$ 换成 $f_0+t f$，$t=0,1,2$，其中 $f_0$ 为相同单位的固定非零非负体积窗，给定 $x$ 后可放在离它一小段固定比例距离的盒上。[普通增长](../twoplane/regular.md#结论)给 $V(I_x,f_0)\asymp1$，其中 $I_x=\delta_x/\sqrt{g_r}$。如有需要，可先在轴向分离点附近选一枚充分小的固定形状窗，用[空带微分](../../continuity/prediction.md#跨空带的微分)和固定倍率二点比较得到下界。只需对这些新窗证 (1)，再用二次差分。因此可假定 $V(I_x,f)=1$。

## 一枚同点双标记的预估计

取 $k=\lfloor H^{1/40000}\rfloor$，$\ell=\lfloor r H^{1/4}\rfloor$，按[一轴消矩](../slow/half.md#只沿一轴消矩)，取 $h k$ 份同步平移到负法向距离 $[\ell,2\ell]$ 的块。$h$ 足够大但固定。第 $i$ 块的真点、普通窗为 $x_i,F_i$，记 $P_i=I_{x_i}$，$Z_i=z_{P_i}\bar z_{F_i}$。块距至少 $c_h\ell/k$。以下预估计只需在 $E$ 中除去质量比任意固定的 $H$ 负幂还小的旧桥事件。按[单真腿的预估计 (3)](carrier.md#先恢复一枚真腿)，同时有
$$
 \begin{aligned}
  & |V_q(P_i,F_i)-1|\le k^{-78},\qquad V_q(F_i,F_i)\lesssim1,\\
  & V_q(P_i,F_j)+V_q(F_i,F_j)\le k^{-78}\qquad(i\ne j).
 \end{aligned}                                                       \tag{2}
$$
同样可对 $F_i,F_j$ 换用对应的正大窗，保留普通窗自配上界和异块二点的上界。大窗在距各块中心 $C r$ 内，仍符合同一体积窗单位。这里每项的定标容许先除以固定常数，且 $H^{-1/500}\lesssim k^{-80}$。

记
$$
        D_{ij}=c^{-1} z_{P_i}^2\bar z_{F_i}\bar z_{F_j}.
$$
我们需要
$$
         0\le\langle D_{ii}\rangle_q\le k^{1/10},\qquad
         0\le\langle D_{ij}\rangle_q\le k^{-60}\quad(i\ne j) .     \tag{3}
$$
第二项的分母也是 $c$，不能只用两个普通二点。以下直接对每个确定位置处理一次实际时间的质量。

对 $D_{ij}$ 的**整份词**在 $|u|_\infty\le r/4$ 内作三向有号平移，权 $\nu_u$ 总和一，消去总次数小于 $l$ 的非常数矩，$|\nu_u|\le C_l r^{-3}$，见[三向消矩](../positive/front.md#三向平移与单块高矩)。$l$ 可任取。设结果为 $D'_{ij}$。在原图有
$$
            \|D_{ij}-D'_{ij}\|_\Theta\lesssim_l H^{-l+C_1} ,
                                                                    \tag{4}
$$
其中 $\Theta$ 是关于 $x_1=L$ 的反射共轭，$C_1$ 不依赖 $l$。确实先在 $x_1=2r$ 估计反射范数。两枚二荷与各自的镜像保持至少 $r$ 的间隙，普通窗至多四枚，全部在 $C\ell$ 盒内。按[同平面逐点界 (2)](../arrival/smooth.md#同平面表的常数)至多付 $C H^{C_1}$。再由联合谱锥与剩余正比 $L$ 的传播距离，用 Taylor 余项得到 $C_l(r/L)^l$。允许法向小幅往回平移，因为中间保留了至少一半的距离。按[路径侧反射 (2)](carrier.md#放在旧桥另一侧的测试)，足以在 (3) 中估计 $\langle D'_{ij}\rangle_q$，先取 $l$ 充分大，阈值预留一半。

取正体积大窗 $G_i,G_j$ 逐点支配各自这些位移下的窗。令 $B_i$ 为包含 $G_i$ 和全部 $x_i+u$ 的边长 $C r$ 格盒。用平面配对非负性与[实际时间切口 (5)](../traceaxis/active.md#普通链的绝对时间)，
$$
        |\langle D'_{ij}\rangle_q|
             \lesssim_l U_{ij}(q),\qquad
        U_{ij}(q)=\int (T_{B_i}/m_r)\,d\mu^q_{G_i,G_j},
                       \qquad m_r=r^3 b_r .
$$
对每个固定整数 $p\ge1$，有
$$
        U_{ij}(q)^p\le V_q(G_i,G_j)^{p-1}
                   \int(T_{B_i}/m_r)^p\,d\mu^q_{G_i,G_j},
       \qquad
    \int_E d\Pi\int(T_{B_i}/m_r)^p\,d\mu^q_{G_i,G_j}\lesssim_p1 .   \tag{5}
$$
第一式由 Jensen。第二式在同一时间表上先读新增桥，去掉旧桥的留侧要求，其要求概率端点的剩余质量至多为常数。新增桥在**原图**用[任意外端的时钟高矩 (1)](../twoplane/weak.md#任意有限分量原图上一根弱腿的时间矩)，块内端 $G_i$ 按高度上界放大到整个 $B_i$，外端取 $G_j$。固定倍数盒的包络时间至多 $C m_r$，两窗的普通交叉响应有常数上界。故 (5) 无需二荷平方在近对角可积。

在 (2) 的好图上，(5) 给 $U_{ii}$ 的 $p$ 阶矩上界 $C_p$，异块时给 $C_p k^{-78(p-1)}$。对两个阈值作 Markov，不论预定何种 $H$ 的负幂，均可选 $p$ 使全部 $O_h(k^2)$ 项的坏质量之和更小。由此得到 (3)。

## 余图先固定第一对

以下在 (2)–(3) 的同一张好图上工作。记 $Z_I=\prod_{i\in I} Z_i$，
$$
          a_I=\langle Z_I\rangle_q,\qquad
          G_{ij}^I=\langle Z_I z_{P_i}\bar z_{F_j}\rangle_q/a_I .
$$
对任意子集 $I$ 有
$$
   \begin{aligned}
        a_I&=1+O_h(k^{-55}),\\
        G_{ij}^I&\le C_h k^{-59}\,c^{\mathbf1_{\{i\in I\}}}
                                                 &&(i\ne j),\\
        G_{ii}^I/c&=\langle D_{ii}\rangle_q+O_h(k^{-55})
                                                 &&(i\in I).
   \end{aligned}                                                     \tag{6}
$$
核对[第一对递推 (2)–(3)](anchor.md#稀疏块和第一对标签)的起点。异块 $i,j$ 仅保留所在两块的背景。分母由 (2) 及四标签三角有下界。若 $i\notin I$，分子按普通逐对抽取至少付出一次异块 $V_q(P_i,F_j)$。若只固定 $i$，分子正是 $c\langle D_{ij}\rangle_q$。若同时固定两处，分子为
$$
                 \langle z_{P_i}^2 z_{P_j}
                                   \bar z_{F_i}\bar z_{F_j}^2\rangle_q .
$$
按[成组抽取 (1)](../summable/group.md#两个正号组)将两枚 $P_i$ 一起抽出，费用至多常数乘
$$
      c\langle D_{ij}\rangle_q V_q(P_j,F_j)
       +\langle z_{P_i}^2\bar z_{F_j}^2\rangle_q V_q(P_j,F_i).
$$
用[一访的半正定差](../traceaxis/active.md#一访的矩阵)，在 $F_j-F_i V_q(P_i,F_j)/V_q(P_i,F_i)$ 方向上得到
$$
       \langle z_{P_i}^2\bar z_{F_j}^2\rangle_q
            \le 2c\langle D_{ij}\rangle_q
                           V_q(P_i,F_j)/V_q(P_i,F_i).
$$
这样异块起点都是 $O(k^{-60}c^{\mathbf1_{\{i\in I\}}})$。递推每多一块使用
$$
       |\sqrt{G_{ij}^{J+l}}-\sqrt{G_{ij}^{J}}|
                    \le\sqrt{G^J_{il}G^J_{lj}/G^J_{ll}},
                   \qquad l\notin J,\quad l\ne i,j .
$$
其余至多 $hk$ 块的总变化在平方根上为 $O_h(k^{-58}c^{\mathbf1_{\{i\in I\}}/2})$。对角从 $V_q(P_i,F_i)$ 或 $c\langle D_{ii}\rangle_q/V_q(P_i,F_i)$ 出发，(3) 的 $k^{1/10}$ 费用在平方后也可吸收，即得 (6)。

## 把一批稀疏块同时送到镜像侧

令 $I$ 为全部 $hk$ 块，$m=\langle D_{ii}\rangle$ 为原图读数。对有界实系数 $b_i'$ 置
$$
          B(t)=\prod_{i\in I}
              \left(Z_i+t b_i' (D_{ii}-mZ_i)\right).
$$
则在 $|t|\le a_h k^{-1/10}$ 有
$$
       \langle B(t)\rangle_q
           = a_I \prod_{i\in I}
                    \left(1+t b_i'(G_{ii}^I/c-m)\right)
                                      (1+O_h(k^{-6})).
                                                                    \tag{7}
$$
确实在固定 $Z_I$ 的归一生成函数内，追加的正变量取 $z_{P_i}/(c k^{1/10})$，负变量取 $\bar z_{F_i}$。由 (6)，对角有界，异块上界小于 $(hk)^{-40}$。故有[追加第二枚的多盘 (4)](anchor.md#追加第二枚的生成函数)，该证明只需当前图的实稳定性及已给出的响应界。抽取一次正负混合导数的系数为 $t b_i' k^{1/10}$，取 $a_h$ 充分小，用该页 (5) 的两个小圆积分，保留常数项即得 (7)。反过来在原图上有
$$
                            \|B(t)\|_\Theta\lesssim_h1 .              \tag{8}
$$
这是同页 (5) 用于原块及其镜像的 $2hk$ 份互离窗对。所引证明在该式以前只涉及确定块，已用的是[允许宽纪录的窗界](../offdiagonal/window.md#结论)和普通二点比较，不需同一块的重复高矩，故 (8) 对这里的宽纪录成立。特别镜侧额外真腿变成负号时仍在原图付出 $c$ 的相应因子。

令 $w_i$ 为第一节所选法向位移的 $h$ 阶消矩权，取 $b_i'=k w_i$，并记 $U=\sum_i w_i D_{ii}$。由 (6)，若 $\pm(\langle U\rangle_q-m)>\epsilon/2$，则同号选 $t=\pm\delta k^{-1/5}$，$\delta>0$ 足够小，按 (7)
$$
       \log\langle B(t)\rangle_q
            \ge \delta k^{4/5}\epsilon/3-C_h\delta^2 k^{4/5}
                                      \ge c_{\epsilon,h} k^{4/5}.
$$
这里各因子为正，误差用 $\log(1+x)\ge x-2x^2$ 及 $G_{ii}^I/c\lesssim k^{1/10}$。据[路径侧反射 (2)](carrier.md#放在旧桥另一侧的测试)，在此事件上用 (8) 得到指数小的质量。加回不满足 (2)–(3) 的旧桥，偏差事件质量仍小于任意固定负幂。最后与[反射只用互离块](carrier.md#反射只用互离的块)相同，$U-m$ 的反射范数有界，在偏差事件上用反射后仍可支付其一次绝对误差。原词与 $U$ 的反射范数差至多 $C_h H^{-3h/4}$。按预定 $M$ 取 $h$ 足够大，得 (1)。
