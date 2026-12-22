# 不碰盒时末图在盒内的整个自旋律

**研究稿，待复核。** 采用[牛顿平台上的硬命中等式](range.md)，$B$ 是有内部的闭直角长方体，$g,h$ 为非负光滑紧支窗，先取支撑与 $B$ 有正距离。可用 $h\le C f$，或 $N\ge3$ 且 $1<\rho<3/2$ 时用[两端任取](../longitudinal/both.md)。记
$$
             c_B=\langle g,G h\rangle-(H_Bg,H_Bh)_\nabla .
$$
先按原图 $\mu_{gh}^t$ 读一条普通桥，读完后在 $p=q-T$ 上取一份加有同一 $tX_f$ 的物理自旋。主桥若不碰 $B_R$，这份自旋在 $B_R$ 内的半径仍为一。在相同取限次序有
$$
  \boxed{\displaystyle
   \sup_{|F|\le1}
      \left|\int_{\gamma\cap B_R=\varnothing}
                   \langle F(s_{B_R})\rangle_{p,t}\,d\mu^t_{gh}
                          -c_B\langle F(s_{B_R})\rangle_{q,t}\right|
                              \longrightarrow0 .}                    \tag{1}
$$
上确界对盒内全部真自旋的任意有界可测读数取，包括依赖格距及纵场的读数。$c_B>0$ 时即可在不碰盒的条件下归一化，用总变差比较整个边缘。这里仍未对不碰盒的路径另加筛选。

## 条件协方差的下界

在原图的 $tX_f$ 下给定盒内真实自旋 $\xi$，用横色 $Y$ 记
$$
    C_R(\xi)=P_R^t(Y_gY_h)-(P_R^tY_g)(P_R^tY_h).
$$
每个固定 $t$ 下，
$$
                       \mathbb E_t|C_R-c_B|\longrightarrow0 .       \tag{2}
$$
事实上[整盒预测](box.md#结论)对 $Z,ZY_g,ZY_h,ZY_gY_h$ 同时适用，$Z=\exp(tX_f)$。给定盒内的高斯横向协方差是常数 $c_B$，纵向倾斜不改变它。按[固定纵场的计算](range.md#固定纵场下的预测)，用 $P_R Z$ 的逆矩界以及分子各阶矩界即可穿过所有除法并取绝对值。

给定 $\xi$ 后，盒外图带有来自 $\xi$ 的一般方向实场。以 $A_R(\xi)$ 表在此图上读取主桥的普通路径总质量，仍用两枚横色端的规范，但不允许路径接到实场。由[实场比较](../../continuity/predict-ward.md#一任意共同的观测集)的条件论证，
$$
            A_R(\xi)\ge |C_R(\xi)|,\qquad
    \mathbb E_t[F(\xi)A_R(\xi)]
           =\int_{\gamma\cap B_R=\varnothing}
                        \langle F(s_{B_R})\rangle_{p,t}\,d\mu^t_{gh}.
$$
等式保留了原来证明中被积掉的 $\xi$。确实盒外条件图的配分分母与原图盒内边缘的同一因子消去，路径尺度因子只在盒外缩短半径。末图在盒内的物理条件积分恰是余下权重。由[硬命中等式 (3)](range.md#大场下的下界)，$\mathbb E_t A_R\to c_B$。配合 (2) 和逐项下界得 $\mathbb E_t|A_R-c_B|\to0$，这正是 (1)。

若附加某片盒内自旋的随机报告，使用在两项中相同的概率核即可，(1) 的误差不增。这个总变差结论涉及的是**不碰盒的完整事件**，不将其中每条已给定的路径所留下的图单独与初态比较。
