# 微小近场与任意分离目标的磁预测上界

**研究推导，待复核。** 取三维零场最近邻铁磁单位球面模型，固定有限 $N\ge3$。采用[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，先取该温度的偶周期热力学极限，再在 W 和[可积二荷纪录](../polar/moment.md#极限的乘积)的共同子列上取格距极限。用[联合极限](../frequency/residual.md#等式)的单位
$$
 X_R(i)=\sqrt{2/g_R}\,s_i,\qquad
 D_R(i)=\frac{s_i s_i^\top-I/N}{b_R},\qquad
 [M]_0=M-\frac{\operatorname{tr}M}N I .
$$
窗求和含 $R^{-3}$。单色极限磁核 $G$ 允许任意正 Yukawa 混合，极限张量是
$D=\alpha{:XX^\top:}_0/2+E$，$E$ 独立于高斯场 $X$。不假定 $b_R/g_R$ 有正下界。

## 结论

取根 $y_R/R\to y$ 和一批目标格点 $B_R$。要求有一张固定的连续坐标平面，使根和目标在两侧且均和该面保持正的宏观距离。可先取各 $B_R$ 有限。置
$$
 m_R=\mathbb E[X_R(y_R)\mid s_{B_R}],\qquad
 D_R^B=\mathbb E[D_R(y_R)\mid s_{B_R}],\qquad \theta=N/2 .
$$
$P_R(B_R)$ 是从根到自身的[普通根闭迹](../plateau/hit.md#命中盒子的常数)命中目标的概率。则
$$
 \boxed{\qquad
       \limsup_R\limsup_{\rm vol}
          \left(\frac{P_R(B_R)}{b_R}
                       -\theta\alpha\,\mathbb E(m_R^1)^2\right)\le0 .
       \qquad}                                                      \tag{1}
$$
这里 $m_R^1$ 为任一固定实轴上的分量。无需先证明给定目标的磁预测是线性预测。

还有一项可扣除。固定实单位向量 $n$，取任意 $s_{B_R}$ 可测的单位向量 $v_R\in n^\perp$。则 (1) 中的 $\theta\alpha\,\mathbb E(m_R^1)^2$ 可以换成
$$
       N\mathbb E\left[
           \frac\alpha2(v_R\cdot m_R)^2-v_R^\top D_R^B v_R
                 \right].                                           \tag{2}
$$
例如在 $n^\perp$ 压缩 $D_R^B-\alpha m_Rm_R^\top/2$ 后取最大特征方向。若 $v_R$ 确定，(2) 由旋转不变性恰给 (1)。

## 局域强度和磁平移

先取固定实数 $t>0$。取非负光滑窗 $f$，支撑在分面和根之间，与两者均分离。令 $W_R=e^{t n\cdot X_R(f)}$，$\langle\cdot\rangle_t$ 表乘 $W_R$ 后的概率期望。选两个坐标格面逼近两张固定平面。近根的一张 $\Pi'$ 隔开根和 $f$，远根的一张 $\Pi$ 隔开 $B_R$ 与 $f$ 及根。周期图上各面也带相对的另一张面。记
$$
 U_R=\mathbb E[W_R\mid s_{B_R}],\quad
 M_R=\mathbb E[W_R X_R(y_R)\mid s_{B_R}],\quad
 A_R=\mathbb E[W_R D_R(y_R)\mid s_{B_R}] .
$$

以下选 $f=f_\delta$，支在朝向 $\Pi$ 平移 $3\delta$ 后的根的 $\delta$ 球内，规范为
$$
                     (G*f_\delta)(y)=1,\qquad
                       G(f_\delta,f_\delta)\to0 .
$$
具体地，先用固定光滑概率密度的缩放。由短距上界 $G(r)\le C r^{-\rho}$，$\rho<3/2$，磁方差为 $O(\delta^{-\rho})$。而 $G(4\delta)\gtrsim1/\delta$，由 Yukawa 测度在某个有界区间有正质量。故规范后满足两项要求。

按先热力学、再格距、最后 $\delta\downarrow0$ 的顺序，在任意固定 $t$ 下有
$$
 \begin{aligned}
     U_R&=1+o_{L^1}(1),\\
     M_R&=m_R+t n+o_{L^1}(1),\\
     A_R&=D_R^B+\frac\alpha2
       [t(nm_R^\top+m_Rn^\top)+t^2 nn^\top]_0+o_{L^1}(1).
 \end{aligned}                                                      \tag{3}
$$
这里是关于零场律的范数，未作条件配分的除法。

详证 (3)。先固定 $f$。在条件期望里用根附近的概率平滑窗 $\varphi_\epsilon$ 替代点端。若 $Y_R$ 为点端和平滑端之差，先在 $\Pi'$ 上预测，得
$$
 \|\mathbb E[W_R Y_R\mid s_{B_R}]\|_1
    \le \|W_R\|_2\,
            \|\mathbb E[Y_R\mid s_{\Pi'}]\|_2 .
$$
前者有界，由非负磁窗的高斯矩上界。后者在格距极限后送 $\epsilon\downarrow0$ 趋零，由[镜像平方的连续性](../plateau/hit.md#二荷只在反射后平滑)。取 $W_R=1$ 的同一估计适用于预测本身。对固定半径、窗和根，整面预测从周期图换成全格预测按[真面极限](../positive/gain.md#一点的两种预测)进行，即用局部连续测试逼近，二阶范数用反射平方。以下只涉及固定窗，或在此估计后才去掉平滑。

在 $\Pi$ 上写磁点预测为 $p_R(x)$，张量点预测为 $C_R(x)$，均指零场。记该面的连续反射为 $\vartheta$，置
$$
 d(x)= (G*f)(x)-(G*f)(\vartheta x),\qquad V=G(f,f),
 \qquad B=(f,f^\vartheta)_G .
$$
[真面条件高斯律及余张量的条件独立](../positive/mirror.md#张量余项的条件独立)给出以下极限计算。在任一所需的共同极限中，$p_R(x)$ 趋于高斯 $p(x)$，协方差核 $G(x-\vartheta x')I$，$C_R(x)$ 的极限记为 $C(x)$。$\mathbb E[W_R\mid s_\Pi]$ 的极限为
$$
                     L=\exp\{t n\cdot p(f)+t^2(V-B)/2\} .
$$
在 $\Pi$ 上预测 $W_R X_R(y_R)$ 及 $W_R D_R(y_R)$，所得两极限分别是
$$
  L\big(p(y)+t d(y)n\big),\quad
  L\left\{C(y)+\frac\alpha2
     [t d(y)(np(y)^\top+p(y)n^\top)+t^2 d(y)^2 nn^\top]_0\right\}.  \tag{4}
$$
具体地，在固定平滑下，条件磁协方差为 $G(x-x')-G(x-\vartheta x')$ 乘颜色单位矩阵。外场只把条件磁均值平移 $t d(x)n$，故无迹磁平方的变化正是 (4) 的两项平滑后求和。独立余项的条件均值不变。这里先用有限网格的平滑磁窗逼近 Wick 平方，再用局部平方可积和跨面正距去掉磁平滑，如[二次预测](../positive/gain.md#可积时的条件方差)所述。指数可先截断，由固定窗的磁指数矩及张量高矩放开。最终送根的平滑半径到零时，右侧由跨面核连续性及 $d$ 在根附近连续即得点式。上述共同收敛也允许对 (4) 和未倾斜预测的差取一阶范数，由固定平滑的高矩及去平滑时的一阶估计即可。

现在 $f=f_\delta$，令 $\delta\downarrow0$。因 $0\le B\le V\to0$，$L\to1$ 于任意有限阶范数，且 $d(y)\to1$。$p(y),C(y)$ 的二阶范数由固定面 $\Pi$ 的镜像核控制，与 $\delta$ 无关。故 (4) 的误差在 $L^1$ 趋零。再用到 $B_R$ 的条件期望收缩，得到 (3)。这是单份 $\Pi$ 的计算，不要求不同法向的真面潜在变量有任何识别。

## 先扣去不带目标的场效应

在有限周期图上，记 $U_t^\circ/N$ 是 $t$ 场下不接场腿的单分量根路径质量，目标暂不作条件。因为只有 $n$ 方向的场，按[实向量场的空轴等式](../../continuity/real-wick.md#被标记的一条路)，
$$
               U_t^\circ=N\langle(a\cdot s_{y_R})^2\rangle_t
                       \quad (|a|=1,\ a\perp n).
$$
给定 $s_{B_R}$ 后把进入目标的边当作外场，同样定义不接任何场腿的质量 $U_{t,B}^\circ/N$。在未给定时用倾斜律平均，差
$U_t^\circ-\langle U_{t,B}^\circ\rangle_t$ 正是避免接场腿而命中目标的质量。普通根路逐条和零场相比，得
$$
        \mathbb E W_R\,\big(U_t^\circ-\langle U_{t,B}^\circ\rangle_t\big)
                         \ge P_R(B_R).
$$
确实先把场指数展开，未标记处完全照旧。在给定目标的项中去掉条件配分，剩下的正是避目标的根路。对每条命中路，按零场配对和沿路的实际时间取出它后，余图只增加实场指数，并有翻号对称，所以未归一的余图积分至少为原值。也可直接用 $f\ge0$ 和 $n$ 轴上的非负偶展开，只保留无场腿项。

取任一给定目标可测的单位向量 $u_R$，使 $u_R\perp M_R$。给定目标及倾斜后在此方向的根均值为零，实向量协方差界给
$$
                 P_R(B_R)/b_R\le
       N\mathbb E\big[a^\top A_R a-u_R^\top A_R u_R\big].            \tag{5}
$$
这一步同时消去了标量 $U_R/N$。对于分离的目标，$m_R,D_R^B$ 有一致二阶界，只需先投到 $\Pi$。

## 借近场指定横向

给定 (2) 中的 $v_R$，用
$$
 u_R=\frac{(n\cdot M_R)v_R-(v_R\cdot M_R)n}
           {\sqrt{(n\cdot M_R)^2+(v_R\cdot M_R)^2}},
$$
分母为零取 $v_R$。这恰使 (5) 可用。将 (3) 代入 (5)，无迹投影的标量在两份单位向量上相消。第一份的平移量因 $a\perp n$ 消失，且 $\mathbb E D_R^B=0$。第二份使用
$$
       [u_R\cdot(m_R+tn)]^2-(u_R\cdot m_R)^2
                                      \ge -(u_R\cdot m_R)^2 .
$$
所以对于每个固定 $t$，(5) 给出 (2) 的上界加 $o(1)$，其中暂以 $u_R$ 替代 $v_R$。最后送 $t\to\infty$。按 (3) 和 $m_R$ 的一致紧性，$u_R-v_R\to0$ 依概率。$\|D_R^B\|$ 及 $|m_R|^2$ 都一致可积，后者由 $\Pi$ 磁点预测的高斯极限及二阶矩收敛，再用条件 Jensen。故可换回 $v_R$，完成证明。

## 余张量的可测部分

例如 $B_R$ 包含一座固定开盒 $B$ 的所有格点。记 $\mathcal E_B$ 是 $B$ 内光滑紧支测试的余张量产生的资料。令
$$
       h=\limsup_R\limsup_{\rm vol}\mathbb E(m_R^1)^2,\qquad
       p=\liminf_R\liminf_{\rm vol}P_R(B_R)/b_R .
$$
则对任意实对称无迹 $T$，
$$
          \boxed{\qquad
         \|\mathbb E[E_T(y)\mid\mathcal E_B]\|_1
              \le C_N\|T\|_{\rm HS}\,(2\theta\alpha h-p).
            \qquad}                                                 \tag{6}
$$
左边用平滑预测的二阶极限定义，存在性由跨面反射平方及条件投影的收缩性。为证此式，先取 $T=aa^\top-cc^\top$，其中 $a,c$ 正交且都在 $n^\perp$。在 $\mathcal E_B$ 的任一事件上取 $v=a$，补集取 $v=c$。格点可用盒内磁窗的局部平滑平方及张量窗读出余项，先取有限表的连续逼近，再近似任一所需事件于概率，使用有界误差与上述一致可积性。更具体地，可先取联合律的连续集，再用可数紧支表生成全部事件。在 (2) 右侧用 $(v_R\cdot m_R)^2\le(a\cdot m_R)^2+(c\cdot m_R)^2$，其均值上极限至多 $2h$。另一项用根处反射平滑再去掉条件期望。由 $E$ 和磁场独立，磁 Wick 平方贡献为零，剩下的正是该事件与 $E_T(y)$ 的配对。取条件均值为正的事件即可，因为 $E_T$ 中心。一般 $T$ 在特征基中按对角差分解，每次都能另选相应 $n$，即得 (6)。

若 $B_R$ 就取一座宏观半径 $r$ 的小方盒，和根的距离保持一定正下界，则由[任意块与半空间的最大相关](../../continuity/maximal.md#半空间与有限厚度观测)有 $h=O(r)$。事实上在固定分面 $\Pi$ 上的磁预测二阶范数有界，用方盒测试和此面配对即可。于是 (6) 左侧也是 $O(r)$。它给出的是条件预测的一阶范数，不自动控制以任意非有界盒内读数作测试的误差。
