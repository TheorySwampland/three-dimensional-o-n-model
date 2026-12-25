# 平移平均后改变试验键的长度

研究推导，待复核。三维最近邻零场 XY，以下点积均取自由态。假设 $\beta_\chi<\beta_c$，在该开区间内取温度。用 $e=e_1$，记
$$
 C_{x,s}=\cos(\theta_x-\theta_{x+se}),\quad
 G(x)=\langle z_0\bar z_x\rangle,\quad g(s)=G(se),\quad
 B_R=\sum_{x\in Q_R} G(x)^2 .
$$
对 $0\le s\le R$ 置
$$
       L_R(s)=\sum_{x\in Q_R}\operatorname{Cov}(C_{0,s},C_{x,R}).
$$
这是对同一组非负耦合做一阶响应，只把试验的两端从重合逐步拉开。所有被加项非负。下文只用有限窗，避免大键长下交换平移求和与温度导数。

## 必要的放大

对任意闭温区 $[a,b]\subset(\beta_\chi,\beta_c)$，有
$$
 \boxed{\qquad
    L_R(R)\ge c B_R,\qquad
    \int_a^b R^{3/2}\frac{L_R(1)}{L_R(R)}\,d\beta
                 \le \frac{C}{\sqrt{B_R(a)}}=o(1/\log R).
       \qquad}                                                      \tag{1}
$$
常数可依赖温区。因而在开温带中几乎每处，沿一列二进 $R$，
$$
 \begin{aligned}
  R^{3/2}\log R\,L_R(1)&=o(L_R(R)),\\
  R^{1/2}\log R\,L_R(1)&=
       o\left(\max_{0\le s<R}[L_R(s+1)-L_R(s)]\right).
 \end{aligned}                                                       \tag{2}
$$
第一式也允许把左边的 $Q_R$ 换成全格。两式都可在任一给定闭温区上用同一列 $R$ 覆盖一组满测温度。特别，若能在开温带的正测集上，把全长的 $L_R(R)$ 控制为最短试验键的全格响应乘 $O_\beta(R^{3/2}\log R)$，就能排除开温带。这仍是待证判据。

记 $v=Re$。由[两次换层中用到的四点不等式](lift.md#一条与两条)，
$$
 \operatorname{Cov}(C_{0,R}, C_{x,R})
    \ge \tfrac12\left(G(x)^2-G(v-x)G(v+x)\right)-g(R)^2 .
$$
取充分小的固定 $\delta>0$，当 $|x|_\infty\le\delta R$ 时，有
$$
             G(x)\ge 4g(\lfloor R/2\rfloor),\qquad
             G(v\pm x)\le g(\lfloor R/2\rfloor).
$$
确实由[坐标位置比较](../../../ising-to-o-n/work/infrared/scale.md)先用 $g(\lceil3\delta R\rceil)$ 从下估计左侧，再用[逐点尺度比较 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)即可。以下只看充分大的 $R$。故该小盒的每一项至少为 $G(x)^2/4$。而 $B_R\le C_\delta B_{\lfloor\delta R\rfloor}$，因为外层各项至多 $g(\lfloor\delta R\rfloor)^2$，内盒再缩三倍的各项至少为同一值。得到 (1) 的第一项。

记 $L_R^\infty(1)$ 为全格平移和。把原点平移到长键的一端，有
$$
         L_R^\infty(1)\le
       \sum_{f\ \text{真键}}\operatorname{Cov}(C_{0,R},C_f).
$$
同时由 Ginibre 和上段，
$$
             L_R(R)\ge c'\left[B_R(a)+R^3 g_\beta(R)^2\right] .
$$
其中 $R^3g_\beta(R)^2$ 只需把 $B_R$ 限在 $Q_{\lfloor R/3\rfloor}$。在有限自由盒中以 $g_{\beta,\Lambda}(R)$ 代替 $g_\beta(R)$，真键和是 $\partial_\beta g_{\beta,\Lambda}(R)$。故用非负性和 Fatou 得
$$
 \int_a^b\frac{L_R^\infty(1)}{L_R(R)}\,d\beta
   \le C\int_0^1\frac{dt}{B_R(a)+R^3 t^2}
   \le \frac{C'}{R^{3/2}\sqrt{B_R(a)}} .
$$
[倒数和 (2)](../../../ising-to-o-n/work/infrared/inverse.md#结论)给 $B_R(a)/\log^2 R\to\infty$，证完 (1)。取使乘以 $\log R$ 后的积分可和的二进子列即得 (2) 第一式。再用 $L_R(0)=0$ 望远镜即得第二式。对数增益在此来自始终保留 $B_R(a)$，只用两个相距 $R$ 阶的端点块会丢掉这项。

## 齐次正场的同一比较

另取沿第一轴的齐次正场，热力学磁化写作 $M=M_\beta(h)$，记
$$
       d(s)=\langle C_{0,s}\rangle_h-g(s).
$$
在假设温带的几乎每个温度上，对充分小的二进场，取 $1<p<3/2$ 使 $g(r)\le C r^{-p}$，再令 $r=\lceil(2C/M^2)^{1/p}\rceil$。则
$$
 \boxed{\qquad
      \max_{0\le s<r}[d(s+1)-d(s)]
             \ \ge\ c_\beta
           \frac{M^{-2+2/p}}{\log^3(1/h)}\ d(1).
                 \qquad}                                          \tag{3}
$$
事实上 $d(r)\ge M^2/2$，因为正场纵向截断二点及横向二点非负。于是最大增量至少为 $M^2/(2r)$。再用[正场能量预算](rotation.md#对温带的判据)的 $d(1)\le C_\beta hM\log^3(1/h)$ 和 $h\le C M^3$。这里用到[严格幂](../xy/endpoint.md)，并且因[五次方场界](../../../ising-to-o-n/work/xy-threshold/field.md)，放大因子至少是场强倒数的一个正幂。

## 一维齐次链的限制

(1) 所需的反向比较不能只依靠平移不变、反射正性和一条键与长键同向。在任意固定有限 $\beta>0$ 的一维全格自由态中，仍按上面有限平移和定义 $L_R$。令 $q=I_1(\beta)/I_0(\beta)$、$t=I_2(\beta)/I_0(\beta)$。有
$$
        L_R(1)= Rq^{R-1}\left[(1+t)/2-q^2\right],\qquad
        L_R(R)\ge (1+t^R)/2-q^{2R}.
$$
这是因为键角差独立，单键与区间不交时协方差为零，落入区间时先积去其余 $R-1$ 个角差。第二式只留同一长键与自身的协方差。因此两者比值按指数增长。该例没有三维假设温带的二点下界。要应用 (2) 必须利用更具体的三维信息，尤其长距离仍有足够大的点积。
