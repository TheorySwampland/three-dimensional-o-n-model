# 小偏置区间内的高斯尾概率比值

**条件定理，研究推导待复核。** 采用[全阶长波展开](series.md)的有隙真空连续流和测试 $F$。令
$$
          Z_L=X(F(\cdot/L)),\qquad
          \sigma^2=a_2\int|\operatorname{curl}F|^2>0,\qquad
          \overline\Phi(x)=\frac1{\sqrt{2\pi}}
                                        \int_x^\infty e^{-y^2/2}dy .
$$
存在 $v_0>0$ 使每个 $0<\eta<1$ 均有
$$
    \boxed{\quad
       \sup_{0\le v\le v_0}
       \left|\frac{\Pr(Z_L>vL)}
                        {\overline\Phi(v\sqrt L/\sigma)}-1\right|
                                      \le C_{\eta,F} L^{-1+\eta}.
                 \quad}                                              \tag{1}
$$
左尾同样。特别对于每个固定 $0<v\le v_0$，
$$
           \Pr(Z_L>vL)
             =\frac{\sigma}{v\sqrt{2\pi L}}\,
                        e^{-L v^2/(2\sigma^2)}
                            (1+O_{\eta,F,v}(L^{-1+\eta})).
$$
只用连续真空流的实变量，不假设它已有密度。对全剂量的零压区内部，[长度阶的尾部](interior.md#长度阶的尾部)只给指数率。

## 任意多项式精度的中频抑制

记 $M_L(z)=\mathbb E e^{z Z_L}$，以 $e^{s Z_L}/M_L(s)$ 改权，期望写 $\mathbb E_s$。先固定充分小的 $s_1>0$。对 $|s|\le s_1$，任意 $0<\delta<1$、$N>0$，有
$$
    \boxed{\quad
       \left|\frac{M_L(s+\mathrm i u)}{M_L(s)}\right|
                \le e^{-c L u^2}+C_{N,\delta,F} L^{-N},
                  \qquad |u|\le L^{1-\delta}.
          \quad}                                                     \tag{2}
$$
沿用[圈和中心矩 (4)–(7)](series.md#二次圈和的中心矩)的有限图及其取极限次序。写 $w=w_\gamma$，$T_j=\sum_\gamma w_\gamma^j$，$v_{\rm g}=\mathbb E T_2$。给定圈表，
$$
 \frac{|\cosh((s+\mathrm i u)w)|}{\cosh(sw)}
       =\left(1-\frac{\sin^2(uw)}{\cosh^2(sw)}\right)^{1/2}
       \le\exp\left(-\frac{\sin^2(uw)}{2\cosh^2(sw)}\right).
$$
在 $|w|\le (1+|u|)^{-1}$ 上，指数中的损失至少 $c u^2 w^2$。余下各圈的二次和至多 $(1+|u|)^2 T_4$。考虑事件
$$
            T_2\ge\tfrac12\sigma^2 L,\qquad
         (1+L^{1-\delta})^2 T_4\le\tfrac14\sigma^2 L .
$$
在上述极限上，$v_{\rm g}\to \sigma^2 L+O(L^{-1})$，$\|T_2-v_{\rm g}\|_p=O_p(L^{-1/2})$，$\|T_4\|_p=O_p(L^{-1})$。故此事件的补集在零偏置圈表下有任意逆幂的概率上界。实剂量改权后的圈表密度恰为 $W_s/\mathbb E W_s$，其中 $W_s=e^{-s^2 v_{\rm g}/2}\prod_\gamma\cosh(sw_\gamma)$。分母至少一，分子有[二阶范数上界 (7)](series.md#扣除方差后的二阶范数)。因而补集在改权后仍有任意逆幂界。事件上乘各圈的比值，得到 (2)。此步可逐个 $L,u,s$ 传极限，所有余项的常数统一。

## 低频的中心近似

在同一范围，记 $Y=Z_L-s\sigma^2 L$，$\varphi_s(u)=\mathbb E_s e^{\mathrm i uY}$。存在 $u_0>0$ 使
$$
          \varphi_s(u)
           =e^{-\sigma^2 L u^2/2}
                  +O\left(L^{-1}e^{-c L u^2}\right)
                  +O_N(L^{-N}),
                   \qquad |u|\le u_0 .                               \tag{3}
$$
当 $|u|\le |s|$，由[全阶展开 (2)](series.md)的复扇区式直接成立。还要处理靠近虚轴的 $|s|<|u|$，以下不假定那里也有无零区。

在有限图上，令 $z=s+\mathrm i u$。若 $|\Im z|\ge|\Re z|$，可用 (2) 将 $|u|\ge C_N\sqrt{\log L/L}$ 的部分吸收进最后一个余项。对更小的 $|u|$，设好事件为
$$
                  |T_2-v_{\rm g}|\le1,\qquad T_4\le1 .
$$
其补集在零偏置及改权后均有任意逆幂的概率。好事件中 $|w|\le1$，因而可用普通 Taylor 公式
$$
       \prod_\gamma\cosh(z w_\gamma)
         =e^{z^2 v_{\rm g}/2}
            \exp\left(\tfrac12 z^2(T_2-v_{\rm g})+O(|z|^4 T_4)\right).
$$
最后指数的绝对值在好事件上一致有界。对其指数函数展开到一次，中心一次项的全期望为零，舍去补集后误差仍任意逆幂，二次项及 $T_4$ 项用上述矩至多 $C |z|^4/L$。原乘积在补集上先取模再除以实矩，按改权概率估计，不把补集误差乘上一个随 $u$ 增大的逆高斯因子。分母由实剂量式给出 $e^{s^2 v_{\rm g}/2}(1+O(L^{-1}))$。送格距后用 $v_{\rm g}\to\sigma^2 L+O(L^{-1})$，得到 (3)。

## 加一个很小的独立平滑量

取独立实变量 $U$，具有 Schwartz 概率密度且特征函数支在 $[-1,1]$。例如取非零光滑紧支于 $(-1/2,1/2)$ 的函数之 Fourier 逆变换的模平方再归一化。令
$$
                \epsilon=L^{-1+\eta/3},\qquad d=L^{-1+2\eta/3}.
$$
则 $\Pr(|\epsilon U|>d)$ 为任意逆幂小量。$Y+\epsilon U$ 在改权下的密度 $p_s$ 满足
$$
          \sup_y\left|p_s(y)
                  -\frac{e^{-y^2/(2\sigma^2 L)}}{\sqrt{2\pi\sigma^2 L}}
                  \right|\le C_{\eta,F} L^{-3/2}.                    \tag{4}
$$
确实其 Fourier 积分只到 $L^{1-\eta/3}$，在 $|u|\le u_0$ 用 (3)，其余用 (2)，逆幂可任取。平滑特征函数在零处与一的差为 $O(\epsilon^2 u^2)$，这里取上面构造中的原光滑函数实值，使密度偶对称。这一项的积分为 $O(\epsilon^2 L^{-3/2})$。被截掉的高斯尾亦可忽略。

## 换回原概率

给 $0\le v\le v_0=s_1\sigma^2$，取 $s=v/\sigma^2$，写
$$
       D_s=\mathbb E_s[e^{-sY}\mathbf1_{\{Y>0\}}],\qquad
       D_s^0=\int_0^\infty e^{-sy}
                       \frac{e^{-y^2/(2\sigma^2 L)}}{\sqrt{2\pi\sigma^2 L}}dy .
$$
有 $D_s^0\asymp(1+s\sqrt L)^{-1}$，由积分到 $\min(\sqrt L,1/s)$ 的下界及分别丢弃一个指数的上界可见。在 $|\epsilon U|\le d$ 上，用 $Y+\epsilon U$ 的阈值 $-d,d$ 夹住事件，指数权最多改变 $e^{\pm s d}$。补事件的误差可按任意逆幂处理，因为下界只用 $Y+\epsilon U>d$，上界原权在 $Y>0$ 上至多一。阈值移动的损失为 $O(d/\sqrt L)$，由 (4) 即得。

在 $[-d,C_N\sqrt{L\log L}]$ 积分 (4) 的误差，带权后至多
$$
            C_N L^{-3/2}
                    \min(\sqrt{L\log L},1/s)+O(d L^{-3/2}).
$$
外侧尾概率为 $O(L^{-N})$。对高斯项直接估计，对 $Y$ 在改权概率下用实剂量 $s+c\sqrt{\log L/L}$ 处的[二次主项和余项](maxwell.md)取指数上界即可，$s_1$ 预先留一段余量，$C_N$ 可依 $N$ 放大。平滑量的尾另计。与 $D_s^0$ 比较，
$$
                     D_s/D_s^0=1+O_{\eta,F}(L^{-1+\eta}).
$$
最后
$$
 \Pr(Z_L>vL)=M_L(s)e^{-svL}D_s,\qquad
 \overline\Phi(v\sqrt L/\sigma)
                  =e^{s^2\sigma^2 L/2-svL}D_s^0 .
$$
由实剂量公式，两前因子之比为 $1+O_F(L^{-1})$，故 (1) 成立。
