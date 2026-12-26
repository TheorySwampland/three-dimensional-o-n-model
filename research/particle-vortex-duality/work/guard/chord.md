# 任意磁盒和曲线的正场横色质量下界

**研究推导，待复核。** 三维最近邻 XY，取临界 $\beta_\chi$，只假设[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)一致有界。全格零场自由态的点积记作 $G(x)$。置
$$
   X_s=\sum_{x\in Q_s}G(x),\qquad a_s^2=X_s/s^3,\qquad
   H_s=1/(s^3a_s),\qquad
   L_s=1+\frac{s}{X_s}
             \sum_{\substack{d\le s\\d\text{ 为二幂}}}\frac{X_d}d .
$$
这里 $a_s$ 用盒和定义，与[单对数下界](dose.md)中按一枚轴向点定义的单位有所区别。以 $m_T$ 记全格第一轴正场中第二色的真实轴向指数质量，以 $m_T^{\rm fr}$ 记矩形自由横截面的时间无限柱反号奇隙。则在所有充分大的 $s$ 上一致有
$$
  \boxed{\quad
        s\,\min\{m_T(H_s),m_T^{\rm fr}(H_s)\}
                  \ge \frac{c}{\sqrt{L_s}\log(2+s)} .
       \quad}                                                       \tag{1}
$$
常数与柱宽无关。中间剂量也可乘任一固定正数。这里不需要预设磁场极限、磁指数或盒和的相对下幂次。以往单对数推导中，邻孔正场达到目标磁化以后还要减去完整体外沿贡献。本页先让外沿在场内，再在同一张图上给已知路径通入一份小剂量。这样外沿只需与**未缩小的**体窗二点比较。

## 在完整图上先放两色

采用[沿路小盒](dose.md#每段内的条件截断质量)。中心 $b$ 在已给贯穿路径 $\gamma$ 上，取 $r=\lfloor\epsilon s\rfloor$。以下只要求 $\gamma$ 从 $b$ 走到 $b+Q_r$ 外，且在 $b+Q_{Cr}$ 中抽路以前，整个图完整，第一轴外场 $w$ 满足 $0\le w\le H_s$。先不施加路径的振幅削弱。在 $D=b+Q_{Cr-2}$ 上把外沿全钉第一轴正向，其诱导场加上 $w|_D$ 记作 $h$。记本图零场单分量核为 $G_D$，有场横向核为 $K_h$，第一轴均值为 $m_h$。取
$$
      f=H_s\mathbf1_{b+Q_r}.
$$
沿从 $b$ 出发的路径到首次走至距 $b$ 为 $\lfloor r/2\rfloor$ 处，按发生位移的坐标取每层一点，记其均匀概率为 $\pi$。

对 $b+Q_r$ 中的点有
$$
       m_h(i)\le C_1 a_{\lfloor Cr/2\rfloor}+C_2 H_s X_{2Cr}
                         \le \eta a_r .                            \tag{2}
$$
首步用[自然强度的局部磁化上界](../../../ising-to-o-n/work/xy-cft/smoothing/bias.md#计数触及小盒的开路)中的全正外沿与内场并界。第二步对任意小的固定 $\eta>0$，先取大 $C$，再取小 $\epsilon$。确实[两尺度盒和上界](../../../ising-to-o-n/work/xy-cft/smoothing/scale.md)给 $a_{\lfloor Cr/2\rfloor}\le C_3 C^{-1/2} a_r$ 和 $X_{2Cr}\le C_4 C^2 X_r$，又 $H_s X_r/a_r=H_s/H_r\le(r/s)^{3/2}$。

在 $D$ 自由图上，零场下的两点积与全格的差至多为全正外沿时两枚磁化的积。具体先把外沿接成同一角，两个内点的点积由 Ginibre 不小于全格。再用[带场纵横核比较](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)，这份点积至多为自由点积加上两枚磁化的积。带场横色核还满足 $2K_h(i,j)\ge 2G_D(i,j)-m_h(i)m_h(j)$。因此
$$
                   K_h(f,\pi)\ge c H_s X_r .                       \tag{3}
$$
事实上每个线点周围半径 $\lfloor r/2\rfloor$ 的格盒都在 $f$ 的支撑里，故完整体积分至少为 $H_s X_{\lfloor r/2\rfloor}$，按盒和倍增与 $H_s X_r$ 同阶。两份误差共至多 $C_5 H_s r^3\eta^2a_r^2$。固定好 $\eta,C,\epsilon$ 即可。这个积分包括近对角，即使在本尺度的分离二点很小时也有效。

## 线的三标签代价

令 $\lambda=\pi/(a_r\sqrt{L_r})$。对 $k$ 属于线点表，按 $\max\{|i-k|_\infty,|j-k|_\infty\}$ 分二进档。有
$$
 \sup_k\sum_{i,j}\lambda_i\lambda_j\,
      g\!\left(\tfrac12\max\{|i-k|_\infty,|j-k|_\infty\}\right)
          \le \frac{C_6}{r^2 a_r^2 L_r}
                           \sum_{d\le r,\ d\text{ 为二幂}} X_d/d
          \le C_6 .                                                \tag{4}
$$
这里 $g$ 取全格零场轴向点积在距离向下取整处的值，支配当前横向核。距离量级 $d$ 的一档至多 $C d^2$ 个有序对，因所选线每层至多一点，且 $g(d/4)\le C X_d/d^3$ 由[二点位置和尺度比较](../../../ising-to-o-n/work/infrared/scale.md)给出。零距离与常数档合并。

在第一轴场 $h$ 中另加第二轴场 $\lambda$。由[线场的逐点相对响应 (1)](../../../ising-to-o-n/work/xy-cft/channel/filament.md#一枚外腿的相对误差)，
$$
       E_{hX+\lambda Y}Y_f\ge c K_h(f,\lambda)
                \ge c\,\frac{H_s}{H_r\sqrt{L_r}} .
$$
这份下界也给 $K_{h+\lambda}(f,\lambda)$，只损失常数。确实如[低损失候选 (2)](slot.md#候选与两种局部图)，先抽显式 $Y_f$ 到实际 $\lambda$ 端的路，余图把两场对齐只增配分，原图归一的代价至多为 $4^{K_{h+\lambda}(h,\lambda)}$。由横向单调性及 Ward，指数至多 $\lambda\cdot m_h\le\eta$。固定 $\epsilon$ 后 $H_s/H_r$ 有正常数下界，$L_r\le C_\epsilon L_s$ 由同一倍增比较可知。

令 $S=\gamma\cap D$。将 $\lambda$ 逐点增加到 $S$ 上同时硬钉第一轴正向，整个 $K_{h+\lambda}(f,\lambda)$ 不减。可由 $K_{h+\lambda}(f,\lambda)=m_{h+\lambda}(f)-K_{h+\lambda}(f,h)$ 直接看出。此时 $\Omega=D\setminus S$ 上来自 $S$ 的场为 $u_i=\beta_\chi\#\{j\in S:j\sim i\}$。把 $f$ 在 $S$ 上的贡献保留，得
$$
          \sum_{i\in S} f_i+
             K^\Omega_{h+u}(f|_\Omega,u)\ge c/\sqrt{L_s}.           \tag{5}
$$
左端两项分别来自已钉点的均值一及其余点的 Ward 等式。这里 $u$ 逐点有界，支撑直径 $O(s)$。

## 从局部接触到指数

给定贯穿及其实际余振幅，按[单对数证明](dose.md#每段内的条件截断质量)在余图中仅保留纵场 $w$，使用独立补开位。用 $B_b$ 记同页的截断质量，体窗为本页的 $f$。在 $b+Q_{Cr}$ 外读出绝对值、外侧开闭及相应的独立位。则
$$
              E[B_b\mid\gamma,p,\text{外记录}]
                    \ge c/[\sqrt{L_s}\log(2+s)] .                  \tag{6}
$$
若 (5) 第一项达到下界的一半，只看路点本身的未削弱绝对值下界。给定外记录后各点的单位绝对正弦有固定均值下界，以 $1+\sum_{i\in S} f_i$ 作分母求和即可。若第二项达到一半，则 $G_\infty(f,f)\le C H_s^2r^3 X_{2r}\le C'$。在 $\Omega$ 中对 $u$ 与 $f|_\Omega$ 用[截断接触 (2)](dose.md#接触簇的体积先截断)，得到右端量级。放回孔内余振幅，用[外记录比较](../../../ising-to-o-n/work/xy-cft/channel/ward.md#余图的局部条件)和同页[补开最后一步](dose.md#每段内的条件截断质量)的截断比较，至多付常数。这个步骤对 $S$ 的形状及余振幅不再有要求。

在半径 $R$ 至 $8R$ 间按[正交场贯穿](dose.md#沿路累积)取 $w=H_s\mathbf1_{Q_{6R}\setminus Q_{2R}}$，$R\ge s$，$C\epsilon$ 预先足够小。两端 $u_0,v_0$ 分别支于 $Q_R,\partial Q_{8R}$。标出贯穿后至少有 $cR/s$ 个互离的 $Cr$ 邻域可用 (6)。把该页各盒条件 Laplace 上界的指数改为 $-c/(\sqrt{L_s}\log(2+s))$，其余两端和标路的二阶估计仅用柱界，故
$$
       K_{u_0+v_0+w}(u_0,v_0)
            \le C\min\!\left(1,\frac{s\sqrt{L_s}\log(2+s)}R\right).
$$
取 $R=\lceil A s\sqrt{L_s}\log(2+s)\rceil$，$A$ 为充分大常数。[同号比和条件穿越](../../../ising-to-o-n/work/xy-cft/smoothing/mass.md#正交端的同号比)给出任意小的单块穿越门槛。其分块证明给全格结论，[自由侧壁处理 (1)](edge.md)给任意矩形柱结论。证得 (1)。

## 只按盒和使用

* 若对 $1\le r\le s$ 有 $X_r/X_s\le C(r/s)^{1+\sigma}$，$\sigma>0$，则 $L_s\le C'$，(1) 只损失单对数。特别可在二进 $s$ 上取 $X_s/s^{1+\sigma}$ 的历史纪录。由[严格三半下界](../../../ising-to-o-n/work/xy-cft/axis/strict.md)，$\sigma=1/2$ 时这些纪录在二进指标上已有正下密度。确实最大值的对数增长至少为 $c\log s$，每一步最多增常数。
* 在全部半径，$X_d\le\min(X_s,Cd^2)$，按 $d=\sqrt{X_s}$ 拆开得 $L_s\le C s/\sqrt{X_s}$。若 $G(x)\gtrsim(1+|x|_\infty)^{-3/2+\delta}$，则 (1) 给 $s\,m_T(H_s),s\,m_T^{\rm fr}(H_s)\gtrsim s^{-1/8+\delta/4}/\log(2+s)$。这里的 $\delta>0$ 可以直接用所引严格三半下界。
* 若只知 $X_s=s^{p+o(1)}$ 且 $p>1$，则 $L_s=s^{o(1)}$。这时 (1) 给 $s\,m_T(H_s)\ge s^{-o(1)}$。同一结论适用于任意随 $s$ 改变的矩形横宽。全格质量另有[状态方程与长度上界](../../../ising-to-o-n/work/lee/equation.md#屏蔽与长距离谱重)给 $m_T\lesssim\rho\lesssim h M/m_T^2$，而 $H_s M(H_s)\asymp s^{-3}$，故 $s\,m_T(H_s)\le C$。按 $H_s=s^{-(3+p)/2+o(1)}$ 的相邻尺度和正场单调性，全格有
  $$
          \lim_{h\downarrow0}\frac{\log m_T(h)}{\log h}
                                    =\frac2{3+p}.
  $$
  无须假定标度场收敛或盒和具有固定倍率极限。此处未给出固定剂量时同阶的正下常数。
