# 用一份真实磁二次型完全补偿去主模场的色方差

**研究推导，待复核。** [去主模场](quench.md)各色强度不同会留下主磁二次项。这里同时调整真实磁耦合，抵消该项以后还可读出原来的临界剖面。实场的方差可以远大于亏损的平方根。允许另加任意方向的单点二次势。结论既控制典型配分也控制噪声平均；这种补偿本身与 W 相容。

## 设定和结论

固定有限整数 $N\ge3$，三维最近邻零场单位球面，在[偶周期磁化率端点](../../continuity/endpoint.md)使用该温度的周期热力学极限，取 W 和[单层磁根剖面](profile.md#结论)的可积二荷纪录与共同子列。沿用 $Y_i=w_i s_i,\ K,\ v,\ M,\ P,\ T,\ d,\ \eta=d^{1/4},\ \mathcal L,\ r_*$。对实对称无迹阵 $C$ 写
$$
         D_C=\sum_i Y_i^\top C Y_i,\qquad
         E_C=D_C-c_{0,R} M^\top C M ,
$$
其中 $c_{0,R}$ 是[一访](dilation.md#一访损失)的**当图系数**，不要求它逼近极限的速度。

取 $s\downarrow0$，$\eta/s\to l\in[0,\infty)$。给固定实色阵 $Q\succeq0$、对称无迹 $H$ 和任意实对称 $B$。记
$$
 \bar q=\operatorname{tr}Q/N,\qquad C=Q-\bar q I+H,\qquad
              A_R=Q-c_{0,R} C .
$$
在标准高斯实表 $\xi$ 下使用真实配分
$$
 \mathscr Z(\xi)=
 \left\langle\exp\left\{
     \tfrac12 M^\top(I+s A_R+s^2B) M+
      \tfrac s2 D_H+\sqrt s\,\xi:(P Y Q^{1/2})
                       -\tfrac s2 T\operatorname{tr}Q\right\}
                                                \right\rangle_0 .
$$
括号内第一项用空间上的一根主窗，色阵对充分大的格距编号正定。以下即使 $H,Q,B$ 不能同时对角化也成立。令 $\pi_\xi$ 为真实归一律。则
$$
 \boxed{\qquad
      s^N\mathscr Z(\xi)\ \longrightarrow\
           J_l(B)=\int_{\mathbb R^N}\mathcal L(l z)
                   e^{z^\top Bz/2}\,\frac{dz}{(2\pi)^{N/2}}
           \qquad\text{依纯噪声概率}.
       \qquad}                                                       \tag{1}
$$
右边有限恰当 $B\prec r_* l^2 I$，在 $l=0$ 时一律读为 $B\prec0$。有限时收敛在纯噪声一次平均也成立。在这种情况下，以该积分归一为 $Z$ 的分布。对任意固定对称无迹阵 $F$、实数 $t$ 和多项式 $p$，
$$
 \boxed{\qquad
    s^N\mathscr Z(\xi)\,\pi_\xi[p(sM)e^{t s E_F}]
                     \longrightarrow J_l(B)\,\mathbb E p(Z)
                         \qquad\text{于纯噪声一次平均}.
       \qquad}                                                       \tag{2}
$$
因此按任意固定次矩，真实条件律下的主磁读数 $s M$ 趋于上述剖面，$s E_F$ 趋零，均依纯噪声概率。取 $l=0$，$B=-I$ 时主磁读数的极限为标准正态。

例如只换各色方差，取 $H=0$，则应补偿
$$
                 A_R=(1-c_{0,R})Q+c_{0,R}\bar q I .
$$
若另取 $H$ 使 $A_R$ 成为标量，余下的磁增边可在各色相同。无论哪一种选择，(2) 都不要求先将真实二次项替换成极限模型中的二次型。

## 一枚补偿的全场估计

按 $e^{h n\cdot M}$ 倾斜的初图记为 $\pi_h$，$n$ 为单位实向量，$a=h^2/2,\ \epsilon=\epsilon(a)$，采用[两轴比较](dilation.md#一访损失)的记号。对任意固定 $F$，
$$
 \boxed{\quad
       h\to\infty,\qquad s\downarrow0
       \quad\Longrightarrow\quad
       \log\pi_h e^{s E_F}\le o\big(a(\epsilon+s^2)\big)+O(s).
       \quad}                                                       \tag{3}
$$
可对 $F$ 的紧集一致使用。

先设 $\epsilon\to0$。令 $\sigma=\max(\sqrt\epsilon,s)$。[补偿后的中等偏差 (6)](dilation.md#补偿后的中等偏差)在这个 $\sigma$ 下仍成立。具体地，沿任一子列再取 $\epsilon/\sigma^2$ 的极限，在该处的 (5) 中用 $E_y=\epsilon(ay)/\sigma^2$、$B_y=(c_{0,R}-c_{ay})/\sigma$，仍有 $E_y\le\max(1,y)$；在固定正紧区间，(3) 给 $B_y=o(1)$。此处 (3) 指所引页的一访小量。末节中 $1-\Delta_s(l)/(a\sigma^2)$ 的一改成 $\epsilon/\sigma^2$，依然有与固定 $t\ge0$ 无关的上极限，凸性论证不变。于是
$$
   \log\pi_h e^{2s R_F}=o(a\sigma^2),\qquad
   R_F=D_F-\pi_h D_F-2c_{0,R} h(Fn)\cdot(M-\mu h n).
$$
写 $Z'=M-hn$，有
$$
  E_F=R_F+h^2[c_a+c_{0,R}(1-2\mu)] n^\top F n
                                  -c_{0,R}(Z')^\top F Z' .
$$
中间项乘 $s$ 后是 $o(a\sigma^2)$，因为 $1-\mu\le2\epsilon$、$c_{0,R}-c_a=o(\sqrt\epsilon)$。末项乘 $s$ 的两倍指数费用至多为 $C_F s(1+h^2\epsilon^2)$，由[中心单腿的算子范数界](half.md#由同点-wick-消去到-1)及 $\|G_h\|_{\rm op}\le1$。故 Cauchy 给 (3)。若 $\epsilon$ 有正下界，直接用[中心二荷 (3)](half.md#任意主磁场)、$|\pi_h D_F|\le C_F h^2$ 及同一中心单腿界，得上界 $C_F s(1+a)$。分子列即得一般的 (3)。

## 固定辅助实场

若 $\eta/s$ 有界，取 $h n=z/s$，则每个固定 $z\ne0$ 上有 $\epsilon\lesssim_z s^2$。由[中心涨落的预测 (1)](width.md#结论)及一访小量，
$$
                   sM\to z,\qquad sE_F\to0
                    \quad\text{于 }\pi_h\text{ 的二阶平均}.
$$
确实上节分解中 $sR_F\to0$，两份均值之差及剩余平方也趋零。由 (3) 两个符号及任意固定倍数下的上界，指数和全部固定阶矩均可取限。$z=0$ 时由零场小指数界直接得到。

仍固定 $z$，取 $\pi_h$ 下的信号 $\sqrt s\,P Y Q^{1/2}$ 加标准高斯。其密度相对于纯噪声在二阶趋于一。事实上由[以磁亏损控制横向谱 (2)](width.md#横向谱的代价由主磁亏损支付)和[均值的偏移](refill.md#任意实场下横向平方谱和)，
$$
               \|G_h\|_{\rm HS}^2+\|P\pi_h Y\|^2\le C(1+a\epsilon)
                                    \lesssim_z 1 .
$$
按[中心重叠 (2)](../largefield/center.md#同一图或两份独立图上的重叠)及主模式的中心单腿界展开平方密度积分即可。将输入乘权 $e^{s E_C/2+t s E_F}p(sM)$，报告密度在一次平均趋于 $p(z)$，因为乘权与常数的误差先于报告在一次平均趋零。

## 完整的磁积分

令 $B_s=I+s^2B$，它对充分小的 $s$ 正定。实信号的匹配似然记为
$$
       W_\xi=\exp\{\sqrt s\,\xi:(P YQ^{1/2})
                              -\tfrac s2\|P YQ^{1/2}\|_{\rm F}^2\}.
$$
利用 $\sum_j\|Y^j\|^2=NT$，$\mathscr Z$ 的被积权恰好是
$$
                       e^{M^\top B_s M/2}\,e^{s E_C/2}\, W_\xi .
$$
只对第一项引入实高斯并按 $h n=z/s$ 换元，则 (2) 左侧恰为
$$
  \frac1{\sqrt{\det B_s}}\int
         e^{z^\top B B_s^{-1}z/2-a\epsilon(a)}
          \,\pi_h[W_\xi e^{s E_C/2+t s E_F}p(sM)]
                                \frac{dz}{(2\pi)^{N/2}} .
$$
在每座紧集，上一节给出逐点一次平均收敛及统一有界性，后一项亦可用 (3) 和有界实场的粗界。磁根因子趋于 $\mathcal L(l z)$。当 $p=1,t=0$，在每座紧集先取限并放大紧集即可处理右端无穷的情形。

若 $J_l(B)$ 有限，取纯噪声平均绝对值先积掉 $W_\xi$。再用 (3) 对实际的无迹矩阵 $C/2+tF$ 取两倍强度，以 Cauchy 分开多项式，后者只付 $C_p(1+|z|)^{\deg p}$，由中心单腿及 $\mu\le1$。故尾部的指数上界为
$$
       \tfrac12 z^\top B B_s^{-1}z-a\epsilon(a)
                            +o(a\epsilon(a)+|z|^2)+O(s).
$$
对 $l>0$，任意 $r<r_* l^2$ 都有 $a\epsilon(a)\ge r |z|^2/2-C_r$，由[固定两点的弦](virtual.md#对全部场强的尾界)。对 $l=0$ 直接用其非负性。上述上界于是至多 $C-c_1|z|^2$；小量按任意 $s\downarrow0,|z|\to\infty$ 的序列使用即可。由支配收敛得 (1)–(2)。
