# 由局部热场读出零动量留数的质量测度

**研究定理，推导待复核。** 用[任意偶周期上的局部平衡](unrestricted.md)，固定实质量平方增量 $t$，写
$$
        \sigma(t)=c_e^2 w_{t+},\qquad
        c_e=e/(2\pi),\qquad h(t)=h_*(t).
$$
右侧为[连续恒源二次系数](../guard/equality.md#结论)与[起压半径](../current/width.md#结论)。前者随 $t$ 不减，后者不增。以下读取的是这两个**整条质量曲线的分布导数**，保留可能的跳点。

## 两种实验

取一份实光滑紧支热窗 $\eta(x)$，方向和位置任意。写 $Y_L$ 为单位长波磁通，$T_N$ 用共同加法中心。给定固定 $\alpha>0$，取两种实际归一律中的一种。

* 无荷真空按 $\exp\{\alpha L^3 Y_L(F)\}$ 归一倾斜。$F=u(r,z)e_\theta$ 是柱坐标下光滑紧支的圆环窗，支在 $r>0$，$u$ 可取实值。记 $H(x)=F(x)$。
* 不加磁窗，以互离点荷实现散度 $\alpha f$，$f$ 为径向紧支中性面积增长测度，按点阵自身配分归一。记 $B(x)$ 是 $f$ 的 Coulomb 场，
    $$
          B(x)=\frac{f(B(0,|x|))}{4\pi |x|^2}\frac{x}{|x|}.
    $$
    它有界紧支。具体也可只用[单位荷的实现](../current/transport.md#只用单位荷实现任意面积增长极限)。

以 $\mathbb E_{\alpha,t}$ 记实际归一的期望，$\mathbb E_{0,t}$ 为同质量无荷、无源真空。取量
$$
      R_\alpha(t;\eta)=\lim\frac{1}{2e L^3}
                 (\mathbb E_{0,t}-\mathbb E_{\alpha,t})
                                      T_N(\eta(\cdot/L)).
$$
极限按[点阵大偏差](equilibrium.md#联合大偏差)的次序，也可在选定的连续聚点先读取同一面积表。对每个固定 $\alpha$，在几乎所有 $t$ 上极限存在且与原周期选取无关，分别为
$$
      \boxed{\quad R_\alpha(t;\eta)=
        \begin{cases}
          \displaystyle\int\eta(x)\,\partial_t G(t,\alpha H(x))\,dx,
                         &\text{圆环},\\[3pt]
          \displaystyle-\int\eta(x)\,\partial_t A(t,\alpha B(x))\,dx,
                         &\text{径向散度}.
        \end{cases}\quad}                                          \tag{1}
$$
在同样的 $t$ 上，这一热读数的随机版本也以体积速度指数集中并收敛所有固定次矩。可减去真空期望，或在独立真空样本中读出第一项。特别 (1) 在 $\eta\ge0$ 时非负。

## 不需测试本身具有对称性

在圆环实验，取 $g_t(h)=G(t,h e_1)$。用 $g'_{t,+}$ 沿 $F$ 方向取各点极大化磁密度，在零处取零。这给一份无散场，因切向系数不读角度。故[圆环公式](../current/large.md#恒源压强的旋转)在给定 $\alpha$ 时直接由 $H_\alpha=\alpha F$ 校准，所有极值都在几乎每点达到同一 Fenchel 等号。由[局部切态的磁均值约束](equilibrium.md#各处的局部切态)，任一零代价测度的 $\nu_x$ 必满足
$$
               \nu_x\in\mathcal K(t,\alpha H(x),0).
$$
根据[恒源热次梯度](selection.md#导数公式)，它的热系数 $r_{\nu_x}$ 位于 $t'\mapsto P(t')+G(t',\alpha H(x))$ 在 $t$ 的次梯度区间。该函数实轴上有限凸。

径向散度实验中，[球面通量的唯一性](../current/concentric.md#径向散度)给唯一最优场 $\alpha B$。于是 $\nu_x\in\mathcal K_{\alpha B(x)}(t,0)$。由[指定磁通的热斜率](slice.md#局部联合律)，其热系数位于 $t'\mapsto P(t')-A(t',\alpha B(x))$ 在 $t$ 的次梯度区间，也是有限凸函数。

固定 $\alpha$。由 Fubini，几乎每个 $t$ 上，对几乎每个 $x$ 相应区间都是单点，同时 $P$ 在 $t$ 可微。故 $\int \eta r_{\nu_x}$ 对整个零集相同，无须知道宏观磁场或各 $\nu_x$ 全部唯一。按[局部响应](equilibrium.md#实际局部响应)中零集取等的论证，$-T_N(\eta(\cdot/L))/(2eL^3)$ 的实际读数集中到该值。这里可以先用积分一的固定平滑小窗读热场，再乘 $\eta$ 取位置平均。与直接读数只差物理幅度 $O(L^{-1})$ 的热测试，按[联合实源界 (2)](bulk.md#一份统一实源界)和固定磁源的 Cauchy 估计，差超过任意正容差是超指数小事件。尾部同样给全部矩收敛。减去 $P'(t)\int\eta$ 得 (1)。这也解释了为什么 $\eta$ 无须轴对称或径向。

## 先取得真实响应再稀释

在固定 $\alpha$ 下以 (1) 的几乎处处值定义局部有限符号测度 $R_\alpha(t;\eta)\,dt$，随后送 $\alpha\downarrow0$。沿全部实质量轴，对连续紧支测试有
$$
  \boxed{\begin{aligned}
       \alpha^{-2} R_\alpha^{\rm ring}(t;\eta)\,dt
          &\ \rightharpoonup\
                  \tfrac12\left(\int\eta |H|^2\right)d\sigma(t),\\
       \alpha^{-1} R_\alpha^{\rm radial}(t;\eta)\,dt
          &\ \rightharpoonup\
                        \left(\int\eta|B|\right)d(-h)(t).
  \end{aligned}}                                                     \tag{2}
$$
在 $\sigma(t)$ 有正下界的任意开区间内，还有
$$
       \boxed{\qquad
       \alpha^{-2} R_\alpha^{\rm radial}(t;\eta)\,dt
          \ \rightharpoonup\
                      \tfrac12\left(\int\eta |B|^2\right)d(-1/\sigma)(t).
          \qquad}                                                    \tag{3}
$$

事实上 $G(t,h)$ 与 $-A(t,b)$ 是不减函数，在各参数紧集又局部 Lipschitz，因为它们分别是上述两个凸函数减 $P$。故 (1) 中在 $t$ 上的导数已捕获整份有限 $\alpha$ 的分布导数。对除以相应 $\alpha$ 幂后的原函数，分别用[恒源和密度二次项](../guard/equality.md#结论)及[密度代价的一次项](../current/dilution.md#距离费用)得逐点极限。各自有局部可积的共同控制，磁源用 $c_e^2|H|^2/2$，径向一次用 $C(|B|+|B|^2)$，二次用 $|B|^2/(2\sigma)$。先对光滑测试分部积分，即得所述弱极限。非负 $\eta$ 时左右都是正测度，紧集上的质量又由稍大区间端值有界。任意实 $\eta$ 取两份非负测试的差即可。

例如 $d\sigma$ 在某个 $t_*$ 有原子，则 (2) 中圆环热响应在该点的极限原子质量正是 $\tfrac12\int\eta |H|^2$ 乘 $\sigma$ 在该点的跳幅。此处跳幅按质量曲线两侧的极限值，未用 $w_{t_*-}$ 替代质量趋近时的左极限。以上按先固定 $\alpha$ 取得几乎处处真实响应、再考察测度极限的次序，没有断言每个 $t$ 的逐点稀释微分都存在。
