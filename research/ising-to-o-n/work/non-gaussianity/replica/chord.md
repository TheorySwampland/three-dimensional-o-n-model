# 单轴四次能量分解成整圈增量和同圈交错

**研究推导，待复核。** 任意有限零场铁磁单位球面图，$N\ge2$。取[单轴算子](hessian.md)的两个实轴 $X=s^1,Y=s^2$，令 $a_i=X_i^2$，$p=1/N$，$t=p(1-p)$，$\theta=N/2$。对任意对称实矩阵 $H$ 和实列 $d$ 置
$$
        f(a)=(a-p\mathbf1)^{\mathsf T} H(a-p\mathbf1)
                    +d^{\mathsf T}(a-p\mathbf1),\qquad
        \mathcal G(f)=4\mathbb E\left(\sum_i X_iY_i\partial_{a_i}f\right)^2 .
$$
这里 $H$ 在**平方振幅**上作用，与单轴方程中对 $X$ 的 Hessian 要区分。下文的能量恒等式在 $H$ 逐项非负时没有负项。

## 结论

用[固定总量的无色真空圈](../insert/sample.md#真空圈的大小)，各点全部时间固定为一。$L_\gamma$ 是圈 $\gamma$ 的位置时间列，不定标，含零步圈。每圈任选一向，$i(s)$ 是圈时刻 $s$ 所在点。写
$$
   h_{\gamma\eta}=L_\gamma^{\mathsf T}H L_\eta,\qquad
   B=\sum_\gamma h_{\gamma\gamma},\qquad
   b_\gamma=(1-2p)h_{\gamma\gamma}+d^{\mathsf T}L_\gamma .
$$
对一圈在时间上独立积分四个有编号的点 $s,t',u,w$。称两对交错，若从 $s$ 到 $t'$ 的有向开弧中恰有 $u,w$ 之一。置
$$
    C_\gamma(H)=\int_{\gamma^4}
         H_{i(s)i(t')}H_{i(u)i(w)}\,
             \mathbf1_{\{(s,t'),(u,w)\text{ 交错}\}}\,
                    ds\,dt'\,du\,dw .
$$
此定义与朝向无关。时间相同是零测集，位置可以重合。则
$$
  \boxed{\begin{aligned}
     \theta\,\mathcal G(f)
        &=\mathbb E\sum_\gamma b_\gamma^2+
              4t\,\mathbb E\sum_{\gamma\ne\eta} h_{\gamma\eta}^2
                   +\mathbb E\sum_\gamma C_\gamma(H),\\
     \operatorname{Var} f
        &=t^2\operatorname{Var} B+t\,\mathbb E\sum_\gamma b_\gamma^2+
                        2t^2\,\mathbb E\sum_{\gamma\ne\eta} h_{\gamma\eta}^2 .
  \end{aligned}}                                                     \tag{1}
$$
两式中不同编号的和都按有序对取。特别地，若只问单轴四次的 $\operatorname{Var} f\lesssim_N \mathcal G(f)$，且 $H$ 逐项非负，所缺的正是
$$
          \operatorname{Var}B\lesssim_N
          \inf_l \mathbb E\sum_\gamma
                         (h_{\gamma\gamma}-l^{\mathsf T}L_\gamma)^2
              +\mathbb E\sum_{\gamma\ne\eta}h_{\gamma\eta}^2
              +\mathbb E\sum_\gamma C_\gamma(H)                     \tag{2}
$$
对 $N\ge3$ 的上界。确实 $d$ 可任取且 $1-2p\ne0$。这里没有证明 (2) 在三维格上成立。

## 在一枚圈上切两次

每圈独立以概率 $p$ 染为第一色，指示为 $\xi_\gamma$。$a$ 的分布为 $\sum_\gamma \xi_\gamma L_\gamma$。从表中暂时取去圈 $\gamma$ 后第一色的时间记为 $A$，$\gamma$ 从 $s$ 到 $t'$ 的有向弧所占时间列为 $L[s,t']$。对任意多项式 $\Phi$ 有
$$
   \mathbb E[X_iY_i X_jY_j\Phi(a)]
     =\frac1{4\theta}\mathbb E\sum_\gamma
         \int_{\gamma^2}
            \mathbf1_{\{i(s)=i,\, i(t')=j\}}
               \Phi(A+L[s,t'])\,ds\,dt'.                            \tag{3}
$$
这是[分段归还](../coloring/cut.md#把每段并回一根轴)的二标记有限图式。两处各切一次，同一圈的两弧分别带第一、第二色，未切圈仍独立染色。按原实轴规范，每条裸路乘 $1/2$，还须除掉原无色圈的 $\theta$。即使同一停留内两次切开，也由有序单纯形给同样公式。可先取 $N\ge3$ 的证明，所用有限图切分只占两色，故 $N=2$ 也适用。

用 (3) 展开能量，以下只看一枚已定的圈和其余的第一色总量 $A$。暂写 $L=L_\gamma$，
$$
        b=2H(A+L/2-p\mathbf1)+d,\qquad
        y=L[s,t']-L/2,\qquad e_s=e_{i(s)}
$$
其中 $e_i$ 是点的坐标向量。两端导数乘积为
$(e_s^{\mathsf T}(b+2Hy))(e_{t'}^{\mathsf T}(b+2Hy))$。交换 $s,t'$ 后 $y$ 变号，故积分为
$$
          [f(A+L)-f(A)]^2+
              4\int_{\gamma^2}(e_s^{\mathsf T}H y)
                                  (e_{t'}^{\mathsf T}H y)\,ds\,dt'.
$$
后一项恰是 $C_\gamma(H)$。为证，写 $Q=y^{\mathsf T}Hy$，它在时刻环的平方上连续且分片光滑，两次切口相同处的值为 $L^{\mathsf T}H L/4$。有
$$
   \partial_s\partial_{t'} Q=
      -2 H_{i(s)i(t')}+
                  2\delta_{s=t'} e_{t'}^{\mathsf T}H L .
$$
确实 $\partial_{t'}Q=2e_{t'}^{\mathsf T}H y$ 几乎处处，随 $s$ 越过 $t'$ 时 $y$ 跳增 $L$。于是后一项由分部积分等于
$$
    -\int (\partial_s Q)(\partial_{t'}Q)
       =\tfrac12(L^{\mathsf T}H L)^2
                    -2\int_{\gamma^2} H_{i(s)i(t')} y^{\mathsf T}H y .
$$
将 $y$ 表成 $e_u$ 对弧指示减 $1/2$ 的积分，两个指示的中心化乘积在交错时为 $-1/4$，否则为 $1/4$。代回即得所称恒等式。

给定全部圈，整圈增量为
$$
           f(A+L)-f(A)=b_\gamma+
                  2\sum_{\eta\ne\gamma}(\xi_\eta-p)h_{\gamma\eta}.
$$
对平方取颜色平均得到 (1) 首式。次式直接展开
$$
  f(a)=t B+\sum_\gamma b_\gamma(\xi_\gamma-p)+
                 2\sum_{\gamma<\eta} h_{\gamma\eta}
                           (\xi_\gamma-p)(\xi_\eta-p).
$$
给定圈后各个非常数的颜色项正交。所有公式可先在有限图截断零步小圈再作绝对积分极限，因为全部时间的和是固定有限数。

## 三维牛顿平台

取[无色局部平方 (1)](../coloring/square.md#高斯局部平方的误差)的非负外窗 $v$、平滑尺度 $r$ 和算子 $B_r$，$H$ 选成 $B_r$ 在格点定标时间测度上的矩阵，$l_i=v(i/R)/m_R$，$d=-(1-2p)l$。这给[单轴四次测试](hessian.md#牛顿平台上四次函数的能量趋零)，只差固定倍数和常数项。沿 W 的可积牛顿平台，(2) 左侧在先取格距再送 $r\downarrow0$ 后趋于严格正的磁 Wick 平方和方差。其右侧以这个指定的 $l$ 已是 $O(r)$。前两项用所引局部平方。最后一项也可直接用[四访的循环次序](order.md#结论)，交错时四条参考传播边总在两对之间。用 $2ab\le a^2+b^2$ 把两种跨对匹配的乘积拆成它们的平方，得到与[异圈平方和](../coloring/square.md#两种平方的差消去未知的和)相同的 $O(r)$ 上界，常数只多固定的圈数因子。
