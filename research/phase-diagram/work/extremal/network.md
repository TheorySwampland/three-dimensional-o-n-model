# 任意固定热核图的两端复电势展开

研究推导，待复核。用[电势区间](metric.md)的有限连通图 $G$、电势 $h$、两端 $A,B$、电阻 $r$、边长 $\ell_e$ 及 $L_z$。固定 $d\ge3$，所有边取时间 $\epsilon\ell_e$，$\epsilon\downarrow0$。记 $R=\epsilon r$，$S=\sum_e|d_e|$，$d_e=h_j-h_i$。把端点自旋固定在前两轴上，角差为 $-\mathrm i z$，积掉全部内点所得的两端核记为 $K(\cosh z)$。取 $a=(d-2)/2$，$g(z)=z/\sinh z$，
$$
      W(z)=\left(\frac{\det L_0}{\det L_z}
                              \prod_e g(d_e z)\right)^a.
$$
实轴上取正支，按[一致解析邻域](metric.md#一致解析邻域)延拓。各常数可读图、维数及全体固定长度。

## 结论

存在与 $z$ 无关的 $C_\epsilon>0$，在实轴的某个固定复邻域上一致有
$$
 \boxed{\qquad
      K(\cosh z)=C_\epsilon e^{z^2/(4R)}
                         W(z)(1+O(\sqrt\epsilon)).
             \qquad}                                                 \tag{1}
$$
任意固定 $0<\eta<\pi$，当 $z=u+\mathrm i v,\ \eta\le|v|\le\pi+\eta/4$ 时另有
$$
         |K(\cosh z)|\le C_\eta C_\epsilon W(u)
                                 e^{u^2/(4R)-c_\eta/\epsilon}.       \tag{2}
$$
这里 $u$ 可任意大。与[电阻布朗旋转](voltage.md)一样，一次项中的电阻恰为真实电阻；此处另读出所有横向涨落的首项。

## 平移和截断

允许自环时先去掉并将常数并入 $C_\epsilon$。在[单边坐标](ellipse.md)中，各内点按常数倍的 $dw_i\,d\theta_i$ 积分，$|w_i|\le1$，$\theta_i$ 取一整周。两端的 $w$ 均为零。以每点角的整周期解析性，把实角积分线平移 $-\mathrm i h_i z$。两端剩下的实角均为零。此时每边实际的复内积为
$$
       X_e=r_i r_j\cosh(d_e z+\mathrm i(\theta_j-\theta_i))
                                                + w_i\cdot w_j .
$$
这里 $r_i=\sqrt{1-|w_i|^2}$ 仅指自旋的平面长度。因 $K$ 关于端点内积为整函数，移位后给原来的解析值，亦可先在 $z$ 纯虚时验证再作解析延拓。

设 $u\ge0$，其余用偶性，$m_+=|D_+|$，$D_+$ 为[接触非零梯度边的内点](metric.md#一致解析邻域)。对给定实角及 $w$，写
$$
 \mathcal D_v=
       \sum_{e=ij}|s_i-\mathcal R_{d_e v}s_j|^2
              +\mathbf1_{\{u\ge U\}}\,u\sum_{i\in D_+}|w_i|^2,
$$
其中 $U$ 固定充分大，使所有非零 $|d_e|U\ge1$。用[椭圆估计 (1)](ellipse.md#全域)相乘，原被积函数的模至多为
$$
      C A_\epsilon \prod_e g(d_e u)^a
                      \exp\left(\frac{u^2}{4R}
                                      -\frac{c\mathcal D_v}{\epsilon}\right),
      \qquad
       A_\epsilon=\prod_e c_{\epsilon\ell_e}(2\epsilon\ell_e)^{-a}.
                                                                    \tag{3}
$$
实旋转可以逐点改成 $\mathcal R_{h_i v}s_i$ 后作普通弦长差。$A,B$ 间的弦长为 $2|\sin(v/2)|$，故 (2) 的区域有 $\mathcal D_v\ge c_\eta$。另一方面，在一小固定邻域 $|\theta_i|,|w_i|<\delta$ 之外，$|v|$ 充分小时 $\mathcal D_v\ge c_\delta>0$，用连至 $A$ 的固定路即可。此处角取代表值 $[-\pi,\pi]$。

两种截断中各留一半衰减。若 $u\ge U$，把 $D_+$ 中的 $w_i$ 各自积分，得额外因子 $C(\epsilon/u)^{a m_+}$。其余各点和小 $u$ 情形只用有限体积。于是去掉一份 $W(u)$ 时，$\det L_u$ 的增长被完全吸收，余下 $\epsilon$ 的固定幂由指数吸收。特别固定
$$
       C_\epsilon=A_\epsilon\,\epsilon^{(d-1)|D|/2}\,c_G ,
$$
其中 $c_G$ 为任一固定正数时，(2) 已成立。证明 (1) 的局部展开时再将 $|v|$ 取小，使 $v^2/(4R)$ 能由截断的指数余量支付，且 $|W(u+\mathrm i v)|\asymp W(u)$。

## 高斯积分

在上述邻域内应用[单边局部式 (2)](ellipse.md#局部)。所有角一次项在求和时严格消失，因为
$$
              \sum_{e=ij} \ell_e^{-1} d_e(\theta_j-\theta_i)=0.
$$
除了 $A_\epsilon\prod g(d_e z)^a$ 与 $e^{z^2/(4R)}$ 以外，主积分为
$$
     \exp\left[-\frac1{4\epsilon}
         \left(\theta^{\mathsf T}L_0\theta
             +\sum_{k=1}^{d-2}(w^k)^{\mathsf T}L_z w^k\right)\right].
                                                                    \tag{4}
$$
记
$$
            B=\|\theta\|^2+\sum_{i\in D}
                              (1+u\mathbf1_{D_+}(i))|w_i|^2 .
$$
二次型实部 $\ge cB$。实轴上来自[电势矩阵](metric.md#一致解析邻域)，窄复带上所有矩阵元关于虚移的改变量为 $O(|v|)$。幂前因子除去主项的误差为 $O(\epsilon+\sqrt B)$。指数中的余项模至多为
$$
              \frac{C}{\epsilon}
                    \big(\max_i(|w_i|+|\theta_i|)\big)\,B .
$$
固定足够小的 $\delta$，故两种指数的差由
$C\epsilon^{-1} B^{3/2}e^{-c'B/\epsilon}$ 支配。沿各实变量按 $B/\epsilon$ 换元，积分的相对误差至多为 $C\sqrt\epsilon$。事实上 (4) 在全空间积分的模同相应的绝对高斯积分一致可比，因 $|\det L_z|\asymp (1+u)^{m_+}$。把小邻域延至全空间另付指数小的相对误差。

最后令 $c_G$ 等于取 $\epsilon=1,z=0$ 的 (4) 在全空间上的积分，包括每个内点先验中的常数密度。对一般 $z$，每个横向坐标的积分另乘 $(\det L_0/\det L_z)^{1/2}$，角坐标没有这个乘子。代入即得 (1)。
