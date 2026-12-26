# 可见折点的环量阈值与最优磁通直径

**研究定理，推导待复核。** 用[光滑磁窗下的极值集](order.md#结论) $\mathcal V(F)$，同样取局部可积的散度 $f$ 并要求有有限费用可行场。$\Pi_T$ 是无散子空间的 $L^2$ 正交投影。记 $g(h)=G(t,h e_1)$，$h\ge0$。定义
$$
 \begin{aligned}
     \Delta_t(h)&=g'_+(h)-g'_-(h) \qquad (h>0),\\
     \omega_t(r)&=\sup_{0<h\le r}\Delta_t(h)/h,\qquad\omega_t(0)=0,\\
     \gamma(F)&=\sup_\Gamma
                \frac{|\int_\Gamma F\cdot dx|}{\operatorname{length}(\Gamma)},
 \end{aligned}
$$
其中 $\Gamma$ 取非空正长度闭折线，$F\in C_c^\infty$。

## 结论

任意两份极值的差只可能在校准梯度模长为 $0<h\le\gamma(F)$ 且 $\Delta_t(h)>0$ 的地方非零。更有
$$
 \boxed{\qquad
       \operatorname{diam}_{L^2}\mathcal V(F)
                 \le \omega_t(\gamma(F))\,\|\Pi_T F\|_2,
                    \qquad
       \lim_{r\downarrow0}\omega_t(r)=0 .
        \qquad}                                                     \tag{1}
$$
这是只用 $\gamma(F)$ 的最优乘子，甚至固定 $f=0$ 也不能降低，按下文的上确界理解。

特别，若 $\gamma(F)$ 严格小于[大荷单位谱底](../current/width.md#结论) $h_*(t)$，则即使给定任意上述散度也有唯一最优场。因为 $g$ 在 $[0,h_*]$ 上恒定。若 $\gamma(F)=h_*>0$ 但 $g'_+(h_*)=0$，仍有唯一性。在一般给定 $t$ 上，全部 $L^2$ 方向的最优场读数之差都是 $o(\|\Pi_T F\|_2)$ 乘方向的 $L^2$ 范数，当 $\gamma(F)\to0$ 时对全部所用 $f$ 一致。

## 按速率计算

由[逐点上、下极值](order.md#按逐点模长取端点)，记 $b=v_+-v_-=\alpha H$，$\alpha\ge0$，$H=F+\nabla p$，则
$$
       \operatorname{diam}_{L^2}\mathcal V(F)=\|b\|_2 .
$$
逐点支撑给 $|b|\le\Delta_t(|H|)$ 于 $|H|>0$，其余处为零。可能的正速率 $h$ 因而至多可数。令 $b_h=\mathbf1_{\{|H|=h\}}b$，则 $b_h$ 无散，由[不变流的速率限制](orbit.md#不变性和轨道限制)得到。且 $b_h\in L^1$，因为 $\int|b||H|<\infty$。由[共同梯度正交 (5)](orbit.md#校准的增长界)，
$$
              h\int|b_h|=\int F\cdot b_h
                                \le\gamma(F)\int|b_h| .            \tag{2}
$$

最后一步用[闭路构造势](../insertion/cycle.md#以路径构造场和势)的无配对情形。具体从原点到 $x$ 用各折线的 $\gamma(F)$ 倍长度减去线积分取下确界，得到全局 Lipschitz 函数 $\phi$，满足 $|F+\nabla\phi|\le\gamma(F)$。下确界由闭路条件和直线回程有下界。利用 $b_h$ 可积，可先对 $\phi$ 在大球截断、再光滑化，故 $\int\nabla\phi\cdot b_h=0$。

于是 $h>\gamma(F)$ 时 $b_h=0$。在剩余速率上 $\alpha\le\omega_t(\gamma(F))$，并有
$$
         \|b\|_2^2
               \le\omega_t(\gamma(F))\int b\cdot H
               =\omega_t(\gamma(F))\langle b,\Pi_T F\rangle .
$$
由 Cauchy 得 (1)。所用乘子有限，因 $g'_+(h)\le 2c_e^2 h$。由[原点精确二次项](../guard/equality.md#结论)及[次梯度版本](../guard/physical.md#结论)，
$$
              g'_\pm(h)=c_e^2w_{t+}h+o_t(h)\qquad(h\downarrow0)
$$
给 $\omega_t(r)\to0$。同样由[大源主项](../insertion/burden.md#结论)和凸差商，单个 $\Delta_t(h)/h$ 在 $h\to\infty$ 也趋于零。

## 圆环取到最优常数

取 $f=0$ 及柱坐标下的光滑磁窗 $F=u(r,z)e_\theta$，其中 $u\ge0$ 光滑紧支于 $r>0$。有 $\gamma(F)=\max u$，用最大处的圆周及其折线近似即得。取 $H=F$，逐点取 $g'_+(u)e_\theta$ 和 $g'_-(u)e_\theta$，零点取零。两份都是 $L^2$ 无散场，且达到逐点支撑等号，故为两端极值。也可由[圆环积分](../current/large.md#恒源压强的旋转)读出。特别有
$$
         \operatorname{diam}_{L^2}\mathcal V(F)^2
                         =2\pi\int r\,\Delta_t(u(r,z))^2\,dr\,dz,
                         \qquad \Delta_t(0)=0,                     \tag{3}
$$
左侧表示直径的平方。零集敏感性完全来自正面积的折点水平集。对任意 $0<h\le r_0$，取一片固定矩形，离轴有余地，用一列 $u$ 在其中取常数 $h$，在任意薄的外带降为零。必要时另添一枚趋于零面积而峰高为 $r_0$ 的光滑小峰。由 $\Pi_T F=F$ 和 (3) 得
$$
          \sup_{\gamma(F)=r_0,\ f=0}
                 \frac{\operatorname{diam}_{L^2}\mathcal V(F)}
                                      {\|\Pi_T F\|_2}
                              =\omega_t(r_0) \qquad(r_0>0).        \tag{4}
$$
因此在 $\gamma(F)\le r_0$ 范围，全部上述散度、全部磁窗的最优场唯一，等价于 $g$ 在 $(0,r_0]$ 可微。这一检验甚至只需无荷圆环。

## 多剂量的总跳幅

令 $\Lambda(s)=\mathcal R_{t,f}(sF)$，$d_s$ 为 $sF$ 的最优场直径。直接保留前述证明中的 $\langle b,H\rangle$，由[整份最优场的斜率差](order.md#结论)得
$$
      d_s^2\le\omega_t(|s|\gamma(F))\,|s|\,
                       [\Lambda'_+(s)-\Lambda'_-(s)] .
$$
故对任意 $r_0>0$，
$$
       \sum_{0<|s|\le r_0}\frac{d_s^2}{|s|}
            \le \omega_t(r_0\gamma(F))
                    [\Lambda'_+(r_0)-\Lambda'_-(-r_0)] .
$$
右侧在 $r_0\downarrow0$ 时趋零。若 $f=0$，由[无散变分式](../current/large.md#结论)及 $G$ 在原点的精确二次项，对固定 $F$ 有
$$
       \Lambda'_\pm(s)=c_e^2 w_{t+}s\|\Pi_T F\|_2^2+o_t(|s|).
$$
确实 $\Lambda$ 的二次项可在对偶式先以任意固定梯度为试值并乘 $s$，送零后再逼近正交投影。下界由 $G(H)\ge c_e^2w_{t+}|H|^2/2$。凸差商给所写结论。因此无荷时 $\sum_{0<|s|\le r_0} d_s^2=o_t(r_0^2)$，包括允许例外剂量趋零的情形。
