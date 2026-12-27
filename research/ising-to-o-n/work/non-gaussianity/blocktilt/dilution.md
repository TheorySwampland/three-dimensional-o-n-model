# 任意磁窗在实场后的高荷下界

**研究推导，待复核。** 有限零场铁磁单位球面图，固定有限整数 $N\ge2$。各点可有确定非负半径，吸收入端窗及相互作用。取非负实窗 $f,w$，写
$$
          z=X+\mathrm iY,\quad L=\pi[z_f\bar z_w]>0,\quad
          V_f=\pi|z_f|^2,\quad
          D_{f|w}=V_w-\frac{\pi[z_f z_w\bar z_w^2]}{2L}.
$$
这是[局部亏损](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)的规范。下面把真点的整数荷下界用于整张非负窗。$V_fD_{f|w}/L^2$ 很小时亦可直接用[趋一的误差界](../frame/orient.md#结论)。

## 有限图结论

整数 $p\ge1$，$b_p=\binom p2$ 暂表次数。对 $t\ge0$，下标 $t$ 表在原图按 $\exp(2\sqrt t X_w)$ 倾斜。设 $\mu=\pi_t X_f$。有
$$
 \boxed{\begin{aligned}
       \pi_t z_f^p
            &\ge c_p\,\frac{\mu^{p^2}}{(\pi_t |z_f|^2)^{b_p}},\\
       \frac{\pi[z_f^p\bar z_w^p]}{p! L^p}
            &\ge c'_p\left(1+
               \frac{\min(V_f D_{f|w},V_w D_{w|f})}{L^2}
                                       \right)^{-b_p}.
          \end{aligned}}                                             \tag{1}
$$
常数只依赖 $p$。尤其不要求窗内各点的局部亏损彼此可比。以往[真点的角荷 (2)](../../embedding/charge-axis.md#整数电荷的二次幂下界)只给第一行在单点上的相应下界。第二行的 $p=2$ 即所引局部亏损比较。

## 固定半径后逐次应用双角比较

给定全部平面外坐标，在剩下的圆周图上读条件真实磁矩，用帽号表示。把实场画成接一个共同定角点 $o$ 的正边，$o$ 处半径为一。也可把它作为普通点积分，同时从 $o$ 添足反号荷。记
$$
        h_j=\widehat\pi_t[z_f^j],\quad h_0=1,\qquad
                   v=\widehat\pi_t[|z_f|^2].
$$
对于任意 $j\ge1$，
$$
           (h_j h_1)^2
             \le h_{j+1}\,\widehat\pi_t[z_f^j\bar z_f]
             \le C_j h_{j+1}h_{j-1}v .                            \tag{2}
$$
首式将 $h_j$ 及 $h_1$ 的 $j+1$ 枚实际位置分别展开。对每一对实际表 $I,i$，由[双角平方](../../embedding/charge-axis.md#整数电荷的二次幂下界)的同一展开，任意两种整数角荷 $A,B$ 的余弦期望满足
$$
             C(A)^2 C(B)^2\le C(A+B) C(A-B).
$$
事实上双角展开中用 $A+B,A-B$ 作为两份三角积分的指标后逐项 Cauchy 即得。取 $A=\sum_{l\in I}\delta_l,\ B=\delta_i$，两边保留实际半径，即使 $i$ 也在 $I$ 中也不撤去其因子。先开方再按全部窗权求和作 Cauchy，得到 (2) 首式。次式利用附加点 $o$，固定角矩就是 $j$ 枚正 $f$、一枚负 $f$、$j-1$ 枚负 $o$ 的零场荷矩。与空背景作[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)，指定这枚负 $f$，伙伴只能是某一枚正 $f$。将位置权求和即得第二式。条件图内所需的两个因子分别是 $v,h_{j-1}$，没有换到条件图的另一种场强。

在 $h_1>0$ 时，(2) 给所有 $h_j>0$，且相邻商满足
$$
       h_{j+1}/h_j\ge C_j^{-1}(h_1^2/v)\,(h_j/h_{j-1}).
$$
迭代得 $h_p\ge c_p h_1^{p^2} v^{-b_p}$。$h_1=0$ 时由非负性，$v=0$ 时把右端定义为零。最后在加场后的真实半径分布上平均。用 Hölder 于
$$
          h_1\le C_p h_p^{1/p^2} v^{b_p/p^2}
$$
及 $1+b_p\le p^2$，得到 (1) 第一行。

## 撤场和选取场强

[实际磁场的一行](../frame/orient.md#先把实场下的整根向量定住)和[同号端撤场](../frame/orient.md#同号端撤场)给
$$
       \mu\ge\frac{\sqrt t\,L}{1+tD_{f|w}},\qquad
       \pi_t z_f^p\le t^{p/2}\frac{\pi[z_f^p\bar z_w^p]}{p!}.
$$
两项只用[两荷平面源](../../continuity/cone-source.md#两个独立荷源及定向作用)及实场零点，圆周图同样成立。另有
$$
                         \pi_t |z_f|^2\lesssim V_f+tL^2 .
$$
确实所引[实角指数界 (4)](../frame/orient.md#先把实场下的整根向量定住)对 $\pm X_f,\pm Y_f$ 均给 $\pi_t e^{s(\cdot)}\le\exp(s\sqrt t\,L+s^2 V_f/4)$ 于 $s\ge0$，取 $s=(V_f+tL^2)^{-1/2}$ 比较偶部即可。故任取 $t>0$，
$$
           \frac{\pi[z_f^p\bar z_w^p]}{p!L^p}
             \gtrsim_p
              (1+tD_{f|w})^{-p^2}
                       \left(\frac{tL^2}{V_f+tL^2}\right)^{b_p}.
$$
取 $t=(D_{f|w}+L^2/V_f)^{-1}$，再交换 $f,w$ 即得 (1)。对每个固定图只涉及有界自旋，亦可在固定窗的周期热力学极限使用。

## 临界宽纪录的一个应用

三维最近邻，固定有限 $N\ge3$，在偶周期磁化率端点先取原温度周期极限。不用 W。取[固定大窗](../frame/span.md#结论)的宽二荷纪录 $r\le s$、$U,\Delta_s,w,f_x$，$w$ 的支撑在 $2s e_1$ 附近，方差为一。则在 $Q_{s/4}$ 内至少一半中心上同时有
$$
      \boxed{\qquad
          \frac{\pi[z_{f_x}^p\bar z_w^p]}{p!\,G(f_x,w)^p}
                      \gtrsim_p (1+\Delta_s g_r/g_s)^{-b_p}
                              \qquad(p\ge1).
          \qquad}                                                   \tag{3}
$$
确实[空间平均 (3)](../frame/span.md#空间平均只损失一次大窗亏损)给至少一半中心 $D_{f_x|w}\lesssim\Delta_s$，而其余量在全体中心可比。$f_x=\delta_x$ 时把右侧的 $g_r$ 换成一，证明相同。若从外窗反射，取一枚满足单点版的 $x$，用离 $x$ 第一坐标 $s/2$ 的镜面，就得
$$
       \boxed{\qquad
       \pi[z_0^p\bar z_{s e_1}^{\,p}]
               \gtrsim_p
                g_s^p(1+\Delta_s/g_s)^{-p(p-1)} .
               \qquad}                                              \tag{4}
$$
平方的另一因子是 $\pi[z_w^p\bar z_{\vartheta w}^{\,p}]\le p!\,G(w,\vartheta w)^p\lesssim_p1$。特别与直接使用两点角荷下界 $g_s^{p^2}$ 相比，(4) 保留了 $p(p-1)$ 次的磁亏损增益，直至 $\Delta_s$ 与 $g_s$ 同阶。
