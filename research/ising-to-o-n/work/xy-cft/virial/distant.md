# 两枚负端可以在完全不同的半径

**条件推导，待复核。** 沿用[共同两臂极限](arm.md)的三维最近邻自由 XY 与非零磁场全格距极限。记
$$
        R=\min(|y-x|,|y'-x|),\qquad T=\max(|y-x|,|y'-x|).
$$
则对任意 $1\le h<R$，
$$
      \boxed{\quad \|\Pi_{y+y'}^h-\Pi_\infty^h\|_{\mathrm{TV}}
                      \lesssim(1+\log(R/h))^{-1/2} .\quad}          \tag{1}
$$
常数与 $T/R$ 无关。这里 $\Pi_\infty$ 是同一个两臂律。特别任意给定 $h$，只要两端都离开所有有限集，无需调节它们趋于无穷的相对速度。

## 远近两端的普通桥

由[同阶版本](arm.md#任意两枚远磁腿的共同两臂极限)，只须处理 $T\ge C_0R$，$|y-x|=R$，$|y'-x|=T$，$C_0$ 充分大。由[无穷远三角 (2)](../drift/cone.md#小锥和两端)及 $\theta_R/\theta_T\lesssim(R/T)^\epsilon$，
$$
                           m_Q\asymp M_R=a_T b_R .
$$
这里仍以 $\theta_r=a_r/b_r$ 表荷比。将 $x$ 移动 $O(s)$，$s\ll R$，$m_Q$ 的相对变化至多 $C (s/R)^\epsilon$。确实将两枚负腿逐个平移，用[三角换位 (3)](arm.md#两端宽度与平移)同一计算，移动近端的相对误差至多

$C (\theta_s/\theta_R+s/R)$，移动远端的相对误差至多 $C(\theta_R\theta_s/\theta_T^2+s/T)$。

对普通桥 $\mu_{yy'}$，$U=x+Q_h$，某个 $\eta>0$ 有
$$
             \mu_{yy'}\{\gamma\cap U\ne\varnothing\}
                              \lesssim a_T (h/R)^\eta .             \tag{2}
$$
令 $\delta=h/R$ 充分小，$L=R\delta^{-1/10},\,L'=R\delta^{-1/5}$，取整。若 $T\le10 L'$，由[小盒命中 (1)](../../non-gaussianity/transport/box.md)至多 $C a_R\delta$，而 $a_R/a_T\lesssim(T/R)^2$。若 $T>10 L'$，走出 $y+Q_L$ 后返回 $y+Q_{2R}$ 的比例至多 $C (R/L)^{\eta'}$，由[离开后再回起点小盒 (1)](../amplitude/late.md)。此前则按[单臂前缀 (1)](../axis/exchange.md)将终点换为 $y+L'e_1$，误差至多 $C (L/L')^{\eta''}$，换端后的命中比例已按前一种情形估计。取更小的共同幂次即得 (2)。

在 $V=x+Q_{C's}$ 上，由[普通桥占据 (1)](../amplitude/occupation.md#普通桥的二荷尺度与上占据)
$$
                \int T_V^2\,d\mu_{yy'}\lesssim a_T (s^3 b_s)^2 .
$$
实际时间按每次停留至多一计，终点不在 $V$。故 $\pi_s$ 平均的小孔费用按[同阶计算 (8)](arm.md#小孔及任意宽度的远腿)改成
$$
     \operatorname{av}_{z}\sup_p
         [C(2z-Q)-C^p(2z-Q)]
                   \lesssim M_R (b_s/b_R)(h/R)^{\eta/2} .          \tag{3}
$$

## 保留近外腿作辅助

用[前缀 Gram 展开](barycenter.md#在前缀上积分的-gram-矩阵)。每一步都取近处的 $y$ 作辅助腿，从 $y'$ 作交换。于是分母中的 $G(y,v)\asymp a_R$，$v$ 在 $x$ 的小固定比例 $R$ 盒内；所有只含一枚外腿的输出仍然只含 $y$。其余各项用
$$
      F(Q,2v)\lesssim M_R,\qquad
      F(Q,v+w)\lesssim M_R\theta_{1\vee |v-w|} ,
$$
其中 $w$ 也在同一个盒内。这两式分别是[单远端 (2)](../drift/occupation.md#本地数据)和[任意距离的裂腿 (3)](../pole/history.md#结论)。

具体地，在[同壳 (2)–(3)](meridian.md)中，粗界用辅助表 $y-z+p-w$，近距增益用 $x+y-z-w$。两份含 $Q$ 的输出均按上述两式及 $y-z$ 或 $y-w$ 再交换一次即可。小值集的分母仍含 $y$，故原样保留。异壳时[原式 (4)](barycenter.md#不同壳的真中介)的 $J_1,J_3$ 按新 $M_R$，$J_2,J_4$ 仍按 $a_R$，分母 $B=G_{xz}G_{yw}+O(a_R a_t)$ 不变。由此 (3) 替换[两臂混合 (9)](arm.md#同一批内壳)的最后误差即可。

设 $a=\log(R/h)$。取足够小的固定 $\lambda>0$，将公共壳改为
$$
             (1-2\lambda)a\le\log(s/h)\le(1-\lambda)a .
$$
因 $b_s/b_R\lesssim(R/s)^2$，可令 $4\lambda<\eta/2$。在此批壳上等权时 (3) 的相对误差为 $a$ 的指数小量，二次型的其余代价至多 $C/a$。与两枚负端都在距离 $R$ 的配置作同一混合比较，再用其到 $\Pi_\infty^h$ 的上界，即为 (1)。
