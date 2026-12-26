# 随长波尺度变动的小剂量与两端局部律

**研究定理，推导待复核。** 原 GG 任意实质量 $t$，直接在任一连续单侧真空 $\mathbb P_\pm=P_{t\pm}$ 中工作。记 $\Gamma_L$ 为[固定物理读数的位置测度](mosaic.md#位置和读数)，保留热磁联合律，$Y_L(F)=L^{-3}J(F(\cdot/L))$。本页不加点阵。给定**任意** $a=a_L>0$，$a_L\to0$，写 $b_L=a^2L^3$。定义
$$
 \Gamma^\pm=dx\,\mathbb P_\pm,\qquad
     \sigma_\pm=c_e^2w_{t\pm},\qquad
   \mathcal B_\pm(v)=\frac{\|v\|_2^2}{2\sigma_\pm},
       \quad \operatorname{div}v=0,\quad v\in L^2 .
$$
违反约束取无穷。$\sigma_\pm=0$ 时只有零向量代价为零。

## 任意速度的压强上界

固定光滑紧支磁窗 $F$，$U$ 是[位置作用](equilibrium.md#磁窗倾斜下的固定物理读数)，各个局部变量只读热场。则
$$
  \boxed{\begin{aligned}
    &\limsup_L b_L^{-1}\log E_\pm
          \exp\{L^3[aY_L(F)+a^2\Gamma_L[U]]\}\\
    &\qquad\le
     \max_{\eta,v}
      \left\{\langle F,v\rangle+
         \int\eta_x[U_x]\,dx-\int Q_{\eta_x}^*(v(x))\,dx\right\} .
  \end{aligned}}                                                     \tag{1}
$$
极大值的约束为 $\eta_x\in\mathcal D_t$ 几乎处处，$v\in L^2$ 无散。$Q_\eta$ 是[固定热场边缘压力的二次项](thermalface.md#结论)。只用热均值时可按[截面速率 (2)](facetlimit.md#联合速率)换成
$$
     \max_{r,v}\left\{\langle F,v\rangle+
        \int\left[u(x)r(x)-\frac{|v(x)|^2}{2\lambda_t(r(x))}\right]dx
                      \right\},\qquad r_-\le r(x)\le r_+.
$$
其中 $r_\pm=P'_\pm(t)$，作用可直接用 $L^3\Gamma_L[U]=-T(u(\cdot/L))/(2e)$，$u$ 光滑紧支。

证明是[整数放大](parabola.md#联合放大的不等式)在同一只实际物理盒上的应用。对每个 $L$ 及整数 $k\ge1$，(1) 的左侧商在 $a$ 换成 $ka$ 后不减。原格上整个热作用只读模长，给定模长后用角积分的和差核，再用一次 Jensen。可先对有界热柱作用在固定 $L$ 传给连续真空。允许线性增长的作用按[局部指数界 (4)](bulk.md#一份统一实源界)去尾，线性大窗直接用热磁指数界。右端对 $a$ 的固定正倍邻域没有一致于零的要求。

对固定 $d_0>0$ 取 $k=\lfloor d_0/a_L\rfloor$。$ka_L\to d_0$，故用[固定剂量的联合压力](equilibrium.md#磁窗倾斜下的固定物理读数)。局部一致性来自磁、热两个独立系数下的有限凸性和固定参数逐点收敛。最后送 $d_0\downarrow0$，由[先长波后稀释 (3)](facetlimit.md#热磁源与局部选态)即得 (1)。特别此证明不要求 $b_L$ 趋于无穷。

## 联合闭集上界

以下取 $b_L\to\infty$。在任一单侧真空下，$(\Gamma_L,Y_L/a)$ 有速度 $b_L$ 的闭集上界，所用好凸代价为
$$
   \boxed{\quad
     \mathcal J_0(\Gamma,v)=\int Q_{(\nu_x)_T}^*(v(x))\,dx,
       \qquad \Gamma=dx\,\nu_x,\quad I(\nu_x)=0
           \quad\text{几乎处处},\qquad v\in L^2,\quad\operatorname{div}v=0.
     \quad}                                                         \tag{2}
$$
违反约束取无穷。此处 $I$ 是无源的全周期经验率。若 $\Gamma=\Gamma^\pm$，则 $\mathcal J_0(\Gamma^\pm,v)=\mathcal B_\pm(v)$，因为[两端精确系数](left.md#截面及密度)已经确定。

先用[体积大偏差 (1)](equilibrium.md#联合大偏差)知，$\Gamma_L$ 在上述 $I=0$ 的核的紧集之外，对每份避开紧集的闭集有 $b_L$ 速度负无穷的上界。对缩放磁场，用 Maxwell 上界
$$
       E_\pm e^{b_L Y_L(F)/a}
                 \le e^{b_L c_e^2\|F\|_2^2/2}
$$
得强缓增分布的指数紧性和非 $L^2$ 场的局部无穷代价。例如按三维 Hermite 函数的 $L^2$ 标准正交基 $h_k$ 逐个控制坐标不超过 $M(1+|k|)$，按上式求并给 $-cM^2$ 的上对数率。所取集合在强缓增分布中紧，因 Schwartz 有界集的基系数一致快降，坐标逐项收敛即给强收敛。此处线性测试界先在光滑紧支函数得到，再以二阶范数逼近。散度约束直接由守恒。

对有限候选点，在 (1) 右侧逐点取共轭并去掉无散约束，有上界
$$
                     \int\Gamma_t(0,F(x),U_x)\,dx .
$$
这是[热场表示 (8)](thermalface.md#共同极限的热场表示)。故取指数 Markov 的局部上界，按[积分下极限证明](facetlimit.md#紧性及下极限)中分组择优、同核卷积的方法，即得 (2)。具体可取不交分组后对其指示同时卷积，使 $F$ 光滑紧支。$\Gamma_t$ 对热磁两项一起凸且在原点为零，故各卷积权给出的误差仍趋零。上确界只用有界 Lipschitz 热柱与光滑位置权即可。

对闭集，先在磁场的强紧集与上述 $I=0$ 的核的紧集上取有限覆盖。闭集中且磁场在强紧集内的未覆盖部分，在 $\Gamma$ 方向的投影闭且与该核紧集不交，故有负无穷上界。紧子水平及凸性由[同一积分表示](facetlimit.md#紧性及下极限)和 $I=0$ 的约束即得。

## 端态处的开集下界

对任一侧，在该侧的**真实真空**中，任意包含 $(\Gamma^\pm,v)$ 的开集 $\mathcal O$ 满足
$$
        \boxed{\qquad
          \liminf_L b_L^{-1}\log
                \mathbb P_\pm[(\Gamma_L,Y_L/a)\in\mathcal O]
                                           \ge-\mathcal B_\pm(v) .
              \qquad}                                               \tag{3}
$$
故联合上界在两端各自精确。若 $P$ 可微，(2)–(3) 已是全空间的好大偏差原理。热折点处这里未将其它位置核都列为可达。

令 $\Gamma_L^T$ 表只读热边缘。对任意固定热场邻域 $\mathcal U$ 含 $(\Gamma^\pm)^T$，事件 $E=\{\Gamma_L^T\in\mathcal U\}$ 在所取真空中概率趋一。确实[单侧真空遍历性](../gauge/ergodic.md#结论)给平移平均测试的收敛，先取有界连续读数和位置阶梯逼近，一阶矩按局部可积截断，或直接结合体积好率的紧性。

对 $X=J(F(\cdot/L))$，有
$$
               E_\pm[\mathbf1_E e^{aX}]
                    \ge \mathbb P_\pm(E)
                      \exp\left\{\tfrac12 a^2 E_\pm[X^2\mid E]\right\}.
                                                                    \tag{4}
$$
事实上在有限环面先把 $\mathbf1_E$ 换为非负有界热柱权，给定模长用[条件二次下界](joint.md#先固定全部标量模长)，再在带热权的概率上取 Jensen。固定 $L,a$ 传到连续真空后，对热场边缘及以 $e^{aX},X^2$ 加权的两个有限测度共同作柱逼近，即得任意热事件的 (4)。由次高斯四阶界 $E_\pm X^4\le C_F L^6$ 及[长波协方差](../current/boost.md#结论)，得
$$
     \liminf_L b_L^{-1}\log E_\pm[\mathbf1_E e^{aX}]
                       \ge \tfrac12\sigma_\pm\|P_T F\|_2^2 .
$$

若逐次缩小 $\mathcal U$ 到该端热边缘，则此式在两重极限中取等。上界由 (2) 用 $\overline{\mathcal U}$，线性倾斜的尾用 Maxwell 界。缩小后的极大化只允许 $\nu_x=\mathbb P_\pm$，因为 $I=0$ 且热均值达到端点，用[端点刚性](selection.md#可微点与热端点)。因此取等处的唯一磁场为 $v_F=\sigma_\pm P_T F$。于是对 $(\Gamma^\pm,v_F)$ 的给定开邻域，先取充分小的固定 $\mathcal U$，则在 $E$ 内但给定邻域外的倾斜上界与上述最大值之间有严格正间隔。否则按好率和二次下界取聚点即有另一个极大点。再将所取开邻域限制到磁窗 $F$ 的读数与 $\langle F,v_F\rangle$ 之差小于任意 $\delta>0$。在其中撤去指数，送 $\delta$ 至零，得 (3) 对 $v_F$ 成立。对一般有限代价 $v$ 用 $v_F$ 作 $L^2$ 逼近，因投影后的光滑紧支测试在横向子空间稠密。若 $\sigma_\pm=0$，只要取 $F=0$。

同一证明说明，条件于纯热经验律的开邻域、最后缩小到原真空热边缘时，$(\Gamma_L,Y_L/a)$ 的好率是仅在 $\Gamma^\pm$ 处为 $\mathcal B_\pm$、其余无穷。式 (3) 本身不需要这个条件。
