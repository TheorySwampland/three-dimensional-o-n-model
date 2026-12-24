# 一张镜面只需同一份弱报告的对角积分

**研究推导，待复核。** [单面反射](face.md)中可把整座真自旋盒换成一份固定剂量的振幅高斯报告。检验量是两份镜像盒报告密度的对角平方根积分。它从一开始，导数是共同倾斜后跨镜面振幅协方差的带权和。全程的上界仍待证明，[下一页](graph.md)控制全部固定阶的起点导数。

## 充分条件

沿用[单面条件](face.md#条件与结论)的模型及 $1<\rho=1+\eta<3/2$ 二荷纪录，取 $\eta$ 充分小。$N=3,4$ 用周期磁化率端点 $\beta_*$，也可用该页的 XY 态。令 $n=R^3,\ b=b_R,\ Y=n b^2$。取边长至多 $s$ 的格盒 $I$，$1\le s\le C_* R$，距整格坐标镜面 $\Pi$ 至少 $d\ge1$，完全在其一侧。记 $\Theta$ 为对应反射。用 $\mu$ 为零场原图，$q_i$ 为开关第一块的中心化平方振幅。对 $I,\Theta I$ 读
$$
                  O_i=\sqrt{t/Y}\ q_i+Z_i ,
$$
各处 $Z_i$ 为独立标准高斯。按镜像编号，记联合 Lebesgue 密度为 $p_t(o,o')$，令
$$
                 M_I(t)=\int \sqrt{p_t(o,o)}\,do .
$$
若对某个固定 $t_0>0$ 及固定有限 $b_1$，有
$$
           \boxed{\qquad
            \log M_I(t_0)\lesssim_{C_*}(1+s/d)^{b_1},
                       \qquad}                                     \tag{1}
$$
允许常数随固定的 $C_*$ 改变，则在这列纪录上有磁四阶亏损 $\liminf D_{\rm mag}>0$。这里 $p_t(o,o)$ 的两份报告取自同一张原图的两座盒，噪声在定义联合密度时仍然独立。

## 低侧还可有未报告的读数

如[八盒判据的单面计算](pin.md#先在一张真平面上作平方)，令 $P$ 为 $(O_I,\Pi)$ 的联合律，$P_{O_I}$ 为真实报告边缘，则
$$
             \mathbb E_P\left[
                  \left(\frac{dP_{O_I\mid\Pi}}{dP_{O_I}}(O_I)
                         \right)^{1/2}\right]\le M_I(t).
                                                                    \tag{2}
$$
事实上平方分子在平面记录上的平均给出 $p_t(o,o)$，取参考密度 $\sqrt{p_t(o,o)}/M_I(t)$ 再用 Cauchy 即可。缩小盒中报告记录时，(2) 左侧不增。

在[单面证明](face.md#次序)中，将每份较早读数改成剂量 $t_0/Y$ 的确定报告。仍按该文定义 $Z_i$，保留 $V,H$ 为原来的真自旋读数。增添的报告用独立噪声，镜像时也用独立的副本。每一步将低侧所有报告记为 $X$。它们在同一座边长 $O_a(Rz_j)$、距当前平面至少 $h_{z_j}/3$ 的格盒中，$j$ 是本步所用层级。虽然低侧还含至多固定枚目标读数或磁窗密度 $V_-$，但这些读数不出现在任意联合测试的自变量中。

用 (2) 截断 $dP_{X\mid\Pi}/dP_X\le e^\ell$，被删的概率在 $\ell\ge C_a z^{-\kappa b_1}$ 时至多 $e^{-\ell/4}$，$z$ 为最后目标层级。由 $V_-,V_+$ 的高矩，原式误差至多 $C e^{-\ell/8}$。在保留部分，令
$$
                      W(x,\Pi)=\mathbb E[V_-\mid X=x,\Pi].
$$
将低侧条件积分后，用两侧给定整面独立，再对 $(x,\Pi)$ 作 Cauchy。第一因子
$$
 \left(\int_{\rm 保留}|W(x,\Pi)|^2
           \left(\frac{dP_{X\mid\Pi}}{dP_X}(x)\right)^2
                   dP_X(x)dP_\Pi\right)^{1/2}
                        \le e^{\ell/2}\|V_-\|_2 .
$$
第二因子至多是高侧目标与任意高侧报告测试的条件二阶范数上确界，由反射仍至多为 $\sqrt{Z_i}$。所以[单面一步估计 (3)](face.md#一步估计)仍成立，仅改固定常数。由于截断只用于该步，低侧的 $V_-$ 无需另给出报告。末步没有报告，仍用八点差分。按该文选基数和逐级截断，最后用[确定剂量模拟](leakage.md#用确定报告控制可预测时钟)及[两端替换](end.md)即得结论。

## 共同场的精确微分

以下固定 $I,\Pi,R$。写 $q_i^+=q_i,\ q_i^-=q_{\Theta i}$，正负上标只标位置。对 $u\ge0$ 及实向量 $w=(w_i)_{i\in I}$ 置
$$
 \begin{aligned}
    g(u,w)&=\mathbb E_\mu\exp\left(\sum_{i\in I}
         w_i(q_i^++q_i^-)-\frac u2\big((q_i^+)^2+(q_i^-)^2\big)
                                             \right),\\
    m_i&=\langle q_i^+\rangle_{u,w}=\langle q_i^-\rangle_{u,w},
       &C_i&=\operatorname{Cov}_{u,w}(q_i^+,q_i^-).
 \end{aligned}
$$
尖括号是用上式指数重新归一的律。两侧逐点权相同，故 $C_i\ge0$，由整面反射或振幅正关联均可得。若 $W_u$ 为 $|I|$ 维标准布朗运动，则
$$
 \begin{aligned}
      M_I(t)&=\mathbb E\,g(t/Y,W_{t/Y})^{1/2},\\
      \frac{d}{dt}\log M_I(t)
         &=\frac{1}{2Y}
          \frac{\mathbb E\left[g(t/Y,W_{t/Y})^{1/2}\sum_i C_i\right]}
               {\mathbb E\,g(t/Y,W_{t/Y})^{1/2}} .                   \tag{3}
 \end{aligned}
$$
第一式把两份标准高斯密度提出再开根。沿 $W$ 的 Itô 微分给
$$
           \frac{dg}{g}=2\sum_i m_i\,dW_i+
                             \sum_i\langle q_i^+q_i^-\rangle\,du ,
       \qquad
    \frac{d\sqrt g}{\sqrt g}=\sum_i m_i\,dW_i+
                                \tfrac12\sum_i C_i\,du .
$$
每个固定盒中读数有界，故有界时间内可取期望及逐次求导，不需要先在格距上一致估计随机场。特别 $M_I(0)=1$，(1) 等价于在 $[0,t_0]$ 上控制 (3) 的积分。此处倾斜含逐点负四次自旋项，不能将它当作普通线性磁场的后验。
